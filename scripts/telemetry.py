#!/usr/bin/env python3
"""Generate a cosmos-themed GitHub telemetry card (SVG) from the GitHub GraphQL API.

Usage:
  GH_TOKEN=... python3 telemetry.py <username> <out.svg>
  python3 telemetry.py <username> <out.svg> --mock     # offline preview with fake data
"""
import json, os, random, sys, datetime, urllib.request
from html import escape

VOID, INDIGO = "#05061a", "#1a1145"
VIOLET, LAV, CYAN, PINK, GOLD, STAR = "#8c7cff", "#c4b5ff", "#5ce1e6", "#ff7ac6", "#ffd479", "#e8e8ff"
LEVELS = ["#161040", "#352a6b", "#584db8", "#8c7cff", "#5ce1e6"]
LANG_COLORS = [CYAN, PINK, GOLD, VIOLET, LAV, "#7be0a6", "#ff9f7a", "#9fb4ff"]

QUERY = """
query($login:String!){
  user(login:$login){
    followers{totalCount}
    pullRequests{totalCount}
    issues{totalCount}
    repositories(ownerAffiliations:OWNER,isFork:false,first:100,privacy:PUBLIC){
      totalCount
      nodes{ stargazerCount languages(first:10,orderBy:{field:SIZE,direction:DESC}){ edges{ size node{ name } } } }
    }
    contributionsCollection{
      totalCommitContributions
      contributionCalendar{ totalContributions weeks{ contributionDays{ date contributionCount } } }
    }
  }
}
"""


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "cosmos-telemetry"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if "errors" in payload:
        raise SystemExit(f"GraphQL error: {payload['errors']}")
    return payload["data"]["user"]


def mock():
    random.seed(3)
    weeks, d = [], datetime.date.today() - datetime.timedelta(days=364)
    for _ in range(53):
        days = []
        for _ in range(7):
            days.append({"date": d.isoformat(), "contributionCount": 0 if random.random() < .45 else random.randint(1, 12)})
            d += datetime.timedelta(days=1)
        weeks.append({"contributionDays": days})
    return {
        "followers": {"totalCount": 12}, "pullRequests": {"totalCount": 9}, "issues": {"totalCount": 4},
        "repositories": {"totalCount": 18, "nodes": [
            {"stargazerCount": 5, "languages": {"edges": [{"size": 9000, "node": {"name": "Python"}}, {"size": 4000, "node": {"name": "Jupyter Notebook"}}]}},
            {"stargazerCount": 2, "languages": {"edges": [{"size": 5000, "node": {"name": "Java"}}, {"size": 3000, "node": {"name": "C"}}, {"size": 1500, "node": {"name": "HTML"}}]}},
            {"stargazerCount": 1, "languages": {"edges": [{"size": 2500, "node": {"name": "JavaScript"}}, {"size": 1200, "node": {"name": "C++"}}]}}]},
        "contributionsCollection": {"totalCommitContributions": 342,
                                    "contributionCalendar": {"totalContributions": 517, "weeks": weeks}},
    }


def streaks(days):
    today = datetime.date.today().isoformat()
    days = [d for d in days if d["date"] <= today]
    longest = cur = 0
    for d in days:
        cur = cur + 1 if d["contributionCount"] > 0 else 0
        longest = max(longest, cur)
    # current streak: allow today to be empty
    cur, i = 0, len(days) - 1
    if i >= 0 and days[i]["contributionCount"] == 0:
        i -= 1
    while i >= 0 and days[i]["contributionCount"] > 0:
        cur += 1
        i -= 1
    return cur, longest


def build(login, u, fonts_css):
    cc = u["contributionsCollection"]
    cal = cc["contributionCalendar"]
    weeks = cal["weeks"][-53:]
    all_days = [d for w in weeks for d in w["contributionDays"]]
    cur, longest = streaks(all_days)
    repos = u["repositories"]["nodes"]
    stars = sum(r["stargazerCount"] for r in repos)
    langs = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:6]
    total = sum(v for _, v in top) or 1

    W, H = 900, 480
    ORB = "font-family:'Unbounded','Segoe UI',sans-serif"
    SPM = "font-family:'Space Grotesk','Segoe UI',sans-serif"
    rnd = random.Random(5)
    bgstars = "".join(
        f'<circle cx="{rnd.randint(8, W-8)}" cy="{rnd.randint(6, H-6)}" r="{rnd.choice([.7, 1, 1.3])}" fill="{STAR}">'
        f'<animate attributeName="opacity" values="0.1;0.9;0.1" dur="{2+rnd.random()*3:.1f}s" begin="{rnd.random()*4:.1f}s" repeatCount="indefinite"/></circle>'
        for _ in range(60))

    def tile(x, y, w, h, label, value, color, delay):
        return (f'<g opacity="0"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{INDIGO}" fill-opacity="0.7" stroke="{color}" stroke-opacity="0.55"/>'
                f'<text x="{x+16}" y="{y+26}" style="{SPM};font-size:12px" fill="{LAV}">{label}</text>'
                f'<text x="{x+16}" y="{y+h-16}" style="{ORB};font-weight:700;font-size:28px" fill="{color}">{value}</text>'
                f'<animate attributeName="opacity" values="0;1" dur="0.8s" begin="{delay}s" fill="freeze"/></g>')

    fmt = lambda n: f"{n:,}"
    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="GitHub telemetry for {escape(login)}">
