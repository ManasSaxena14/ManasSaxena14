#!/usr/bin/env python3
"""Generates the SVGs used by the profile README.

Design language matches the portfolio (manas-saxena.vercel.app): zinc neutrals,
one lime accent, editorial type (sans + italic serif + mono labels) and calm,
play-once motion.

Run:  python3 scripts/build_assets.py      (writes into ./art)
Edit the DATA section below to change text, then re-run.
"""
import os
from xml.sax.saxutils import escape

from icons import ICONS, STROKE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "art")
os.makedirs(OUT, exist_ok=True)

# ---------- palette (mirrors the portfolio's globals.css tokens) ----------
BG = "#09090b"
SURFACE = "#111113"
SURFACE_2 = "#18181b"
LINE = "#27272a"
LINE_SOFT = "#1e1e22"
INK = "#fafafa"
INK_2 = "#e4e4e7"
SOFT = "#c4c4cc"
MUTED = "#a1a1aa"
DIM = "#8b8b94"
FAINT = "#5f5f68"
ACCENT = "#c8f25a"

SANS = "'Inter', 'Geist', 'Helvetica Neue', 'Segoe UI', Helvetica, Arial, sans-serif"
SERIF = "'Instrument Serif', 'Iowan Old Style', Georgia, 'Times New Roman', serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Menlo, Consolas, 'Liberation Mono', monospace"

EASE = "cubic-bezier(.2,.8,.2,1)"


def esc(s):
    return escape(s, {'"': "&quot;"})


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)
    print("wrote", name)


def base_css():
    return (f"@keyframes up {{ from {{opacity:0;transform:translateY(8px)}} to {{opacity:1;transform:none}} }}"
            f"@keyframes fade {{ from {{opacity:0}} to {{opacity:1}} }}"
            ""
            f"@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}")


def panel(W, H, rx=16, fill=SURFACE):
    return (f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="{rx}" fill="{fill}" stroke="{LINE}"/>')


# =====================================================================
# HEADER
# =====================================================================
def logo_mark(x, y, s=1.0):
    """MS monogram drawn as a circuit trace, ending in a lime node (as on the portfolio)."""
    d = ("M0 34 V6 L11 24 L22 6 V34"            # deep-V M
         " M44 8 H32 L28 12 V18 L32 21 H40 L44 25 V31 L40 34 H28")  # chamfered S
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="square" stroke-linejoin="miter"/>'
            f'<circle cx="28" cy="34" r="3.2" fill="{ACCENT}"/></g>')


def header():
    W, H = 1000, 320
    trace = "M640 186 H730 L748 168 V128 L766 110 H840 L858 92 V70 H930"
    trace2 = "M700 196 H880 L896 180 V140 H972"
    nodes = [(730, 186), (748, 128), (840, 110), (858, 70), (880, 196), (896, 140)]
    node_svg = "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="{BG}" stroke="{FAINT}" stroke-width="1.2"/>' for x, y in nodes)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Manas Saxena, Full-Stack and AI Engineer">
<title>Manas Saxena · Full-Stack &amp; AI Engineer</title>
<defs>
  <clipPath id="clip"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16"/></clipPath>
  <pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#fff" fill-opacity=".06"/></pattern>
  <linearGradient id="fadeR" x1="0" x2="1"><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>
  <mask id="dotMask"><rect width="{W}" height="{H}" fill="url(#fadeR)"/></mask>
  <radialGradient id="halo" cx=".86" cy=".2" r=".55"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".07"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>
