"""Generate animated SVG assets for the GitHub profile README.

Usage: python gen_svgs.py <output_dir>
All animation is pure CSS inside the SVG, so it plays inside GitHub's <img> sandbox.
"""
import random
import sys
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
random.seed(142)

FONT = "'Courier New', 'Liberation Mono', monospace"  # 0.6em advance width
GREEN = "#00ff9c"
BG = "#05070a"


def cw(size):  # monospace char width
    return size * 0.6


# ───────────────────────────── HERO ─────────────────────────────
def hero():
    W, H = 1200, 320
    cols = []
    chars = "01ABCDEF<>/{}$#%&*=+;:"
    for i in range(0, W, 18):
        n = random.randint(12, 22)
        dur = random.uniform(4, 11)
        delay = -random.uniform(0, dur)
        op = random.uniform(0.12, 0.45)
        tsp = []
        for j in range(n):
            c = escape(random.choice(chars))
            fill = "#d6ffe9" if j == n - 1 else GREEN
            tsp.append(f'<tspan x="{i}" dy="18" fill="{fill}">{c}</tspan>')
        cols.append(
            f'<text class="rain" style="animation-duration:{dur:.2f}s;animation-delay:{delay:.2f}s;opacity:{op:.2f}" '
            f'font-size="15">{"".join(tsp)}</text>'
        )

    name = "ASHUTOSH JENA"
    nsize = 78
    sub = "> Penetration Tester // Vulnerability Researcher // 5x CVE"
    ssize = 20
    sub_w = len(sub) * cw(ssize)
    sub_x = (W - sub_w) / 2
    n_sub = len(sub)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <style>
    text {{ font-family: {FONT}; }}
    .rain {{ animation: fall linear infinite; }}
    @keyframes fall {{ from {{ transform: translateY(-420px); }} to {{ transform: translateY({H + 40}px); }} }}

    .name {{ font-size: {nsize}px; font-weight: 700; letter-spacing: 6px; }}
    .main {{ fill: {GREEN}; filter: url(#glow); animation: flicker 6s infinite; }}
    .g1 {{ fill: #ff004c; opacity: .8; animation: glitch1 3.2s infinite steps(1); }}
    .g2 {{ fill: #00e5ff; opacity: .8; animation: glitch2 3.2s infinite steps(1); }}
    @keyframes glitch1 {{
      0%,100% {{ transform: translate(0,0); clip-path: inset(0 0 100% 0); }}
      8%  {{ transform: translate(-6px,2px); clip-path: inset(10% 0 55% 0); }}
      10% {{ transform: translate(5px,-2px); clip-path: inset(60% 0 10% 0); }}
      12% {{ transform: translate(0,0); clip-path: inset(0 0 100% 0); }}
      55% {{ transform: translate(-4px,0); clip-path: inset(35% 0 40% 0); }}
      57% {{ transform: translate(0,0); clip-path: inset(0 0 100% 0); }}
    }}
    @keyframes glitch2 {{
      0%,100% {{ transform: translate(0,0); clip-path: inset(0 0 100% 0); }}
      9%  {{ transform: translate(6px,-1px); clip-path: inset(50% 0 20% 0); }}
      11% {{ transform: translate(-5px,2px); clip-path: inset(5% 0 70% 0); }}
      13% {{ transform: translate(0,0); clip-path: inset(0 0 100% 0); }}
      56% {{ transform: translate(4px,0); clip-path: inset(20% 0 55% 0); }}
      58% {{ transform: translate(0,0); clip-path: inset(0 0 100% 0); }}
    }}
    @keyframes flicker {{
      0%,19%,21%,62%,64%,100% {{ opacity: 1; }}
      20%,63% {{ opacity: .35; }}
    }}

    .sub {{ font-size: {ssize}px; fill: #b8ffe0; clip-path: inset(0 100% 0 0);
            animation: type 9s infinite; }}
    @keyframes type {{
      0%,8%   {{ clip-path: inset(0 100% 0 0); animation-timing-function: steps({n_sub}, end); }}
      45%     {{ clip-path: inset(0 0 0 0); }}
      88%     {{ clip-path: inset(0 0 0 0); animation-timing-function: steps({n_sub}, end); }}
      100%    {{ clip-path: inset(0 100% 0 0); }}
    }}
    .cursor {{ fill: {GREEN}; animation: cur 9s infinite, blink .8s infinite steps(1); }}
    @keyframes cur {{
      0%,8%   {{ transform: translateX(0); animation-timing-function: steps({n_sub}, end); }}
      45%     {{ transform: translateX({sub_w:.1f}px); }}
      88%     {{ transform: translateX({sub_w:.1f}px); animation-timing-function: steps({n_sub}, end); }}
      100%    {{ transform: translateX(0); }}
    }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}

    .scan {{ fill: {GREEN}; opacity: .07; animation: scan 4s linear infinite; }}
    @keyframes scan {{ from {{ transform: translateY(-40px); }} to {{ transform: translateY({H}px); }} }}

    .hud {{ font-size: 13px; fill: {GREEN}; opacity: .75; letter-spacing: 2px; }}
    .dot {{ fill: #ff3b3b; animation: pulse 1.2s infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes pulse {{ 0%,100% {{ opacity: 1; transform: scale(1); }} 50% {{ opacity: .3; transform: scale(.6); }} }}
    .bar {{ fill: {GREEN}; animation: lvl 2.4s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: left; }}
    @keyframes lvl {{ from {{ transform: scaleX(.55); }} to {{ transform: scaleX(1); }} }}
    .frame {{ fill: none; stroke: {GREEN}; stroke-width: 2; stroke-dasharray: 40 12; animation: dash 6s linear infinite; opacity: .5; }}
    @keyframes dash {{ to {{ stroke-dashoffset: -520; }} }}
  </style>
  <filter id="glow" x="-20%" y="-50%" width="140%" height="200%">
    <feGaussianBlur stdDeviation="4" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <radialGradient id="vig" cx="50%" cy="50%" r="70%">
    <stop offset="40%" stop-color="{BG}" stop-opacity=".35"/>
    <stop offset="100%" stop-color="{BG}" stop-opacity=".97"/>
  </radialGradient>
  <pattern id="crt" width="4" height="4" patternUnits="userSpaceOnUse">
    <rect width="4" height="1" fill="#000" opacity=".35"/>
  </pattern>
</defs>

<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>
<g>{"".join(cols)}</g>
<rect width="{W}" height="{H}" fill="url(#vig)"/>
<rect class="scan" x="0" y="0" width="{W}" height="40"/>
<rect width="{W}" height="{H}" fill="url(#crt)"/>
<rect class="frame" x="8" y="8" width="{W-16}" height="{H-16}" rx="10"/>

<text class="hud" x="34" y="44">[ SYS://MAVERICK-VF142 ]</text>
<text class="hud" x="{W-34}" y="44" text-anchor="end">STATUS: HUNTING</text>
<circle class="dot" cx="{W-34-15*(cw(13)+2)-14}" cy="39" r="6"/>
<text class="hud" x="34" y="{H-32}">CVEs: 05 · VULNS: 12+ · WRITE-UPS: 20+</text>
<text class="hud" x="{W-34-200-12}" y="{H-32}" text-anchor="end">THREAT LVL</text>
<rect x="{W-34-200}" y="{H-45}" width="200" height="14" fill="none" stroke="{GREEN}" opacity=".5"/>
<rect class="bar" x="{W-34-198}" y="{H-43}" width="196" height="10"/>

<g text-anchor="middle">
  <text class="name g1" x="{W/2}" y="160">{name}</text>
  <text class="name g2" x="{W/2}" y="160">{name}</text>
  <text class="name main" x="{W/2}" y="160">{name}</text>
</g>
<text class="sub" x="{sub_x:.1f}" y="215">{escape(sub)}</text>
<rect class="cursor" x="{sub_x:.1f}" y="199" width="11" height="21"/>
</svg>'''


# ─────────────────────────── TERMINAL ───────────────────────────
def terminal():
    W = 900
    size = 15
    lh = 23
    top = 62
    left = 24
    prompt = "maverick@kali:~$ "
    script = [
        ("cmd", "whoami"),
        ("out", "maverick  // pentester · vuln researcher · 5x CVE", "#c9d1d9"),
        ("cmd", "nmap -sV -T4 target.lab"),
        ("out", "22/tcp   open  ssh     OpenSSH 9.6", "#8b949e"),
        ("out", "80/tcp   open  http    nginx 1.25", "#8b949e"),
        ("out", "443/tcp  open  https   nginx 1.25", "#8b949e"),
        ("cmd", "nuclei -u https://target.lab -s high,critical"),
        ("out", "[file-upload-rce] [critical] https://target.lab/api/upload", "#ff4d6d"),
        ("cmd", "python3 exploit.py --target target.lab --mode rce"),
        ("out", "[*] uploading payload ...", "#58a6ff"),
        ("out", "[+] payload accepted, triggering ...", "#58a6ff"),
        ("out", "[+] shell popped -> uid=33(www-data)", GREEN),
        ("cmd", "./report --cvss 4.0 --poc --remediation"),
        ("out", "[✓] report.pdf generated · client accepted · 0 revisions", GREEN),
        ("cmd", "echo 'stay patched. i will find it.'"),
    ]
    TYPE_SPD = 0.045
    GAP = 0.35
    HOLD = 4.0
    t = 0.8
    events = []  # (kind, text, color, y, start, end)
    y = top
    for item in script:
        if item[0] == "cmd":
            text = item[1]
            start = t
            end = t + len(text) * TYPE_SPD
            events.append(("cmd", text, None, y, start, end))
            t = end + GAP
        else:
            events.append(("out", item[1], item[2], y, t, t))
            t += 0.12
        y += lh
    final_y = y
    total = t + HOLD
    H = final_y + 30

    def pct(x):
        return f"{x / total * 100:.3f}%"

    css = []
    body = []
    for i, (kind, text, color, yy, s, e) in enumerate(events):
        k = f"k{i}"
        if kind == "cmd":
            n = len(text)
            css.append(
                f"@keyframes {k}p {{ 0%,{pct(max(s-0.25,0))} {{ opacity:0; }} {pct(s-0.24)},96% {{ opacity:1; }} 100% {{ opacity:0; }} }}"
            )
            css.append(
                f"@keyframes {k} {{ 0%,{pct(s)} {{ clip-path: inset(0 100% 0 0); animation-timing-function: steps({n}, end); }} "
                f"{pct(e)},96% {{ clip-path: inset(0 0 0 0); opacity:1; }} 100% {{ clip-path: inset(0 0 0 0); opacity:0; }} }}"
            )
            body.append(
                f'<text x="{left}" y="{yy}" style="animation:{k}p {total:.2f}s infinite;opacity:0">'
                f'<tspan fill="{GREEN}" font-weight="700">maverick@kali</tspan><tspan fill="#c9d1d9">:</tspan>'
                f'<tspan fill="#58a6ff" font-weight="700">~</tspan><tspan fill="#c9d1d9">$ </tspan></text>'
            )
            body.append(
                f'<text x="{left + len(prompt) * cw(size):.1f}" y="{yy}" fill="#f0f6fc" '
                f'style="animation:{k} {total:.2f}s infinite;clip-path:inset(0 100% 0 0)">{escape(text)}</text>'
            )
        else:
            css.append(
                f"@keyframes {k} {{ 0%,{pct(s)} {{ opacity:0; }} {pct(s+0.01)},96% {{ opacity:1; }} 100% {{ opacity:0; }} }}"
            )
            body.append(
                f'<text x="{left}" y="{yy}" fill="{color}" style="animation:{k} {total:.2f}s infinite;opacity:0">{escape(text)}</text>'
            )
    # final prompt + blinking cursor
    css.append(
        f"@keyframes kend {{ 0%,{pct(t - HOLD + 0.1)} {{ opacity:0; }} {pct(t - HOLD + 0.11)},96% {{ opacity:1; }} 100% {{ opacity:0; }} }}"
    )
    body.append(
        f'<g style="animation:kend {total:.2f}s infinite;opacity:0">'
        f'<text x="{left}" y="{final_y}"><tspan fill="{GREEN}" font-weight="700">maverick@kali</tspan>'
        f'<tspan fill="#c9d1d9">:</tspan><tspan fill="#58a6ff" font-weight="700">~</tspan><tspan fill="#c9d1d9">$ </tspan></text>'
        f'<rect class="blink" x="{left + len(prompt) * cw(size):.1f}" y="{final_y - 15}" width="9" height="18" fill="{GREEN}"/></g>'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><style>
  text {{ font-family: {FONT}; font-size: {size}px; white-space: pre; }}
  .blink {{ animation: blink 1s infinite steps(1); }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  .edge {{ fill: none; stroke: {GREEN}; stroke-width: 1.5; stroke-dasharray: 60 900; animation: run 5s linear infinite; }}
  @keyframes run {{ to {{ stroke-dashoffset: -{2 * (W + H)}; }} }}
  {chr(10).join(css)}
</style></defs>
<rect width="{W}" height="{H}" rx="12" fill="#0d1117" stroke="#30363d"/>
<rect class="edge" x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="12"/>
<rect width="{W}" height="36" rx="12" fill="#161b22"/>
<rect y="24" width="{W}" height="12" fill="#161b22"/>
<circle cx="22" cy="18" r="6" fill="#ff5f56"/><circle cx="42" cy="18" r="6" fill="#ffbd2e"/><circle cx="62" cy="18" r="6" fill="#27c93f"/>
<text x="{W/2}" y="23" text-anchor="middle" fill="#8b949e" style="font-size:13px">maverick@kali: ~/engagements — zsh</text>
{chr(10).join(body)}
</svg>'''


# ──────────────────────────── CVE BOARD ─────────────────────────
def cve_board():
    W = 900
    cves = [
        ("CVE-2026-82524", "File Upload → RCE", "CWE-434", "UnoPim < 2.1.5", 8.6, "FIXED"),
        ("CVE-2026-83744", "SSRF in PDF rendering", "CWE-918", "Invoice Ninja ≤ 5.13.26", None, "PUBLISHED"),
        ("CVE-2026-83743", "IDOR in vendor portal", "CWE-285", "Invoice Ninja ≤ 5.13.26", 5.3, "FIXED"),
        ("CVE-2026-86285", "Broken Access Control", "CWE-284", "BookStack 26.05.2", None, "PUBLISHED"),
        ("CVE-2026-113712", "Stored XSS", "CWE-79", "Cachet ≤ 2.4.1", 4.8, "PUBLISHED"),
    ]
    rh = 64
    top = 70
    H = top + rh * len(cves) + 24
    rows = []
    for i, (cid, vuln, cwe, prod, score, status) in enumerate(cves):
        y = top + i * rh
        d = 0.3 + i * 0.25
        if score is None:
            col, label = "#8b949e", "N/A"
        elif score >= 7:
            col, label = "#ff3b5c", "HIGH"
        elif score >= 4:
            col, label = "#ffb020", "MED"
        else:
            col, label = "#3fb950", "LOW"
        bar_w = 170
        fill_w = bar_w * (score / 10 if score else 1)
        bar_cls = "fillbar" if score else "fillbar stripes"
        bar_fill = col if score else "url(#stripe)"
        st_col = GREEN if status == "FIXED" else "#58a6ff"
        rows.append(f'''
<g class="row" style="animation-delay:{d:.2f}s">
  <rect x="16" y="{y}" width="{W-32}" height="{rh-10}" rx="8" fill="#0d1117" stroke="#21262d"/>
  <rect x="16" y="{y}" width="4" height="{rh-10}" rx="2" fill="{col}"/>
  <text x="36" y="{y+22}" class="id">{cid}</text>
  <text x="36" y="{y+42}" class="muted">{escape(cwe)}</text>
  <text x="230" y="{y+22}" class="vuln">{escape(vuln)}</text>
  <text x="230" y="{y+42}" class="muted">{escape(prod)}</text>
  <rect x="520" y="{y+16}" width="{bar_w}" height="10" rx="5" fill="#21262d"/>
  <rect class="{bar_cls}" style="animation-delay:{d+0.3:.2f}s" x="520" y="{y+16}" width="{fill_w:.1f}" height="10" rx="5" fill="{bar_fill}"/>
  <text x="520" y="{y+44}" class="muted">CVSS 4.0 <tspan fill="{col}" font-weight="700">{score if score else "—"} {label}</tspan></text>
  <rect x="{W-150}" y="{y+14}" width="114" height="26" rx="13" fill="none" stroke="{st_col}" opacity=".7"/>
  <circle class="dot" cx="{W-134}" cy="{y+27}" r="4" fill="{st_col}" style="animation-delay:{i*0.2:.1f}s"/>
  <text x="{W-122}" y="{y+32}" class="status" fill="{st_col}">{status}</text>
</g>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <pattern id="stripe" width="12" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <rect width="6" height="10" fill="#8b949e"/><rect x="6" width="6" height="10" fill="#30363d"/>
  </pattern>
  <linearGradient id="sweep" x1="0" x2="1">
    <stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset=".5" stop-color="{GREEN}" stop-opacity=".12"/>
    <stop offset="1" stop-color="{GREEN}" stop-opacity="0"/>
  </linearGradient>
  <style>
    text {{ font-family: {FONT}; }}
    .title {{ font-size: 20px; font-weight: 700; fill: {GREEN}; letter-spacing: 3px; }}
    .id {{ font-size: 16px; font-weight: 700; fill: #f0f6fc; }}
    .vuln {{ font-size: 15px; font-weight: 700; fill: #e6edf3; }}
    .muted {{ font-size: 12.5px; fill: #8b949e; }}
    .status {{ font-size: 12.5px; font-weight: 700; letter-spacing: 1px; }}
    .row {{ opacity: 0; animation: slide .7s cubic-bezier(.2,.8,.2,1) forwards; }}
    @keyframes slide {{ from {{ opacity: 0; transform: translateX(-40px); }} to {{ opacity: 1; transform: translateX(0); }} }}
    .fillbar {{ transform-box: fill-box; transform-origin: left; transform: scaleX(0); animation: grow 1.4s cubic-bezier(.2,.8,.2,1) forwards; }}
    @keyframes grow {{ to {{ transform: scaleX(1); }} }}
    .dot {{ animation: pulse 1.4s ease-in-out infinite; }}
    @keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .2; }} }}
    .sweep {{ animation: sweep 5s linear infinite; }}
    @keyframes sweep {{ from {{ transform: translateX(-300px); }} to {{ transform: translateX({W}px); }} }}
    .blink {{ animation: pulse 1s steps(1) infinite; }}
  </style>
</defs>
<rect width="{W}" height="{H}" rx="14" fill="#05070a" stroke="#30363d"/>
<text x="24" y="42" class="title">// HALL_OF_CVEs</text>
<text x="{W-24}" y="42" text-anchor="end" class="muted">5 disclosed · RCE · SSRF · IDOR · BAC · XSS <tspan class="blink" fill="{GREEN}">█</tspan></text>
{"".join(rows)}
<rect class="sweep" x="0" y="{top}" width="300" height="{H-top-20}" fill="url(#sweep)"/>
</svg>'''


# ──────────────────────────── DIVIDER ───────────────────────────
def divider():
    W, H = 1200, 24
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="g" x1="0" x2="1">
    <stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset=".5" stop-color="{GREEN}"/>
    <stop offset="1" stop-color="{GREEN}" stop-opacity="0"/>
  </linearGradient>
  <filter id="glow"><feGaussianBlur stdDeviation="3"/></filter>
  <style>
    .pulse {{ animation: move 3s linear infinite; }}
    @keyframes move {{ from {{ transform: translateX(-300px); }} to {{ transform: translateX({W}px); }} }}
  </style>
</defs>
<rect x="0" y="11" width="{W}" height="1.5" fill="#1f3b2d"/>
<g class="pulse">
  <rect x="0" y="9" width="300" height="6" fill="url(#g)" filter="url(#glow)"/>
  <rect x="0" y="11" width="300" height="2" fill="url(#g)"/>
</g>
</svg>'''


for fname, fn in [("hero.svg", hero), ("terminal.svg", terminal), ("cves.svg", cve_board), ("divider.svg", divider)]:
    (OUT / fname).write_text(fn(), encoding="utf-8")
    print("wrote", OUT / fname)
