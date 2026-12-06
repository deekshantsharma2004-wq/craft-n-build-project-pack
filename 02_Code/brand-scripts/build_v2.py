#!/usr/bin/env python3
"""Craft N Build — Logo Directions v2 (original marks, founder board style family)."""
import os, cairosvg

OUT = os.path.dirname(os.path.abspath(__file__))
BG = "#0B0B10"
VIOLET, PURPLE, LIME, WHITE = "#6C3AED", "#A855F7", "#B6FF00", "#F8FAFC"

DEFS = f"""
<defs>
  <linearGradient id="gMain" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{PURPLE}"/>
    <stop offset="100%" stop-color="{VIOLET}"/>
  </linearGradient>
  <linearGradient id="gLight" x1="0%" y1="0%" x2="0%" y2="100%">
    <stop offset="0%" stop-color="#C084FC"/>
    <stop offset="100%" stop-color="{VIOLET}"/>
  </linearGradient>
  <linearGradient id="gLime" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{LIME}"/>
    <stop offset="100%" stop-color="#7CFC00"/>
  </linearGradient>
</defs>"""

FONT = "Satoshi"

def wordmark(x, y, size, n_gradient=True, anchor="start", fill=WHITE):
    nfill = "url(#gMain)" if n_gradient else fill
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-weight="900" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}">Craft <tspan fill="{nfill}">N</tspan> Build</text>')

# ---------- Symbol paths (viewBox 0 0 200 200 each) ----------
def sym1():  # Gradient C+B Monogram: bold C arc + B overlapping right
    return f"""
    <text x="18" y="158" font-family="{FONT}" font-weight="900" font-size="170" fill="url(#gMain)">C</text>
    <text x="88" y="158" font-family="{FONT}" font-weight="900" font-size="170" fill="{WHITE}" opacity="0.92">B</text>
    <rect x="150" y="30" width="18" height="18" rx="4" fill="url(#gLime)"/>"""

def sym2():  # N ribbon/fold + spark
    return f"""
    <path d="M45 165 L45 45 L80 45 L120 120 L120 45 L155 45 L155 165 L120 165 L80 90 L80 165 Z" fill="url(#gMain)"/>
    <path d="M80 90 L120 165 L120 120 Z" fill="{VIOLET}" opacity="0.55"/>
    <path d="M168 28 L172 42 L186 46 L172 50 L168 64 L164 50 L150 46 L164 42 Z" fill="url(#gLime)"/>"""

def sym3():  # Isometric cube / build block
    return f"""
    <path d="M100 22 L168 60 L100 98 L32 60 Z" fill="url(#gLight)"/>
    <path d="M32 60 L100 98 L100 178 L32 140 Z" fill="{VIOLET}"/>
    <path d="M168 60 L100 98 L100 178 L168 140 Z" fill="{PURPLE}"/>
    <path d="M100 60 L134 79 L100 98 L66 79 Z" fill="{BG}" opacity="0.85"/>"""

def sym4():  # 4-point spark
    return f"""
    <path d="M100 12 L118 82 L188 100 L118 118 L100 188 L82 118 L12 100 L82 82 Z" fill="url(#gMain)"/>
    <circle cx="158" cy="42" r="10" fill="url(#gLime)"/>
    <path d="M160 120 L166 140 L186 146 L166 152 L160 172 L154 152 L134 146 L154 140 Z" fill="{WHITE}" opacity="0.85"/>"""

def sym5():  # Wordmark hero symbol: big N monogram letter
    return f"""
    <text x="100" y="160" font-family="{FONT}" font-weight="900" font-size="180" fill="url(#gMain)" text-anchor="middle">N</text>
    <rect x="30" y="168" width="140" height="10" rx="5" fill="url(#gLime)"/>"""

SYMBOLS = {1: sym1, 2: sym2, 3: sym3, 4: sym4, 5: sym5}
NAMES = {1: "Gradient C+B Monogram", 2: "N Ribbon Mark", 3: "Cube Build Mark",
         4: "Spark Mark", 5: "Wordmark Hero"}

def svg_wrap(w, h, body, bg=True):
    bgrect = f'<rect width="{w}" height="{h}" fill="{BG}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">{DEFS}{bgrect}{body}</svg>')

def save(name, svg, png_w=None):
    sp = os.path.join(OUT, name + ".svg")
    with open(sp, "w") as f: f.write(svg)
    pp = os.path.join(OUT, name + ".png")
    cairosvg.svg2png(bytestring=svg.encode(), write_to=pp, output_width=png_w)
    print("built", name)

for i in range(1, 6):
    sym = SYMBOLS[i]()
    # full lockup 1200x420: symbol left (scaled to 300), wordmark right
    lock = (f'<g transform="translate(60,60) scale(1.5)">{sym}</g>'
            + wordmark(400, 245, 96))
    save(f"direction-{i}", svg_wrap(1200, 420, lock), png_w=1200)
    # symbol only 600x600
    save(f"direction-{i}-symbol", svg_wrap(600, 600, f'<g transform="translate(100,100) scale(2)">{sym}</g>'), png_w=600)
    # app icon 512x512 rounded square
    icon = (f'<rect x="16" y="16" width="480" height="480" rx="110" fill="#14141C"/>'
            f'<g transform="translate(106,106) scale(1.5)">{sym}</g>')
    save(f"direction-{i}-appicon", svg_wrap(512, 512, icon, bg=False), png_w=512)

# ---------- Overview board 1600x1150 ----------
cells = ""
positions = [(60, 170), (850, 170), (60, 480), (850, 480), (455, 790)]
for idx, i in enumerate(range(1, 6)):
    x, y = positions[idx]
    cells += (f'<text x="{x}" y="{y-14}" font-family="{FONT}" font-weight="700" font-size="26" fill="{WHITE}">'
              f'{i:02d}. {NAMES[i]}</text>'
              f'<g transform="translate({x},{y}) scale(1.05)">{SYMBOLS[i]()}</g>'
              + wordmark(x + 250, y + 128, 54))
board = (f'<text x="60" y="80" font-family="{FONT}" font-weight="900" font-size="44" fill="{WHITE}">'
         f'CRAFT N BUILD — LOGO DIRECTIONS V2</text>'
         f'<text x="60" y="118" font-family="{FONT}" font-weight="500" font-size="24" fill="#9CA3AF">'
         f'Original marks · dark premium · violet/purple family</text>' + cells)
save("overview-v2", svg_wrap(1600, 1150, board), png_w=1600)

# ---------- 32px small-size test strip ----------
strip = ""
for idx, i in enumerate(range(1, 6)):
    x = 30 + idx * 180
    strip += (f'<g transform="translate({x},30) scale(0.16)">{SYMBOLS[i]()}</g>'
              f'<text x="{x+16}" y="95" font-family="{FONT}" font-weight="700" font-size="20" fill="{WHITE}">{i}</text>')
save("smallsize-32px-test", svg_wrap(960, 120, strip), png_w=960)
print("ALL DONE")