</defs>
<style><![CDATA[
  {base_css()}
  .meta {{ font: 500 11px {MONO}; letter-spacing: 1.6px; fill: {DIM}; }}
  .first {{ font: 700 86px {SANS}; letter-spacing: -3px; fill: {INK}; }}
  .last {{ font: italic 400 92px {SERIF}; letter-spacing: -1px; fill: {INK_2}; }}
  .role {{ font: 500 19px {SANS}; fill: {INK_2}; }}
  .sub {{ font: 400 14px {SANS}; fill: {MUTED}; }}
  .sig {{ offset-path: path("{trace}"); animation: sig 6s 1s ease-in-out infinite; opacity: 0; }}
  .pulse {{ transform-box: fill-box; transform-origin: center; animation: pulse 2.8s ease-out infinite; }}
  @keyframes draw {{ to {{ stroke-dashoffset: 0 }} }}
  @keyframes sig {{ 0% {{offset-distance:0%;opacity:0}} 8% {{opacity:1}} 55% {{offset-distance:100%;opacity:1}} 62%,100% {{offset-distance:100%;opacity:0}} }}
  @keyframes pulse {{ 0% {{transform:scale(1);opacity:.6}} 70%,100% {{transform:scale(3.2);opacity:0}} }}
]]></style>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="{H}" fill="url(#dots)" mask="url(#dotMask)"/>
  <rect width="{W}" height="{H}" fill="url(#halo)"/>

  <g fill="none" stroke-width="1.4" stroke-linejoin="round">
    <path class="trace" d="{trace2}" stroke="{LINE}" pathLength="1"/>
    <path class="trace" d="{trace}" stroke="#3f3f46" pathLength="1"/>
  </g>
  {node_svg}
  <circle cx="930" cy="70" r="4" fill="{ACCENT}" />
  <circle cx="930" cy="70" r="4" fill="none" stroke="{ACCENT}" class="pulse"/>
  <circle r="2.6" fill="{ACCENT}" class="sig"/>

  <g >{logo_mark(44, 34, .72)}</g>
  <text class="meta" x="88" y="56">MANAS SAXENA <tspan fill="{FAINT}">/</tspan> PORTFOLIO <tspan fill="{FAINT}">/</tspan> 2026</text>
  <g >
    <circle cx="{W - 222}" cy="52" r="3.5" fill="{ACCENT}"/>
    <text class="meta" x="{W - 210}" y="56" fill="{INK_2}" style="fill:{SOFT}">OPEN TO INTERNSHIPS</text>
  </g>

  <text  x="40" y="166"><tspan class="first">Manas</tspan><tspan class="last" dx="18">Saxena</tspan><tspan class="last" style="fill:{ACCENT}">.</tspan></text>

  <text class="role" x="44" y="220">Full-Stack &amp; AI Engineer <tspan fill="{FAINT}">—</tspan> <tspan fill="{MUTED}">shipping systems that are correct, fast and tested.</tspan></text>
  <text class="sub" x="44" y="246">B.Tech CS &amp; AI · Newton School of Technology × Rishihood University · 2024–28</text>

  <line x1="44" y1="274" x2="{W - 44}" y2="274" stroke="{LINE_SOFT}"/>
  <g >
    <text class="meta" x="44" y="298">BASED IN INDIA</text>
    <text class="meta" x="{W / 2}" y="298" text-anchor="middle">REAL-TIME SYSTEMS · APPLIED AI · DATA</text>
    <text class="meta" x="{W - 44}" y="298" text-anchor="end" style="fill:{SOFT}">MANAS-SAXENA.VERCEL.APP <tspan fill="{ACCENT}">↗</tspan></text>
  </g>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{LINE}"/>
</svg>'''
    write("header.svg", svg)


# =====================================================================
# ABOUT (profile sheet)
# =====================================================================
ABOUT_ROWS = [
    ("EDUCATION", "B.Tech Computer Science & AI · Newton School of Technology × Rishihood University · 2024–28"),
    ("I BUILD", "Real-time platforms · AI agents and RAG · forecasting models · data stories"),
    ("CORE STACK", "TypeScript · React · Next.js · NestJS · Python · FastAPI · PostgreSQL · Redis"),
    ("I CARE ABOUT", "Concurrency, correctness, test coverage and p95 latency"),
    ("OFF KEYBOARD", "Current Vice President, Finance Club · workshops, investment simulations and the club's budget"),
    ("OPEN TO", "AI/ML and full-stack internships · freelance builds · anything where tech meets finance"),
]


def about():
    W = 1000
    top = 132
    RH = 44
    H = top + len(ABOUT_ROWS) * RH + 28
    rows = []
    for i, (k, v) in enumerate(ABOUT_ROWS):
        y = top + i * RH
        rows.append(f'''<g >
  <line x1="40" y1="{y}" x2="{W - 40}" y2="{y}" stroke="{LINE_SOFT}"/>
  <text class="k" x="40" y="{y + 27}">{esc(k)}</text>
  <text class="v" x="220" y="{y + 27}">{esc(v)}</text></g>''')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="About Manas Saxena">
<title>About · Manas Saxena</title>
<style><![CDATA[
  {base_css()}
  .lead {{ font: 500 26px {SANS}; letter-spacing: -.4px; fill: {INK}; }}
  .lead2 {{ font: 400 26px {SANS}; letter-spacing: -.4px; fill: {MUTED}; }}
  .it {{ font-family: {SERIF}; font-style: italic; font-weight: 400; font-size: 29px; }}
  .k {{ font: 500 11px {MONO}; letter-spacing: 1.6px; fill: {DIM}; }}
  .v {{ font: 400 15px {SANS}; fill: {INK_2}; }}
]]></style>
{panel(W, H)}
<text class="lead" x="40" y="62">I ship production-grade systems where <tspan class="it" fill="{ACCENT}">correctness</tspan> is measurable —</text>
<text class="lead2" x="40" y="98">race-safe, load-tested and covered by the tests that prove it.</text>
{''.join(rows)}
</svg>'''
    write("about.svg", svg)

