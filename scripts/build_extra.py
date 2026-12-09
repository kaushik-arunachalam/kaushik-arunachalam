import os, re, json, base64, random
from html import escape
ROOT = os.getcwd()
OUT = ROOT + "/dist"
FD = ROOT + "/node_modules/@fontsource"
SI = ROOT + "/node_modules/simple-icons/icons"

VOID, INDIGO = "#05061a", "#1a1145"
VIOLET, LAV, CYAN, PINK, GOLD, STAR = "#8c7cff", "#c4b5ff", "#5ce1e6", "#ff7ac6", "#ffd479", "#e8e8ff"
ACC = [CYAN, LAV, PINK, GOLD]


def b64(p):
    return base64.b64encode(open(p, "rb").read()).decode()


def face(name, file, weight):
    return (f"@font-face{{font-family:'{name}';font-weight:{weight};"
            f"src:url(data:font/woff2;base64,{b64(file)}) format('woff2');}}")


ORB7 = face("Unbounded", f"{FD}/unbounded/files/unbounded-latin-700-normal.woff2", 700)
ORB5 = face("Unbounded", f"{FD}/unbounded/files/unbounded-latin-500-normal.woff2", 500)
SPM = face("Space Grotesk", f"{FD}/space-grotesk/files/space-grotesk-latin-400-normal.woff2", 400)
ORBF = "font-family:'Unbounded','Segoe UI',sans-serif"
SPMF = "font-family:'Space Grotesk','Segoe UI',sans-serif"
def _si(slug):
    p = SI + "/" + slug + ".svg"
    return re.search(r' d="([^"]+)"', open(p).read()).group(1) if os.path.exists(p) else None


ICONS = {}
A = OUT + "/assets"
os.makedirs(A, exist_ok=True)


def w(name, text):
    open(f"{A}/{name}", "w").write(text)


def sparkle(cx, cy, r, color, dur=6):
    p = f"M0,{-r} Q0,0 {r},0 Q0,0 0,{r} Q0,0 {-r},0 Q0,0 0,{-r}Z"
    return (f'<g transform="translate({cx} {cy})"><path d="{p}" fill="{color}">'
            f'<animateTransform attributeName="transform" type="rotate" values="0;90;0" dur="{dur}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.5;1;0.5" dur="{dur/2}s" repeatCount="indefinite"/></path></g>')


rnd = random.Random(21)


def twinkles(n, W, H):
    return "".join(
        f'<circle cx="{rnd.randint(6, W-6)}" cy="{rnd.randint(4, H-4)}" r="{rnd.choice([.7, 1, 1.3])}" fill="{STAR}">'
        f'<animate attributeName="opacity" values="0.1;0.9;0.1" dur="{2+rnd.random()*3:.1f}s" begin="{rnd.random()*3:.1f}s" repeatCount="indefinite"/></circle>'
        for _ in range(n))


