#!/usr/bin/env python3
"""Generate a cosmos-themed LeetCode stats card (SVG) from LeetCode's public GraphQL API.

Usage:
  python3 leetcode.py <leetcode-username> <out.svg>
  python3 leetcode.py <leetcode-username> <out.svg> --mock    # offline preview with fake data
"""
import json, os, random, sys, datetime, urllib.request
from html import escape

VOID, INDIGO = "#05061a", "#1a1145"
VIOLET, LAV, CYAN, PINK, GOLD, STAR = "#8c7cff", "#c4b5ff", "#5ce1e6", "#ff7ac6", "#ffd479", "#e8e8ff"
LEVELS = ["#161040", "#352a6b", "#584db8", "#8c7cff", "#5ce1e6"]
DIFF = {"Easy": CYAN, "Medium": GOLD, "Hard": PINK}

QUERY = """
query userProfile($username: String!) {
  allQuestionsCount { difficulty count }
  matchedUser(username: $username) {
    profile { ranking }
    submitStatsGlobal { acSubmissionNum { difficulty count submissions } }
    userCalendar { streak totalActiveDays submissionCalendar }
  }
}
"""


def fetch(username):
    req = urllib.request.Request(
        "https://leetcode.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"username": username}}).encode(),
        headers={"Content-Type": "application/json", "Referer": "https://leetcode.com",
                 "User-Agent": "Mozilla/5.0 cosmos-leetcode-card"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if payload.get("errors") or not payload.get("data", {}).get("matchedUser"):
        raise SystemExit(f"LeetCode API problem: {payload.get('errors') or 'user not found / profile private'}")
    return payload["data"]


def mock():
    random.seed(9)
    today = datetime.datetime.now(datetime.timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    cal = {}
    for i in range(300):
        if random.random() < 0.35:
            cal[str(int((today - datetime.timedelta(days=i)).timestamp()))] = random.randint(1, 9)
    return {
        "allQuestionsCount": [{"difficulty": "All", "count": 3500}, {"difficulty": "Easy", "count": 880},
                              {"difficulty": "Medium", "count": 1840}, {"difficulty": "Hard", "count": 780}],
        "matchedUser": {
            "profile": {"ranking": 412345},
            "submitStatsGlobal": {"acSubmissionNum": [
                {"difficulty": "All", "count": 142, "submissions": 310}, {"difficulty": "Easy", "count": 85, "submissions": 160},
                {"difficulty": "Medium", "count": 50, "submissions": 120}, {"difficulty": "Hard", "count": 7, "submissions": 30}]},
            "userCalendar": {"streak": 6, "totalActiveDays": 97, "submissionCalendar": json.dumps(cal)},
        },
    }


def build(username, d, fonts_css):
    m = d["matchedUser"]
    total = {x["difficulty"]: x["count"] for x in d["allQuestionsCount"]}
    ac = {x["difficulty"]: x for x in m["submitStatsGlobal"]["acSubmissionNum"]}
    solved, all_q = ac["All"]["count"], max(total.get("All", 1), 1)
    subs = ac["All"]["submissions"]
    accept = f"{100 * solved / subs:.0f}%" if subs else "n/a"
    cal = m["userCalendar"]
    raw = json.loads(cal["submissionCalendar"] or "{}")
    by_day = {}
    for ts, c in raw.items():
        day = datetime.datetime.fromtimestamp(int(ts), datetime.timezone.utc).date()
        by_day[day] = by_day.get(day, 0) + c
    today = datetime.datetime.now(datetime.timezone.utc).date()
    start = today - datetime.timedelta(days=today.weekday() + 1 + 52 * 7 - 7)  # Sunday ~53 weeks ago
    start = start - datetime.timedelta(days=(start.weekday() + 1) % 7)
    W, H = 900, 400
    ORB = "font-family:'Unbounded','Segoe UI',sans-serif"
    SPM = "font-family:'Space Grotesk','Segoe UI',sans-serif"
    rnd = random.Random(8)
    stars = "".join(
        f'<circle cx="{rnd.randint(8, W-8)}" cy="{rnd.randint(6, H-6)}" r="{rnd.choice([.7, 1, 1.3])}" fill="{STAR}">'
        f'<animate attributeName="opacity" values="0.1;0.9;0.1" dur="{2+rnd.random()*3:.1f}s" begin="{rnd.random()*4:.1f}s" repeatCount="indefinite"/></circle>'
        for _ in range(55))
    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="LeetCode stats for {escape(username)}: {solved} problems solved">
<style>{fonts_css}</style>
<defs><linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{VOID}"/><stop offset="0.6" stop-color="{INDIGO}"/><stop offset="1" stop-color="#0a2447"/></linearGradient>
<radialGradient id="n1"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0.3"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
<radialGradient id="n2"><stop offset="0" stop-color="{PINK}" stop-opacity="0.2"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>
<linearGradient id="ring" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="url(#sky)"/>
<ellipse cx="700" cy="70" rx="260" ry="110" fill="url(#n1)"/><ellipse cx="120" cy="380" rx="300" ry="100" fill="url(#n2)"/>
{stars}
<text x="30" y="42" style="{ORB};font-weight:700;font-size:18px;letter-spacing:3px" fill="{CYAN}">LEETCODE MISSION LOG</text>
<text x="870" y="42" text-anchor="end" style="{SPM};font-size:13px" fill="{LAV}">@{escape(username)}  |  global rank #{m["profile"]["ranking"]:,}</text>''']

    # ring
    cx, cy, R = 130, 150, 62
    circ = 2 * 3.14159265 * R
    frac = min(1.0, solved / all_q)
    out.append(f'''<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#161040" stroke-width="14"/>
<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="url(#ring)" stroke-width="14" stroke-linecap="round" stroke-dasharray="0 {circ:.1f}" transform="rotate(-90 {cx} {cy})">
<animate attributeName="stroke-dasharray" values="0 {circ:.1f};{max(frac*circ, 6):.1f} {circ:.1f}" dur="1.6s" fill="freeze"/></circle>
<circle cx="{cx}" cy="{cy}" r="{R+16}" fill="none" stroke="{VIOLET}" stroke-opacity="0.35" stroke-dasharray="3 7"><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="30s" repeatCount="indefinite"/></circle>
<text x="{cx}" y="{cy+8}" text-anchor="middle" style="{ORB};font-weight:700;font-size:30px" fill="{STAR}">{solved}</text>
<text x="{cx}" y="{cy+28}" text-anchor="middle" style="{SPM};font-size:11px" fill="{LAV}">of {all_q:,} solved</text>''')

    # difficulty bars
    bx, bw = 270, 330
    for i, k in enumerate(["Easy", "Medium", "Hard"]):
        y = 96 + i * 50
        s, t = ac[k]["count"], max(total.get(k, 1), 1)
        col = DIFF[k]
        out.append(f'''<text x="{bx}" y="{y}" style="{SPM};font-size:13px" fill="{col}">{k.upper()}</text>
<text x="{bx+bw}" y="{y}" text-anchor="end" style="{SPM};font-size:13px" fill="{STAR}">{s} / {t:,}</text>
<rect x="{bx}" y="{y+10}" width="{bw}" height="10" rx="5" fill="#161040"/>
<rect x="{bx}" y="{y+10}" width="0" height="10" rx="5" fill="{col}"><animate attributeName="width" values="0;{max(bw*s/t, 6):.1f}" dur="1.4s" begin="{0.3+i*0.2:.1f}s" fill="freeze"/></rect>''')

    # side tiles
    def tile(x, y, label, value, col, delay):
        return (f'<g opacity="0"><rect x="{x}" y="{y}" width="110" height="66" rx="12" fill="{INDIGO}" fill-opacity="0.7" stroke="{col}" stroke-opacity="0.55"/>'
                f'<text x="{x+12}" y="{y+22}" style="{SPM};font-size:10px" fill="{LAV}">{label}</text>'
                f'<text x="{x+12}" y="{y+52}" style="{ORB};font-weight:700;font-size:16px" fill="{col}">{value}</text>'
                f'<animate attributeName="opacity" values="0;1" dur="0.8s" begin="{delay}s" fill="freeze"/></g>')
    out.append(tile(640, 70, "ACCEPTANCE", accept, CYAN, 0.5))
    out.append(tile(760, 70, "SUBMISSIONS", f"{subs:,}", LAV, 0.7))
    out.append(tile(640, 150, "ACTIVE DAYS", str(cal["totalActiveDays"]), GOLD, 0.9))
    out.append(tile(760, 150, "STREAK", f"{cal['streak']} days", PINK, 1.1))

    # star map
    out.append(f'<text x="30" y="262" style="{SPM};font-size:12px" fill="{LAV}">STAR MAP  (submissions, last year)</text>')
    vals = [by_day.get(start + datetime.timedelta(days=i), 0) for i in range(53 * 7)]
    mx = max(vals + [1])
    step, cell, y0 = 840 / 53, 11, 274
    for wi in range(53):
        for di in range(7):
            day = start + datetime.timedelta(days=wi * 7 + di)
            if day > today:
                continue
            c = vals[wi * 7 + di]
            lvl = 0 if c == 0 else min(4, 1 + int(3 * (c - 1) / max(mx - 1, 1) + 0.5))
            tw = (f'<animate attributeName="opacity" values="1;0.55;1" dur="{3+((wi*7+di)%5)}s" begin="{(wi*di)%4}s" repeatCount="indefinite"/>' if lvl >= 3 else "")
            out.append(f'<rect x="{30+wi*step:.1f}" y="{y0+di*14}" width="{cell}" height="{cell}" rx="3" fill="{LEVELS[lvl]}">{tw}</rect>')
    out.append(f'<text x="870" y="{H-10}" text-anchor="end" style="{SPM};font-size:10px" fill="{LAV}" fill-opacity="0.7">updated {datetime.date.today().isoformat()} UTC</text>')
    out.append("</g></svg>")
    return "\n".join(out)


def main():
    user, outp = sys.argv[1], sys.argv[2]
    fonts = open("work/fonts.css").read()
    data = mock() if "--mock" in sys.argv else fetch(user)
    os.makedirs(os.path.dirname(os.path.abspath(outp)), exist_ok=True)
    open(outp, "w").write(build(user, data, fonts))
    print("wrote", outp)


if __name__ == "__main__":
    main()