# =====================================================================
# EXPERIENCE
# =====================================================================
EXPERIENCE = [
    dict(when="SEP — DEC 2026", where="Remote", role="AI & Full Stack Developer Intern", org="WisBees · TimeArrow Pvt. Ltd.",
         points=["Built an investment advisory platform: 14 pages and 12 APIs on Next.js, TypeScript and PostgreSQL",
                 "Portfolio scanner that turns CAS PDFs and broker CSV / XLSX files into 10 analyses",
                 "RAG copilot with a guard against ungrounded numbers, SEBI approval workflow, 172 tests"]),
    dict(when="MAY — JUL 2026", where="Rishihood University", role="Web Developer", org="Finanza Club",
         points=["Built the club website end to end: home, events, projects, members and a newsletter archive",
                 "Members publish through Sanity CMS without touching code; static pages stay fast on any phone"]),
]


def experience():
    W, y, rows = 1000, 0, []
    for i, e in enumerate(EXPERIENCE):
        if i:
            rows.append(f'<line x1="40" y1="{y}" x2="{W - 40}" y2="{y}" stroke="{LINE_SOFT}"/>')
        rows.append(f'''<circle cx="44" cy="{y + 41}" r="3.5" fill="{ACCENT if i == 0 else FAINT}"/>
<text class="k" x="58" y="{y + 45}">{esc(e["when"])}</text>
<text class="w" x="58" y="{y + 67}">{esc(e["where"])}</text>
<text x="260" y="{y + 47}"><tspan class="r">{esc(e["role"])}</tspan><tspan class="o" dx="12">{esc(e["org"])}</tspan></text>''')
        for j, pt in enumerate(e["points"]):
            py = y + 78 + j * 25
            rows.append(f'<line x1="260" y1="{py - 5}" x2="270" y2="{py - 5}" stroke="{FAINT}"/>'
                        f'<text class="p" x="282" y="{py}">{esc(pt)}</text>')
        y += 78 + len(e["points"]) * 25 + 10
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{y}" viewBox="0 0 {W} {y}" role="img" aria-label="Experience">
<title>Experience</title>
<style><![CDATA[
  .k {{ font: 500 11px {MONO}; letter-spacing: 1.6px; fill: {SOFT}; }}
  .w {{ font: 400 13px {SANS}; fill: {DIM}; }}
  .r {{ font: 600 19px {SANS}; letter-spacing: -.3px; fill: {INK}; }}
  .o {{ font: italic 400 19px {SERIF}; fill: {SOFT}; }}
  .p {{ font: 400 14.5px {SANS}; fill: {MUTED}; }}
]]></style>
{panel(W, y)}
{''.join(rows)}
</svg>'''
    write("experience.svg", svg)


# =====================================================================
# STACK (monochrome, replaces the colourful icon grid)
# =====================================================================
STACK = [
    ("LANGUAGES", ["TypeScript", "JavaScript", "Python", "C++", "SQL"]),
    ("FRONTEND", ["Next.js", "React", "Tailwind CSS", "Three.js", "Vite"]),
    ("BACKEND", ["Node.js", "NestJS", "Express", "FastAPI", "Prisma"]),
    ("DATA & CLOUD", ["PostgreSQL", "Redis", "MongoDB", "AWS", "Docker"]),
]
STACK_AI = ["LangGraph", "LangChain", "RAG", "Hugging Face", "scikit-learn", "Pandas", "PyTorch", "XGBoost", "Tableau"]


def stack():
    W = 1000
    cw = (W - 80) / 4
    rows = max(len(v) for _, v in STACK)
    top = 40
    col_h = 44 + rows * 30
    ai_y = top + col_h + 30
    H = ai_y + 92
    cols = []
    for i, (k, items) in enumerate(STACK):
        x = 40 + i * cw
        if i:
            cols.append(f'<line x1="{x - 1:.1f}" y1="{top}" x2="{x - 1:.1f}" y2="{top + col_h - 10}" stroke="{LINE_SOFT}"/>')
        pad = 0 if i == 0 else 24
        cols.append(f'<text class="k" x="{x + pad:.1f}" y="{top + 12}">{esc(k)}</text>')
        for j, it in enumerate(items):
            cols.append(f'<text class="v" x="{x + pad:.1f}" y="{top + 48 + j * 30}">{esc(it)}</text>')
    chips, px = [], 40
    for t in STACK_AI:
        w = len(t) * 7.4 + 26
        chips.append(f'<rect x="{px:.1f}" y="{ai_y + 30}" width="{w:.1f}" height="28" rx="14" fill="{SURFACE_2}" stroke="{LINE}"/>'
                     f'<text class="pl" x="{px + w / 2:.1f}" y="{ai_y + 48.5}" text-anchor="middle">{esc(t)}</text>')
        px += w + 8
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Tech stack">
<title>Tech stack</title>
<style><![CDATA[
  .k {{ font: 500 11px {MONO}; letter-spacing: 1.6px; fill: {DIM}; }}
  .v {{ font: 400 16px {SANS}; fill: {INK_2}; }}
  .pl {{ font: 500 12px {MONO}; fill: {SOFT}; }}
]]></style>
{panel(W, H)}
{''.join(cols)}
<line x1="40" y1="{ai_y - 8}" x2="{W - 40}" y2="{ai_y - 8}" stroke="{LINE_SOFT}"/>
<text class="k" x="40" y="{ai_y + 16}">AI · ML · DATA</text>
{''.join(chips)}
</svg>'''
    write("stack.svg", svg)