# ---------------------------------------------------------------- section headings
def heading(fname, label, idx):
    tw = len(label) * 28
    x0 = 62
    lx = x0 + tw + 18
    w(fname, f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="64" viewBox="0 0 900 64" role="img" aria-label="{escape(label.title())}">
<style>{ORB7}{SPM}</style>
<defs><linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="0.55" stop-color="{LAV}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="l" gradientUnits="userSpaceOnUse" x1="{lx}" y1="0" x2="{max(lx+60, 700)}" y2="0"><stop offset="0" stop-color="{VIOLET}"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></linearGradient></defs>
{sparkle(30, 32, 14, GOLD)}{sparkle(46, 18, 5, CYAN, 4)}
<text x="{x0}" y="43" style="{ORBF};font-weight:700;font-size:26px;letter-spacing:4px" fill="url(#t)" opacity="0">{escape(label)}
<animate attributeName="opacity" values="0;1" dur="0.9s" fill="freeze"/></text>
<line x1="{lx}" y1="32" x2="{lx}" y2="32" stroke="url(#l)" stroke-width="2" stroke-linecap="round">
<animate attributeName="x2" values="{lx};{max(lx+60, 700)}" dur="1.4s" begin="0.4s" fill="freeze"/></line>
<circle r="3" fill="{CYAN}" cy="32" cx="{lx}" opacity="0"><animate attributeName="cx" values="{lx};{max(lx+60, 700)}" dur="3s" begin="1.8s" repeatCount="indefinite"/>
<animate attributeName="opacity" values="0;1;0" dur="3s" begin="1.8s" repeatCount="indefinite"/></circle>
<text x="870" y="38" text-anchor="end" style="{SPMF};font-size:12px" fill="{LAV}" fill-opacity="0.7">// {idx:02d}</text>
</svg>
''')


heading("h-about.svg", "ABOUT ME", 1)
heading("h-skills.svg", "SKILLS", 2)
heading("h-stack.svg", "TECH STACK", 3)
heading("h-telemetry.svg", "GITHUB TELEMETRY", 4)
heading("h-leetcode.svg", "LEETCODE MISSION LOG", 5)


# ---------------------------------------------------------------- buttons
def button(fname, text, color, chevron=False):
    n = len(text)
    wd = int(n * 12.4 + (86 if chevron else 76))
    tx = (wd + (14 if chevron else 18)) / 2
    chev = (f'<path d="M22,13 L32,20 L22,27 Z" fill="{color}"><animateTransform attributeName="transform" type="translate" values="0 0;3 0;0 0" dur="1.6s" repeatCount="indefinite"/></path>'
            if chevron else sparkle(24, 20, 7, color, 5))
    w(fname, f'''<svg xmlns="http://www.w3.org/2000/svg" width="{wd}" height="40" viewBox="0 0 {wd} 40" role="img" aria-label="{escape(text.title())}">
<style>{ORB5}</style>
<defs><linearGradient id="b" x1="0" x2="1"><stop offset="0" stop-color="{color}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<radialGradient id="f" cx="0.5" cy="0" r="1"><stop offset="0" stop-color="#2a1d6b"/><stop offset="1" stop-color="{INDIGO}"/></radialGradient></defs>
<rect x="1.5" y="1.5" width="{wd-3}" height="37" rx="18.5" fill="url(#f)" stroke="url(#b)" stroke-width="1.5">
<animate attributeName="stroke-opacity" values="0.55;1;0.55" dur="3.2s" repeatCount="indefinite"/></rect>
{chev}
<text x="{tx}" y="25" text-anchor="middle" style="{ORBF};font-weight:500;font-size:12px;letter-spacing:1.5px" fill="{STAR}">{escape(text)}</text>
</svg>
''')


button("btn-about.svg", "ABOUT", CYAN)
button("btn-skills.svg", "SKILLS", LAV)
button("btn-stack.svg", "TECH STACK", PINK)
button("btn-telemetry.svg", "TELEMETRY", GOLD)
button("btn-leetcode.svg", "LEETCODE", CYAN)
button("btn-visitors.svg", "WARP TO MY REPOS", GOLD, chevron=True)


# ---------------------------------------------------------------- icon helpers
FALLBACK = {"CSS3": "CSS", "PowerShell": ">_", "JavaFX": "FX", "Azure": "Az", "LinkedIn": "in"}
SLUG = {"C": "c", "C++": "cplusplus", "Haskell": "haskell", "HTML5": "html5", "Java": "openjdk", "JavaScript": "javascript",
        "Python": "python", "R": "r", "Rust": "rust", "TypeScript": "typescript", "Angular": "angular", "Bootstrap": "bootstrap",
        "Django": "django", "JWT": "jsonwebtokens", "NodeJS": "nodedotjs", "Nodemon": "nodemon", "React Query": "reactquery",
        "React": "react", "Web3.js": "web3dotjs", "Render": "render", "Vercel": "vercel", "Firebase": "firebase",
        "Cloudflare": "cloudflare", "Google Cloud": "googlecloud", "MongoDB": "mongodb", "MySQL": "mysql", "Redis": "redis",
        "SQLite": "sqlite", "Anaconda": "anaconda", "Apache Airflow": "apacheairflow", "Notion": "notion", "Arduino": "arduino",
        "Raspberry Pi": "raspberrypi", "Steam": "steam", "Epic Games": "epicgames", "PlayStation Network": "playstation",
        "Discord": "discord", "Facebook": "facebook", "Instagram": "instagram", "Pinterest": "pinterest", "email": "gmail"}


def icon(name, x, y, size, color):
    """Return svg markup of a 24-unit icon scaled to size at (x,y)."""
    sc = size / 24
    if name in SLUG:
        if SLUG[name] not in ICONS:
            ICONS[SLUG[name]] = _si(SLUG[name])
    if name in SLUG and ICONS[SLUG[name]]:
        return f'<g transform="translate({x} {y}) scale({sc})"><path d="{ICONS[SLUG[name]]}" fill="{color}"/></g>'
    if name == "Power Bi":
        return (f'<g transform="translate({x} {y}) scale({sc})" fill="{color}"><rect x="3" y="12" width="5" height="9" rx="1"/>'
                f'<rect x="10" y="7" width="5" height="14" rx="1"/><rect x="17" y="2" width="5" height="19" rx="1"/></g>')
    mark = FALLBACK.get(name, name[:1])
    fs = size * (0.5 if len(mark) > 1 else 0.7)
    return (f'<g><rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{size*0.25}" fill="none" stroke="{color}" stroke-width="1.4"/>'
            f'<text x="{x+size/2}" y="{y+size/2+fs*0.36}" text-anchor="middle" style="{ORBF};font-weight:700;font-size:{fs:.1f}px" fill="{color}">{escape(mark)}</text></g>')


# ---------------------------------------------------------------- social orbs
social_links = [
    ("Discord", "https://discord.gg/prettylilmonkey"),
    ("Instagram", "https://instagram.com/kau_yukai._"),
    ("LinkedIn", "https://linkedin.com/in/kaushik-arunachalam"),
    ("email", "mailto:kaushikarunachalam@gmail.com"),
]
orbs = []
for i, (nm, url) in enumerate(social_links):
    col = ACC[i % 4]
    key = "email" if nm.lower() == "email" else nm
    label = "EMAIL" if nm.lower() == "email" else nm.upper()
    fn = f"orb-{nm.lower()}.svg"
    w(fn, f'''<svg xmlns="http://www.w3.org/2000/svg" width="84" height="104" viewBox="0 0 84 104" role="img" aria-label="{escape(nm)}">
<style>{ORB5}</style>
<defs><radialGradient id="o" cx="0.35" cy="0.3" r="0.9"><stop offset="0" stop-color="#3a2a8f"/><stop offset="1" stop-color="{VOID}"/></radialGradient></defs>
<g transform="translate(42 42)">
<circle r="36" fill="none" stroke="{col}" stroke-opacity="0.35" stroke-dasharray="3 6"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14s" repeatCount="indefinite"/></circle>
<circle r="29" fill="url(#o)" stroke="{col}" stroke-width="1.6"><animate attributeName="stroke-opacity" values="0.6;1;0.6" dur="3s" repeatCount="indefinite"/></circle>
<circle r="3" cx="36" cy="0" fill="{col}"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite"/></circle>
</g>
{icon(key, 28, 28, 28, col)}
<text x="42" y="98" text-anchor="middle" style="{ORBF};font-weight:500;font-size:9px;letter-spacing:1.5px" fill="{STAR}">{escape(label)}</text>
</svg>
''')
    orbs.append((nm, url, fn))

# ---------------------------------------------------------------- tech chips
groups = {
    "LANGUAGES": ["C", "C++", "Haskell", "HTML5", "Java", "JavaScript", "Python", "R", "CSS3", "Rust", "TypeScript", "PowerShell"],
    "FRAMEWORKS & LIBRARIES": ["Angular", "Bootstrap", "Django", "JWT", "JavaFX", "NodeJS", "Nodemon", "React Query", "React", "Web3.js"],
    "CLOUD & DEPLOYMENT": ["Render", "Vercel", "Firebase", "Azure", "Cloudflare", "Google Cloud"],
    "DATABASES": ["MongoDB", "MySQL", "Redis", "SQLite"],
    "DATA & TOOLS": ["Anaconda", "Apache Airflow", "Power Bi", "Notion"],
    "HARDWARE": ["Arduino", "Raspberry Pi"],
    "GAMING": ["Steam", "Epic Games", "PlayStation Network"],
}
assert sum(len(v) for v in groups.values()) == 41
DISPLAY = {"Power Bi": "Power BI"}
group_files = []
for gi, (gname, items) in enumerate(groups.items()):
    x, y, row, parts = 30, 52, 0, []
    for ci, nm in enumerate(items):
        label = DISPLAY.get(nm, nm)
        cw = int(40 + len(label) * 6.9 + 10)
        if x + cw > 870:
            x, y = 30, y + 46
        col = ACC[(ci + gi) % 4]
        dur, off = 3 + (ci % 4) * 0.7, (ci * 0.37) % 3
        parts.append(f'''<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="{dur:.1f}s" begin="{off:.1f}s" repeatCount="indefinite"/>
<rect x="{x}" y="{y}" width="{cw}" height="34" rx="17" fill="{INDIGO}" fill-opacity="0.85" stroke="{col}" stroke-opacity="0.6"/>
{icon(nm, x+13, y+8, 18, col)}
<text x="{x+38}" y="{y+22}" style="{SPMF};font-size:12px" fill="{STAR}">{escape(label)}</text></g>''')
        x += cw + 12
    H = y + 34 + 14
    fn = f"stack-{gi+1}.svg"
    w(fn, f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{H}" viewBox="0 0 900 {H}" role="img" aria-label="{escape(gname.title())}: {escape(', '.join(DISPLAY.get(i, i) for i in items))}">
<style>{ORB7}{SPM}</style>
<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="30" y1="0" x2="870" y2="0"><stop offset="0" stop-color="{VIOLET}"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></linearGradient></defs>
{twinkles(14, 900, H)}
{sparkle(38, 22, 7, GOLD, 5)}
<text x="56" y="28" style="{ORBF};font-weight:700;font-size:14px;letter-spacing:3px" fill="{CYAN}">{escape(gname)}</text>
<line x1="30" y1="40" x2="870" y2="40" stroke="url(#g)" stroke-width="1" stroke-opacity="0.6"/>
{''.join(parts)}
</svg>
''')
    group_files.append((gname, items, fn))