<style>{fonts_css}</style>
<defs><linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{VOID}"/><stop offset="0.6" stop-color="{INDIGO}"/><stop offset="1" stop-color="#0a2447"/></linearGradient>
<radialGradient id="n1"><stop offset="0" stop-color="{PINK}" stop-opacity="0.22"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>
<radialGradient id="n2"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0.3"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
<clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="url(#sky)"/>
<ellipse cx="120" cy="60" rx="260" ry="110" fill="url(#n2)"/><ellipse cx="780" cy="430" rx="300" ry="110" fill="url(#n1)"/>
{bgstars}
<text x="30" y="42" style="{ORB};font-weight:700;font-size:18px;letter-spacing:3px" fill="{CYAN}">GITHUB TELEMETRY</text>
<text x="870" y="42" text-anchor="end" style="{SPM};font-size:13px" fill="{LAV}">@{escape(login)}  |  {fmt(u['followers']['totalCount'])} followers</text>''']

    tw = 195
    for i, (lab, val, col) in enumerate([
            ("STARS EARNED", fmt(stars), GOLD), ("COMMITS / YEAR", fmt(cc["totalCommitContributions"]), CYAN),
            ("PULL REQUESTS", fmt(u["pullRequests"]["totalCount"]), PINK), ("REPOSITORIES", fmt(u["repositories"]["totalCount"]), LAV)]):
        out.append(tile(30 + i * (tw + 20), 62, tw, 76, lab, val, col, 0.2 + i * 0.15))
    sw = 270
    for i, (lab, val, col) in enumerate([
            ("CURRENT STREAK", f"{cur} days", CYAN), ("LONGEST STREAK (1Y)", f"{longest} days", PINK),
            ("CONTRIBUTIONS (1Y)", fmt(cal["totalContributions"]), GOLD)]):
        out.append(tile(30 + i * (sw + 15), 152, sw, 76, lab, val, col, 0.8 + i * 0.15))

    # languages
    out.append(f'<text x="30" y="262" style="{SPM};font-size:12px" fill="{LAV}">TOP LANGUAGES</text>')
    x = 30
    bar = ""
    for i, (n, v) in enumerate(top):
        w = max(4, 840 * v / total)
        bar += f'<rect x="{x:.1f}" y="272" width="{w:.1f}" height="12" fill="{LANG_COLORS[i % 8]}"/>'
        x += w
    out.append(f'<clipPath id="lb"><rect x="30" y="272" width="840" height="12" rx="6"/></clipPath>'
               f'<g clip-path="url(#lb)" opacity="0">{bar}<animate attributeName="opacity" values="0;1" dur="1s" begin="1s" fill="freeze"/></g>')
    for i, (n, v) in enumerate(top):
        lx = 30 + i * 142
        out.append(f'<circle cx="{lx+5}" cy="306" r="5" fill="{LANG_COLORS[i % 8]}"/>'
                   f'<text x="{lx+16}" y="310" style="{SPM};font-size:12px" fill="{STAR}">{escape(n if len(n) <= 11 else n[:10] + "…")} {100*v/total:.0f}%</text>')

    # heatmap
    out.append(f'<text x="30" y="346" style="{SPM};font-size:12px" fill="{LAV}">STAR MAP  (last year of activity)</text>')
    mx = max([d["contributionCount"] for d in all_days] + [1])
    step, cell, y0 = 840 / 53, 11, 358
    for wi, w in enumerate(weeks):
        for di, d in enumerate(w["contributionDays"]):
            c = d["contributionCount"]
            lvl = 0 if c == 0 else min(4, 1 + int(3 * (c - 1) / max(mx - 1, 1) + 0.5))
            tw_ = (f'<animate attributeName="opacity" values="1;0.55;1" dur="{3+((wi*7+di)%5)}s" begin="{(wi*di)%4}s" repeatCount="indefinite"/>' if lvl >= 3 else "")
            out.append(f'<rect x="{30+wi*step:.1f}" y="{y0+di*14}" width="{cell}" height="{cell}" rx="3" fill="{LEVELS[lvl]}">{tw_}</rect>')
    out.append(f'<text x="870" y="{H-12}" text-anchor="end" style="{SPM};font-size:10px" fill="{LAV}" fill-opacity="0.7">updated {datetime.date.today().isoformat()} UTC</text>')
    out.append("</g></svg>")
    return "\n".join(out)


def main():
    login, outp = sys.argv[1], sys.argv[2]
    fonts = open("work/fonts.css").read()
    data = mock() if "--mock" in sys.argv else fetch(login, os.environ["GH_TOKEN"])
    os.makedirs(os.path.dirname(os.path.abspath(outp)), exist_ok=True)
    open(outp, "w").write(build(login, data, fonts))
    print("wrote", outp)


if __name__ == "__main__":
    main()