# =====================================================================
# BUTTONS (one SVG per button so each one is its own link)
# =====================================================================
def icon_svg(name, x, y, size, color):
    s = size / 24
    if name in STROKE:
        return (f'<path d="{ICONS[name]}" transform="translate({x} {y}) scale({s})" fill="none" stroke="{color}" '
                f'stroke-width="{2 / s * s * 1.0:.2f}" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>')
    return f'<path d="{ICONS[name]}" transform="translate({x} {y}) scale({s})" fill="{color}"/>'


def button(fname, label, icon=None, primary=False, trail=None, H=44):
    tw = len(label) * 7.35
    lead = 18 + (26 if icon else 0)
    W = round(lead + tw + (26 if trail else 0) + 20)
    if primary:
        bg, fg, stroke = ACCENT, BG, ACCENT
    else:
        bg, fg, stroke = SURFACE_2, INK, "#3f3f46"
    parts = []
    if icon:
        parts.append(icon_svg(icon, 18, (H - 16) / 2, 16, fg))
    parts.append(f'<text x="{lead}" y="{H / 2 + 5}" class="l">{esc(label)}</text>')
    if trail:
        parts.append(icon_svg(trail, lead + tw + 8, (H - 14) / 2, 14, fg))
    shine = ""
    if primary:
        shine = (f'<rect class="sh" x="-60" y="0" width="40" height="{H}" fill="url(#shine)" transform="skewX(-20)"/>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}">
<title>{esc(label)}</title>
<defs>
  <clipPath id="c"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="11"/></clipPath>
  <linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <linearGradient id="top" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="{.18 if primary else .06}"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>
</defs>
<style><![CDATA[
  .l {{ font: 600 14px {SANS}; letter-spacing: -.1px; fill: {fg}; }}
  .sh {{ animation: sh 5s 1s ease-in-out infinite; }}
  @keyframes sh {{ 0% {{transform:translateX(0) skewX(-20deg)}} 30%,100% {{transform:translateX({W + 140}px) skewX(-20deg)}} }}
  @media (prefers-reduced-motion: reduce) {{ .sh {{ animation: none; display: none; }} }}
]]></style>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="{bg}"/>
  <rect width="{W}" height="{H}" fill="url(#top)"/>
  {shine}
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="11" fill="none" stroke="{stroke}"/>
{''.join(parts)}
</svg>'''
    write(f"btn_{fname}.svg", svg)


def buttons():
    # project actions
    button("code", "View source", "github")
    button("live", "Live demo", None, True, "arrow")
    button("dashboard", "Open dashboard", "tableau", True, "arrow")
    button("app", "Open app", "streamlit", True, "arrow")
    # profile links
    button("portfolio", "Portfolio", "globe", True, "arrow")
    button("linkedin", "LinkedIn", "linkedin")
    button("email", "Email", "mail")
    button("leetcode", "LeetCode", "leetcode")
    button("codeforces", "Codeforces", "codeforces")
    button("codechef", "CodeChef", "codechef")
    button("kaggle", "Kaggle", "kaggle")
    # contact calls to action
    button("cta_email", "Email me", "mail", True, "arrow")
    button("cta_linkedin", "Connect on LinkedIn", "linkedin")
    button("cta_portfolio", "View portfolio", "globe")


# =====================================================================
# SECTION TITLES
# =====================================================================
def section(slug, idx, label, note):
    W, H = 1000, 64
    lw = len(label) * 15.2 + 8  # approx width of the 26px label
    x_line = 64 + lw + 20
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}">
<title>{esc(label)}</title>
<style><![CDATA[
  {base_css()}
  .idx {{ font: 500 12px {MONO}; letter-spacing: 1.5px; fill: {ACCENT}; }}
  .lbl {{ font: 600 26px {SANS}; letter-spacing: -.5px; fill: {INK}; }}
  .note {{ font: 500 11px {MONO}; letter-spacing: 1.6px; fill: {DIM}; }}
  @keyframes grow {{ from {{transform:scaleX(0)}} to {{transform:scaleX(1)}} }}
]]></style>
<g >
  <text class="idx" x="2" y="41">{esc(idx)}</text>
  <text class="lbl" x="64" y="43">{esc(label)}</text>
</g>
<line class="ln" x1="{x_line:.0f}" y1="34" x2="{W - 24 - len(note) * 8.2:.0f}" y2="34" stroke="{LINE}"/>
<text class="note" x="{W - 2}" y="38" text-anchor="end">{esc(note)}</text>
</svg>'''
    write(f"section_{slug}.svg", svg)


# =====================================================================
# PROJECT CARDS
# =====================================================================
def chip_w(t):
    return len(t) * 6.9 + 22


def card(c):
    W = c.get("W", 500)
    metrics = c["metrics"]
    desc_y = 140
    desc_end = desc_y + (len(c["desc"]) - 1) * 20
    my = desc_end + 30
    py = my + 80 if metrics else desc_end + 28
    H = py + 50

    status = c["status"]
    st_w = len(status) * 7.4 + 30

    desc = "".join(f'<text class="d" x="28" y="{desc_y + i * 20}">{esc(l)}</text>' for i, l in enumerate(c["desc"]))

    mtx = []
    if metrics:
        mw = (W - 56) / len(metrics)
        mtx.append(f'<line x1="28" y1="{my}" x2="{W - 28}" y2="{my}" stroke="{LINE_SOFT}"/>')
        for i, (num, lbl) in enumerate(metrics):
            x = 28 + i * mw
            if i:
                mtx.append(f'<line x1="{x - 1:.1f}" y1="{my + 14}" x2="{x - 1:.1f}" y2="{my + 54}" stroke="{LINE_SOFT}"/>')
            pad = 0 if i == 0 else 18
            mtx.append(f'''<g >
  <text class="mn" x="{x + pad:.1f}" y="{my + 38}">{esc(num)}</text>
  <text class="ml" x="{x + pad:.1f}" y="{my + 56}">{esc(lbl)}</text></g>''')

    chips, px = [], 28
    for t in c["tech"]:
        w = chip_w(t)
        if px + w > W - 28:
            break
        chips.append(f'<rect x="{px:.1f}" y="{py}" width="{w:.1f}" height="24" rx="12" fill="{SURFACE_2}" stroke="{LINE}"/>'
                     f'<text class="pl" x="{px + w / 2:.1f}" y="{py + 16}" text-anchor="middle">{esc(t)}</text>')
        px += w + 8

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(c['title'])}: {esc(c['subtitle'])}">
<title>{esc(c['title'])} · {esc(c['subtitle'])}</title>
<defs>
  <clipPath id="clip-{c['id']}"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16"/></clipPath>
  <radialGradient id="rg-{c['id']}" cx="1" cy="0" r=".75"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".055"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>
