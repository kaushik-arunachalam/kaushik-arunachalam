import os, re, base64, random
ROOT = os.getcwd()
OUT = ROOT + "/dist"
FD = ROOT + "/node_modules/@fontsource"
os.makedirs(OUT + "/assets", exist_ok=True)
os.makedirs(ROOT + "/work", exist_ok=True)

# cosmos palette
VOID, DEEP, INDIGO = "#05061a", "#0d0b2e", "#1a1145"
VIOLET, LAV, CYAN, PINK, GOLD, STAR = "#8c7cff", "#c4b5ff", "#5ce1e6", "#ff7ac6", "#ffd479", "#e8e8ff"


def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode()


def face(name, file, weight):
    return (f"@font-face{{font-family:'{name}';font-weight:{weight};"
            f"src:url(data:font/woff2;base64,{b64(file)}) format('woff2');}}")


ORB7 = face("Unbounded", f"{FD}/unbounded/files/unbounded-latin-700-normal.woff2", 700)
ORB5 = face("Unbounded", f"{FD}/unbounded/files/unbounded-latin-500-normal.woff2", 500)
SPM = face("Space Grotesk", f"{FD}/space-grotesk/files/space-grotesk-latin-400-normal.woff2", 400)
ORBF = "font-family:'Unbounded','Segoe UI',sans-serif"
SPMF = "font-family:'Space Grotesk','Segoe UI',sans-serif"

random.seed(11)


def stars(n, w, h, ymax=None, color=STAR):
    out = ""
    for _ in range(n):
        x, y = random.randint(6, w - 6), random.randint(4, ymax or h - 4)
        r = random.choice([0.7, 1, 1, 1.4, 1.8])
        d = random.random() * 4
        dur = 2 + random.random() * 3
        out += (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}">'
                f'<animate attributeName="opacity" values="0.15;1;0.15" dur="{dur:.1f}s" begin="{d:.1f}s" repeatCount="indefinite"/></circle>')
    return out


# ------------------------------------------------------------ header
W, H = 900, 270
shoot = ""
for i, (sx, sy, d) in enumerate([(120, 20, 0), (560, 10, 3.2), (300, 40, 6.1)]):
    shoot += f'''<g opacity="0"><line x1="0" y1="0" x2="-70" y2="-24" stroke="url(#tail)" stroke-width="2" stroke-linecap="round"/><circle r="2.2" fill="#fff"/>
<animateTransform attributeName="transform" type="translate" values="{sx+180},{sy};{sx-120},{sy+190}" dur="1.6s" begin="{d}s;{d+9}s" fill="freeze"/>
<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.7;1" dur="1.6s" begin="{d}s;{d+9}s"/></g>'''

header = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="M.A. Kaushik - B.Tech CSE, Data Analytics and Machine Learning Enthusiast, cosmos themed banner">
<style>{ORB7}{SPM}</style>
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{VOID}"/><stop offset="0.55" stop-color="{INDIGO}"/><stop offset="1" stop-color="#0a2447"/></linearGradient>
<radialGradient id="neb1" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{PINK}" stop-opacity="0.35"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>
<radialGradient id="neb2" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0.45"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
<radialGradient id="neb3" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{CYAN}" stop-opacity="0.28"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
<radialGradient id="planet" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#ffe1a8"/><stop offset="0.45" stop-color="{PINK}"/><stop offset="1" stop-color="#3b1060"/></radialGradient>
<radialGradient id="moon" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#8d94c9"/></radialGradient>
<linearGradient id="title" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}"/><stop offset="0.5" stop-color="{LAV}"/><stop offset="1" stop-color="{PINK}"/>
<animate attributeName="x1" values="0;1;0" dur="9s" repeatCount="indefinite"/><animate attributeName="x2" values="1;2;1" dur="9s" repeatCount="indefinite"/></linearGradient>
<linearGradient id="tail" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>
<clipPath id="round"><rect width="{W}" height="{H}" rx="18"/></clipPath>
<clipPath id="back"><rect x="0" y="0" width="{W}" height="{H}"/></clipPath>
</defs>
<g clip-path="url(#round)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<ellipse cx="170" cy="70" rx="260" ry="120" fill="url(#neb2)"><animate attributeName="rx" values="260;300;260" dur="14s" repeatCount="indefinite"/></ellipse>
<ellipse cx="520" cy="230" rx="300" ry="110" fill="url(#neb1)"><animate attributeName="cy" values="230;215;230" dur="12s" repeatCount="indefinite"/></ellipse>
<ellipse cx="760" cy="60" rx="220" ry="100" fill="url(#neb3)"><animate attributeName="rx" values="220;250;220" dur="16s" repeatCount="indefinite"/></ellipse>
{stars(70, W, H)}
{shoot}
<!-- planet with ring -->
<g transform="translate(730 135)">
<animateTransform attributeName="transform" type="translate" values="730 135;730 124;730 135" dur="7s" repeatCount="indefinite"/>
<ellipse cx="0" cy="0" rx="120" ry="26" fill="none" stroke="{GOLD}" stroke-opacity="0.35" stroke-width="3" transform="rotate(-18)"/>
<circle r="52" fill="url(#planet)"/>
<path d="M-52,6 Q0,26 52,6" fill="none" stroke="#fff" stroke-opacity="0.12" stroke-width="3"/>
<path d="M-48,-18 Q0,-4 48,-18" fill="none" stroke="#fff" stroke-opacity="0.1" stroke-width="2"/>
<path d="M-120,0 A120,26 0 0 0 120,0" fill="none" stroke="{GOLD}" stroke-opacity="0.85" stroke-width="3" transform="rotate(-18)"/>
<circle r="7" fill="url(#moon)"><animateMotion dur="9s" repeatCount="indefinite" path="M-96,-6 A100,34 0 1 1 96,6 A100,34 0 1 1 -96,-6"/></circle>
</g>
<text x="50" y="118" style="{ORBF};font-weight:700;font-size:40px;letter-spacing:2px" fill="url(#title)" opacity="0">M.A. KAUSHIK
<animate attributeName="opacity" values="0;1" dur="1.4s" fill="freeze"/><animate attributeName="y" values="140;118" dur="1.4s" fill="freeze"/></text>
<text x="52" y="160" style="{SPMF};font-size:17px" fill="{STAR}" opacity="0">B.Tech CSE  //  Data Analytics &amp; ML Enthusiast
<animate attributeName="opacity" values="0;1" dur="1.2s" begin="0.8s" fill="freeze"/></text>
<text x="52" y="188" style="{SPMF};font-size:13px" fill="{CYAN}" opacity="0">Amrita Vishwa Vidyapeetham  |  2024 - 2028
<animate attributeName="opacity" values="0;1" dur="1.2s" begin="1.4s" fill="freeze"/></text>
<line x1="52" y1="208" x2="52" y2="208" stroke="{PINK}" stroke-width="2" stroke-linecap="round">
<animate attributeName="x2" values="52;330" dur="1.6s" begin="1.8s" fill="freeze"/></line>
</g>
</svg>
'''
open(OUT + "/assets/header.svg", "w").write(header)

# ------------------------------------------------------------ typing
lines = ["Data Analytics & Machine Learning Enthusiast", "Python | pandas | NumPy | SQL",
         "B.Tech CSE | Amrita Vishwa Vidyapeetham",
         "Building projects that turn data into insights"]
CW, FS, T = 12.4, 22, 20
items = ""
for i, s in enumerate(lines):
    w = len(s) * CW
    x0 = 450 - w / 2
    a = i * 0.25
    kt = [0, a, a + 0.10, a + 0.22, a + 0.2201, 1]
    kt = [min(1.0, k) for k in kt]
    for j in range(1, len(kt)):
        kt[j] = max(kt[j], kt[j - 1])
    kts = ";".join(f"{k:.4f}" for k in kt)
    vw = ";".join(f"{v:.1f}" for v in [0, 0, w, w, 0, 0])
    vc = ";".join(f"{x0 + v:.1f}" for v in [0, 0, w, w, 0, 0])
    items += f'''<clipPath id="c{i}"><rect x="{x0:.1f}" y="0" width="0" height="50"><animate attributeName="width" values="{vw}" keyTimes="{kts}" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>
<text x="{x0:.1f}" y="33" textLength="{w:.1f}" lengthAdjust="spacing" style="{SPMF};font-size:{FS}px" fill="url(#tg)" clip-path="url(#c{i})">{s.replace("&","&amp;")}</text>
<rect x="{x0:.1f}" y="12" width="3" height="26" fill="{PINK}" opacity="0"><animate attributeName="x" values="{vc}" keyTimes="{kts}" dur="{T}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{kts}" dur="{T}s" repeatCount="indefinite"/></rect>
'''
typing = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="50" viewBox="0 0 900 50" role="img" aria-label="{' / '.join(l.replace('&','&amp;') for l in lines)}">
<style>{SPM}</style>
<defs><linearGradient id="tg" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{LAV}"/></linearGradient></defs>
{items}</svg>
'''
open(OUT + "/assets/typing.svg", "w").write(typing)

# ------------------------------------------------------------ divider (orbit line)
div = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="40" viewBox="0 0 900 40" role="img" aria-label="divider">
<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="900" y2="0"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/><stop offset="0.5" stop-color="{LAV}"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#fff"/><stop offset="0.4" stop-color="{CYAN}"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient></defs>
<line x1="0" y1="20" x2="900" y2="20" stroke="url(#g)" stroke-width="1.5"/>
<ellipse cx="450" cy="20" rx="260" ry="9" fill="none" stroke="{VIOLET}" stroke-opacity="0.45" stroke-dasharray="3 7"><animate attributeName="stroke-dashoffset" values="0;-40" dur="3s" repeatCount="indefinite"/></ellipse>
<circle cx="450" cy="20" r="6" fill="{GOLD}"><animate attributeName="r" values="5;7;5" dur="3s" repeatCount="indefinite"/></circle>
<circle r="9" fill="url(#glow)"><animateMotion dur="7s" repeatCount="indefinite" path="M190,20 A260,9 0 1 1 710,20 A260,9 0 1 1 190,20"/></circle>
{stars(26, 900, 40)}
</svg>
'''
open(OUT + "/assets/divider.svg", "w").write(div)

# ------------------------------------------------------------ skills marquee
skills = ["Python", "pandas", "NumPy", "Data Visualization", "SQL", "Power BI",
          "R", "C", "C++", "Java", "JavaScript", "Anaconda"]
x, pills = 0, ""
cols = [CYAN, LAV, PINK, GOLD]
for i, s in enumerate(skills):
    w = len(s) * 11 + 40
    c = cols[i % 4]
    pills += (f'<rect x="{x}" y="10" width="{w}" height="38" rx="19" fill="{INDIGO}" fill-opacity="0.85" stroke="{c}" stroke-opacity="0.8"/>'
              f'<circle cx="{x+16}" cy="29" r="3" fill="{c}"/>'
              f'<text x="{x + w/2 + 6}" y="34" text-anchor="middle" style="{ORBF};font-weight:500;font-size:13px" fill="{STAR}">{s}</text>')
    x += w + 14
total = x
marquee = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="58" viewBox="0 0 900 58" role="img" aria-label="Skills: {', '.join(skills)}">
<style>{ORB5}</style>
<defs><linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.08" stop-color="#fff"/><stop offset="0.92" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect width="900" height="58" fill="url(#fade)"/></mask></defs>
<g mask="url(#m)"><g>
<animateTransform attributeName="transform" type="translate" from="0 0" to="-{total} 0" dur="{len(skills)*3}s" repeatCount="indefinite"/>
<g>{pills}</g><g transform="translate({total} 0)">{pills}</g><g transform="translate({total*2} 0)">{pills}</g>
</g></g></svg>
'''
open(OUT + "/assets/skills.svg", "w").write(marquee)

# ------------------------------------------------------------ footer banner
foot = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="160" viewBox="0 0 900 160" role="img" aria-label="End of transmission - signal strong, data cleaner. over and out.">
<style>{ORB7}{SPM}</style>
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{VOID}"/><stop offset="1" stop-color="#2a1260"/></linearGradient>
<linearGradient id="hz" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="0.5" stop-color="{LAV}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<radialGradient id="planet" cx="0.5" cy="0" r="1"><stop offset="0" stop-color="#3b1a80"/><stop offset="1" stop-color="{VOID}"/></radialGradient>
<clipPath id="r"><rect width="900" height="160" rx="18"/></clipPath></defs>
<g clip-path="url(#r)"><rect width="900" height="160" fill="url(#sky)"/>
{stars(50, 900, 160, 110)}
<ellipse cx="450" cy="215" rx="620" ry="110" fill="url(#planet)"/>
<ellipse cx="450" cy="215" rx="620" ry="110" fill="none" stroke="url(#hz)" stroke-width="3"><animate attributeName="stroke-opacity" values="0.5;1;0.5" dur="4s" repeatCount="indefinite"/></ellipse>
<text x="450" y="70" text-anchor="middle" style="{ORBF};font-weight:700;font-size:22px;letter-spacing:4px" fill="{STAR}">END OF TRANSMISSION
<animate attributeName="opacity" values="0.7;1;0.7" dur="5s" repeatCount="indefinite"/></text>
<text x="450" y="98" text-anchor="middle" style="{SPMF};font-size:14px" fill="{CYAN}">signal strong, data cleaner. over and out.</text>
<g><circle r="3" fill="{GOLD}"><animateMotion dur="9s" repeatCount="indefinite" path="M-20,130 Q450,20 920,130"/></circle></g>
</g></svg>
'''
open(OUT + "/assets/footer.svg", "w").write(foot)

open(ROOT + "/work/fonts.css", "w").write(ORB7 + ORB5 + SPM)
print("base built")
