#!/usr/bin/env python3
"""Adds one row per day to ACTIVITY.md: yesterday's GitHub and LeetCode activity (IST).

It logs yesterday, not today, so the row covers a full day whatever time the job
runs. If the row is already there it does nothing, so it is safe to run often.

Local run:  GITHUB_TOKEN=$(gh auth token) python3 scripts/daily_log.py ManasSaxena14
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, time, timedelta, timezone

LOGIN = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GITHUB_REPOSITORY_OWNER", "ManasSaxena14")
LEETCODE = os.environ.get("LEETCODE_USER", "Manas-14")
LOG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ACTIVITY.md")
IST = timezone(timedelta(hours=5, minutes=30))

HEADER = f"""# Daily activity log

Updated once a day by [a GitHub Action](.github/workflows/daily-log.yml) with the previous day's
public [GitHub](https://github.com/{LOGIN}) and [LeetCode](https://leetcode.com/u/{LEETCODE}) activity.
Days are in IST. Commits to this profile repo are left out, so the log does not count itself.

| Date | GitHub commits | Pull requests | LeetCode solved | LeetCode total |
|---|---|---|---|---|
"""

GITHUB_QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      totalPullRequestContributions
      commitContributionsByRepository(maxRepositories: 100) {
        repository { name url nameWithOwner isPrivate }
        contributions { totalCount }
      }
    }
  }
}"""

LEETCODE_QUERY = """
query($u: String!) {
  matchedUser(username: $u) { submitStatsGlobal { acSubmissionNum { difficulty count } } }
  recentAcSubmissionList(username: $u, limit: 20) { title titleSlug timestamp }
}"""


def post(url, query, variables, headers):
    req = urllib.request.Request(url, data=json.dumps({"query": query, "variables": variables}).encode(),
                                 headers={"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors"):
        raise RuntimeError(data["errors"])
    return data["data"]


def github(start, end):
    d = post("https://api.github.com/graphql", GITHUB_QUERY,
             {"login": LOGIN, "from": start.isoformat(), "to": end.isoformat()},
             {"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-stats"})
    c = d["user"]["contributionsCollection"]
    repos = [(r["repository"]["name"], r["repository"]["url"], r["contributions"]["totalCount"])
             for r in c["commitContributionsByRepository"]
             if not r["repository"]["isPrivate"]
             and r["repository"]["nameWithOwner"].lower() != f"{LOGIN}/{LOGIN}".lower()]
    total = sum(n for _, _, n in repos)
    detail = ", ".join(f"[{name}]({url}) {n}" for name, url, n in repos)
    return f"{total} ({detail})" if total else "0", c["totalPullRequestContributions"]


def leetcode(start, end):
    d = post("https://leetcode.com/graphql", LEETCODE_QUERY, {"u": LEETCODE},
             {"Referer": "https://leetcode.com", "User-Agent": "Mozilla/5.0 (profile-stats)"})
    total = next(x["count"] for x in d["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"] if x["difficulty"] == "All")
    solved = {}  # keyed by slug, so solving a problem twice in a day counts once
    for s in d["recentAcSubmissionList"]:
        if start.timestamp() <= int(s["timestamp"]) <= end.timestamp():
            solved[s["titleSlug"]] = s["title"].strip().replace("|", "\\|")
    links = ", ".join(f"[{t}](https://leetcode.com/problems/{slug}/)" for slug, t in solved.items())
    return f"{len(solved)} ({links})" if solved else "0", total


def main():
    day = datetime.now(IST).date() - timedelta(days=1)
    start = datetime.combine(day, time.min, IST)
    end = datetime.combine(day, time(23, 59, 59), IST)

    rows = ""
    if os.path.exists(LOG):
        with open(LOG, encoding="utf-8") as f:
            rows = f.read().split("|---|---|---|---|---|\n", 1)[1]
    if f"| {day} |" in rows:
        print(f"{day} is already logged")
        return

    commits, prs = github(start, end)  # a failure here stops the job; the next run tries again
    try:
        solved, total = leetcode(start, end)
    except Exception as e:  # LeetCode is optional; say so in the row instead of guessing
        print("leetcode skipped:", e)
        solved, total = "unavailable", "unavailable"
    row = f"| {day} | {commits} | {prs} | {solved} | {total} |\n"
    with open(LOG, "w", encoding="utf-8") as f:
        f.write(HEADER + row + rows)
    print(row, end="")


if __name__ == "__main__":
    main()