</defs>
<style><![CDATA[
  {base_css()}
  .idx {{ font: 500 11px {MONO}; letter-spacing: 1.6px; fill: {ACCENT}; }}
  .cat {{ font: 500 11px {MONO}; letter-spacing: 1.6px; fill: {DIM}; }}
  .ti {{ font: 700 30px {SANS}; letter-spacing: -.8px; fill: {INK}; }}
  .st {{ font: italic 400 19px {SERIF}; fill: {SOFT}; }}
  .d {{ font: 400 13.5px {SANS}; fill: {MUTED}; }}
  .mn {{ font: 600 24px {SANS}; letter-spacing: -.5px; fill: {INK}; }}
  .ml {{ font: 500 10.5px {MONO}; letter-spacing: .6px; fill: {DIM}; }}
  .pl {{ font: 500 11px {MONO}; fill: {SOFT}; }}
  .chip {{ font: 500 10.5px {MONO}; letter-spacing: 1.4px; fill: {SOFT}; }}
]]></style>
<g clip-path="url(#clip-{c['id']})">
  <rect width="{W}" height="{H}" fill="{SURFACE}"/>
  <rect width="{W}" height="{H}" fill="url(#rg-{c['id']})"/>
  <g >
    <text class="idx" x="28" y="40">{esc(c['idx'])}</text>
    <text class="cat" x="56" y="40">{esc(c['cat'])}</text>
    <rect x="{W - 28 - st_w:.1f}" y="24" width="{st_w:.1f}" height="24" rx="12" fill="none" stroke="{LINE}"/>
    <circle cx="{W - 28 - st_w + 14:.1f}" cy="36" r="3" fill="{ACCENT}"/>
    <text class="chip" x="{W - 28 - st_w + 23:.1f}" y="40">{esc(status)}</text>
  </g>
  <g >
    <text class="ti" x="27" y="86">{esc(c['title'])}</text>
    <text class="st" x="28" y="{desc_y - 26}">{esc(c['subtitle'])}</text>
  </g>
  <g >{desc}</g>
  {''.join(mtx)}
  <g >{''.join(chips)}</g>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{LINE}"/>