# ---------------------------------------------------------------- about card
lines = [("Hi, I’m M.A. Kaushik", True),
         ("B.Tech CSE | Amrita Vishwa Vidyapeetham (2024–2028)", False),
         ("Data Analytics & Machine Learning Enthusiast", False),
         ("Skills: Python | pandas | NumPy | Data Visualization | SQL", False),
         ("Focused on building projects that transform data into insights", False)]
rows = ""
for i, (t, big) in enumerate(lines):
    y = 66 + i * 44 if i else 66
    if i == 0:
        rows += (f'<text x="62" y="74" style="{ORBF};font-weight:700;font-size:22px;letter-spacing:1px" fill="url(#tt)" opacity="0">{escape(t)}'
                 f'<animate attributeName="opacity" values="0;1" dur="0.9s" begin="0.2s" fill="freeze"/></text>')
    else:
        yy = 74 + i * 42
        rows += (f'<g opacity="0">{sparkle(36, yy-5, 7, ACC[i % 4], 5)}'
                 f'<text x="62" y="{yy}" style="{SPMF};font-size:16px" fill="{STAR}">{escape(t)}</text>'
                 f'<animate attributeName="opacity" values="0;1" dur="0.8s" begin="{0.5 + i*0.45:.2f}s" fill="freeze"/></g>')
w("about.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="270" viewBox="0 0 900 270" role="img" aria-label="{escape(' / '.join(l for l, _ in lines))}">
<style>{ORB7}{SPM}</style>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{VOID}"/><stop offset="0.6" stop-color="{INDIGO}"/><stop offset="1" stop-color="#0a2447"/></linearGradient>
<linearGradient id="tt" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<radialGradient id="n"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0.35"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
<radialGradient id="pl" cx="0.35" cy="0.3" r="0.9"><stop offset="0" stop-color="#bff6ff"/><stop offset="0.5" stop-color="{VIOLET}"/><stop offset="1" stop-color="#1b0f55"/></radialGradient>
<clipPath id="r"><rect width="900" height="270" rx="18"/></clipPath></defs>
<g clip-path="url(#r)"><rect width="900" height="270" fill="url(#bg)"/>
<ellipse cx="760" cy="60" rx="240" ry="120" fill="url(#n)"/>
{twinkles(40, 900, 270)}
<rect x="1" y="1" width="898" height="268" rx="17" fill="none" stroke="{VIOLET}" stroke-opacity="0.5"/>
<g transform="translate(790 135)"><animateTransform attributeName="transform" type="translate" values="790 135;790 124;790 135" dur="6s" repeatCount="indefinite"/>
<circle r="46" fill="url(#pl)"/>
<ellipse rx="86" ry="20" fill="none" stroke="{CYAN}" stroke-opacity="0.6" stroke-width="2.5" transform="rotate(20)"/>
<circle r="6" fill="#fff"><animateMotion dur="7s" repeatCount="indefinite" path="M-80,-26 A86,30 0 1 1 80,26 A86,30 0 1 1 -80,-26"/></circle></g>
{rows}</g></svg>
''')

print("extra built", len(os.listdir(A)), "assets")