</svg>'''
    write(f"card_{c['id']}.svg", svg)


CARDS = [
    dict(id="dugout", W=1000, status="LIVE", idx="01", cat="FEATURED · REAL-TIME SPORTS PLATFORM",
         title="The Dugout", subtitle="Live player auctions and tournaments for five sports",
         desc=["Owners bid from their phones and every screen sees the same price and clock; the squads then play scored leagues and knockouts.",
               "Atomic Redis Lua scripts pick exactly one winner per bid; PostgreSQL keeps an append-only event log with row-level security."],
         metrics=[("20ms", "p95 bid decision, 100 bidders"), ("16ms", "p99 to reach every screen"),
                  ("~350", "tests on every push"), ("1,596", "players ready to bid on")],
         tech=["TypeScript", "React", "NestJS", "PostgreSQL", "Redis", "Lua", "Socket.IO", "Playwright"]),
    dict(id="hireflow", status="LIVE", idx="02", cat="HIRING PLATFORM + ATS",
         title="HireFlow", subtitle="Two-sided hiring platform and ATS",
         desc=["Job seekers track applications; companies run their pipeline.",
               "Postgres exclusion constraints make double-booking impossible."],
         metrics=[("441", "tests in CI"), ("97%", "API coverage"), ("<25ms", "p95 at 50 users")],
         tech=["Next.js", "NestJS", "PostgreSQL", "pg-boss", "RBAC"]),
    dict(id="resolveiq", status="OPEN SOURCE", idx="03", cat="AI SUPPORT",
         title="ResolveIQ", subtitle="Support ticket intelligence",
         desc=["Drafts cited replies with RAG, routes each ticket to a queue and",
               "predicts escalation risk, showing the reasons behind it."],
         metrics=[("34/40", "tickets routed right"), ("88%", "test coverage"), ("289ms", "median API time")],
         tech=["FastAPI", "React", "ChromaDB", "XGBoost", "MLflow"]),
    dict(id="finsight", status="LIVE", idx="04", cat="AI FINTECH",
         title="FinSight AI", subtitle="Personal-finance forecasting and advisory",
         desc=["Time-series spend forecasts, overspend risk, anomaly detection",
               "and Monte Carlo goal planning, plus a guarded LLM advisor."],
         metrics=[("RAG", "grounded advisor"), ("PII", "guardrails"), ("CI/CD", "with Docker")],
         tech=["FastAPI", "React", "MongoDB", "scikit-learn", "Docker"]),
    dict(id="bidverse", status="LIVE", idx="05", cat="REAL-TIME MARKETPLACE",
         title="BidVerse", subtitle="A MERN auction marketplace",
         desc=["Race-safe bidding: simultaneous equal bids resolve to one",
               "winner and one HTTP 409. Idempotent bids, auto-settled fees."],
         metrics=[("30+", "REST APIs"), ("16", "pages shipped"), ("6", "Mongo pipelines")],
         tech=["React", "Node.js", "Express", "MongoDB", "Groq AI"]),
    dict(id="churnly", status="LIVE", idx="06", cat="AGENTIC AI",
         title="Churnly", subtitle="Explains why customers churn",
         desc=["A 21-node LangGraph pipeline: survival analysis, corrected stats,",
               "adversarial LLM review and RAG into a cited retention playbook."],
         metrics=[("21", "LangGraph nodes"), ("CoxPH", "+ Kaplan-Meier"), ("CI", "tested pipeline")],
         tech=["LangGraph", "FastAPI", "Next.js", "DuckDB", "RAG"]),
    dict(id="orbyt", status="LIVE", idx="07", cat="LLM INFRASTRUCTURE",
         title="Orbyt", subtitle="A self-hosted, OpenAI-compatible LLM gateway",
         desc=["Drop-in /v1/chat/completions with fallback chains, BYOK,",
               "cost and latency routing over a Redis key pool, SSE tracing."],
         metrics=[("40+", "error classes"), ("5 + 7", "apps + packages"), ("SSE", "live tracing")],
         tech=["TypeScript", "Next.js", "Redis", "Prisma", "PostgreSQL"]),
    dict(id="fraud", status="TABLEAU", idx="08", cat="DATA ANALYTICS",
         title="Fraud Detection", subtitle="Analytics on 1M card transactions",
         desc=["ETL and EDA across 50,000 accounts (2022–24), surfacing card-",
               "not-present, night-time and missing-2FA risk drivers."],
         metrics=[("1M", "transactions"), ("$12.52M", "fraud isolated"), ("1.71%", "of total volume")],
         tech=["Python", "Pandas", "Statistics", "Tableau"]),
    dict(id="rhomis", status="TABLEAU", idx="09", cat="DATA SCIENCE · TEAM",
         title="RHoMIS Analytics", subtitle="Food security across 35 countries",
         desc=["Team capstone: ETL from 1,599 variables to 46 indicators,",
               "chi-square, logistic regression and k-means profiling."],
         metrics=[("54,873", "households"), ("35", "countries"), ("7", "KPIs on Tableau")],
         tech=["Python", "scikit-learn", "K-Means", "Tableau"]),
]


LAB = [
    dict(id="metroflow", status="LIVE", idx="10", cat="DEEP LEARNING · TEAM",
         title="MetroFlow", subtitle="Traffic forecasting with graph networks",
         desc=["A DCRNN + XGBoost hybrid on 207 Los Angeles road sensors:",
               "13–14% lower error than XGBoost under a leak-free protocol."],
         metrics=[], tech=["PyTorch", "GNN", "XGBoost", "Streamlit"]),
    dict(id="auraroast", status="LIVE", idx="11", cat="COMMERCE + AI",
         title="AuraRoast", subtitle="Specialty-coffee commerce platform",
         desc=["Idempotent orders, atomic table booking, a live delivery map,",
               "UPI payments and an AI barista that fills your cart."],
         metrics=[], tech=["Next.js", "Drizzle", "PostgreSQL", "Three.js", "Groq"]),
    dict(id="axiom", status="LIVE", idx="12", cat="MULTI-MODEL AI",
         title="Axiom AI", subtitle="Multi-model AI workspace",
         desc=["Routes every task to the right engine: Groq for sub-second",
               "answers, Cerebras for deep reasoning, in one interface."],
         metrics=[], tech=["React", "Node.js", "Groq", "Cerebras"]),
    dict(id="cartify", status="CODE", idx="13", cat="AI E-COMMERCE",
         title="Cartify AI", subtitle="AI-powered e-commerce platform",
         desc=["A conversational shopping assistant, personalised",
               "recommendations and intelligent search filtering."],
         metrics=[], tech=["MongoDB", "Express", "React", "Node.js"]),
]


# =====================================================================
# RECOGNITION
# =====================================================================
def achievements():
    # the first item spans the full width, the rest form a two-column grid
    items = [
        ("Top 20", "ALL-INDIA · NATIONAL HACKATHON · 2026", "Cars24 Car-a-thon", "PIT-24: a pit-lane assembly line that cleans a used car every 24 seconds, backed by a replayable 3D simulation"),
        ("1st", "HACKATHON WINNER", "Cyber Security Hackathon", "First place at Rishihood University"),
        ("Gold", "QUANT CHALLENGE", "WorldQuant BRAIN", "Gold level in the WorldQuant Challenge"),
        ("2025", "EMERGING TALENT", "Naukri Young Turks", "National recognition from Naukri.com"),
        ("VP", "VICE PRESIDENT · PRESENT", "Finance Club", "FinSetu India–US collab · Zerodha-partnered quiz"),
    ]
    W, th, gap = 1000, 120, 12
    H = 3 * th + 2 * gap
    tiles = []
    for i, (big, kicker, title, desc) in enumerate(items):
        tw = W if i == 0 else 492
        x = 0 if i == 0 or i % 2 else 508
        y = 0 if i == 0 else (1 + (i - 1) // 2) * (th + gap)
        tiles.append(f'''<g >
  <rect x="{x + .5}" y="{y + .5}" width="{tw - 1}" height="{th - 1}" rx="14" fill="{SURFACE}" stroke="{LINE}"/>
  <text class="big" x="{x + 28}" y="{y + 72}">{esc(big)}</text>
  <line x1="{x + 140}" y1="{y + 28}" x2="{x + 140}" y2="{y + th - 28}" stroke="{LINE_SOFT}"/>
  <text class="k" x="{x + 162}" y="{y + 40}">{esc(kicker)}</text>
  <text class="tt" x="{x + 162}" y="{y + 66}">{esc(title)}</text>
  <text class="dd" x="{x + 162}" y="{y + 90}">{esc(desc)}</text>
</g>''')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Recognition and leadership">
<title>Recognition and leadership</title>
<style><![CDATA[
  {base_css()}
  .big {{ font: italic 400 40px {SERIF}; fill: {ACCENT}; }}
  .k {{ font: 500 10.5px {MONO}; letter-spacing: 1.6px; fill: {DIM}; }}
  .tt {{ font: 600 19px {SANS}; letter-spacing: -.3px; fill: {INK}; }}
  .dd {{ font: 400 13px {SANS}; fill: {MUTED}; }}
]]></style>
{''.join(tiles)}
</svg>'''
    write("achievements.svg", svg)


# =====================================================================
# FOOTER
# =====================================================================
def footer():
    W, H = 1000, 96
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Manas Saxena">
<title>Manas Saxena</title>
<style><![CDATA[
  {base_css()}
  .q {{ font: italic 400 22px {SERIF}; fill: {SOFT}; }}
  .meta {{ font: 500 11px {MONO}; letter-spacing: 1.6px; fill: {DIM}; }}
  @keyframes grow {{ from {{transform:scaleX(0)}} to {{transform:scaleX(1)}} }}
]]></style>
<line class="ln" x1="0" y1="12" x2="{W}" y2="12" stroke="{LINE}"/>
<circle cx="{W / 2}" cy="12" r="3.5" fill="{ACCENT}"/>
<text class="q" x="{W / 2}" y="54" text-anchor="middle">Make it work, make it right, make it fast — then write the test that proves it.</text>
<text class="meta" x="{W / 2}" y="84" text-anchor="middle">MANAS SAXENA <tspan fill="{FAINT}">·</tspan> FULL-STACK &amp; AI ENGINEER <tspan fill="{FAINT}">·</tspan> INDIA</text>
</svg>'''
    write("footer.svg", svg)


if __name__ == "__main__":
    header()
    about()
    experience()
    stack()
    for slug, idx, label, note in [
        ("about", "01", "About", "WHO I AM"),
        ("experience", "02", "Experience", "SHIPPED FOR REAL USERS"),
        ("projects", "03", "Selected work", "2025 — 2026"),
        ("lab", "04", "More projects", "FROM THE LAB"),
        ("stack", "05", "Stack", "TOOLS I SHIP WITH"),
        ("achievements", "06", "Recognition", "WINS AND ROLES"),
        ("stats", "07", "GitHub activity", "AT A GLANCE"),
        ("connect", "08", "Contact", "LET'S TALK"),
    ]:
        section(slug, idx, label, note)
    for c in CARDS + LAB:
        card(c)
    achievements()
    footer()
    buttons()
