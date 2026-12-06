#!/usr/bin/env python3
"""Craft N Build — logo directions builder.
Custom vector work: glyph outlines via fontTools, hand-coded symbols,
SVG masters -> PNG via cairosvg -> presentation sheets via PIL.
"""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.varLib.instancer import instantiateVariableFont
import cairosvg
from PIL import Image, ImageDraw, ImageFont

FONTS = os.path.expanduser("~/.local/share/fonts/")
OUT = os.path.expanduser("~/workspace/craft-and-build/brand/logo-directions/")
WORK = os.path.expanduser("~/workspace/craft-and-build/brand/work/")
os.makedirs(OUT, exist_ok=True)
os.makedirs(WORK, exist_ok=True)

INK = "#0E1B2C"
AMBER = "#F2A81D"
TEAL = "#0E9594"
WHITE = "#FFFFFF"
BLACK = "#141414"
GREY = "#8A94A6"
CAP = 700.0  # normalised cap height for all wordmark layout


class Face:
    def __init__(self, path, variations=None):
        self.font = TTFont(path)
        if variations:
            instantiateVariableFont(self.font, variations, inplace=True)
        self.gs = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.upem = self.font["head"].unitsPerEm
        self.cap = float(self.font["OS/2"].sCapHeight)

    def glyph(self, ch):
        gname = self.cmap[ord(ch)]
        pen = SVGPathPen(self.gs)
        self.gs[gname].draw(pen)
        bp = BoundsPen(self.gs)
        self.gs[gname].draw(bp)
        return pen.getCommands(), float(self.gs[gname].width), bp.bounds


mont = Face(FONTS + "realmedia/Montserrat-ExtraBold.ttf")
jakarta = Face(FONTS + "PlusJakartaSans.ttf", {"wght": 800})
fraunces = Face(FONTS + "Fraunces.ttf", {"wght": 900, "opsz": 40, "WONK": 1, "SOFT": 0})

KERN = {("C", "r"): -20, ("r", "a"): -8, ("a", "f"): -6, ("f", "t"): -14,
        ("B", "u"): -10, ("u", "i"): -4, ("i", "l"): -4, ("l", "d"): -4}


def wordmark(runs, tracking=-6.0, space_w=215.0):
    """runs: list of (text, face, fill, scale). Returns (svg_inner, width).
    Baseline at y=0, cap top at y=-CAP (y-down after flip handled per glyph)."""
    parts = []
    x = 0.0
    prev = None
    for text, face, fill, scale in runs:
        s = (CAP * scale) / face.cap
        for ch in text:
            if ch == " ":
                x += space_w
                prev = ch
                continue
            if prev is not None:
                x += KERN.get((prev, ch), 0.0)
            d, adv, _ = face.glyph(ch)
            parts.append(
                f'<path d="{d}" fill="{fill}" transform="translate({x:.1f},0) scale({s:.5f},{-s:.5f})"/>'
            )
            x += adv * s + tracking
            prev = ch
    return "".join(parts), x - tracking


# ---------------- Symbols ----------------

def symbol_monogram(c_fill, b_fill, knockout):
    """Interlocked C+B from Montserrat outlines, B knocked out of C."""
    dc, _, bc = mont.glyph("C")
    db, _, bb = mont.glyph("B")
    dx = 405.0  # B stem sits inside C opening
    top = 714.0  # C overshoot top
    inner = (
        f'<g transform="translate(0,{top}) scale(1,-1)">'
        f'<path d="{dc}" fill="{c_fill}"/>'
        f'<path d="{db}" fill="{b_fill}" stroke="{knockout}" stroke-width="50" '
        f'stroke-linejoin="round" transform="translate({dx},0)"/>'
        f"</g>"
    )
    w = dx + bb[2] + 25
    h = top + 14
    return inner, w, h


def symbol_pixel_n(upright, diagonal):
    """Chunky pixel/block N, 5x5 grid, 3-block diagonal in accent. Mascot-ready."""
    cell, gap, block, rx = 28, 4, 24, 5
    pattern = {(0, 0), (0, 4), (1, 0), (1, 1), (1, 4), (2, 0), (2, 2), (2, 4),
               (3, 0), (3, 3), (3, 4), (4, 0), (4, 4)}
    diag = {(1, 1), (2, 2), (3, 3)}
    rects = []
    for (r, c) in sorted(pattern):
        fill = diagonal if (r, c) in diag else upright
        rects.append(
            f'<rect x="{c*cell}" y="{r*cell}" width="{block}" height="{block}" rx="{rx}" fill="{fill}"/>'
        )
    size = 4 * cell + block
    return "".join(rects), float(size), float(size)


# ---------------- Lockups ----------------

def lockup(symbol, sym_w, sym_h, wm_inner, wm_w, sym_scale_h=1.18, gap_ratio=0.34):
    """Horizontal lockup: symbol left, wordmark right. Returns full SVG string."""
    target_h = CAP * sym_scale_h
    ss = target_h / sym_h
    sw = sym_w * ss
    gap = CAP * gap_ratio
    total_w = sw + gap + wm_w
    # cap band: y 0..CAP (baseline at CAP). Symbol centred on cap band.
    sym_y = (CAP - target_h) / 2
    top_pad = max(0.0, -sym_y)
    total_h = CAP + 2 * top_pad
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w:.0f} {total_h:.0f}">'
        f'<g transform="translate(0,{sym_y + top_pad:.1f}) scale({ss:.5f})">{symbol}</g>'
        f'<g transform="translate({sw + gap:.1f},{CAP + top_pad:.1f})">{wm_inner}</g>'
        f"</svg>"
    )
    return svg


def wordmark_only_svg(wm_inner, wm_w):
    pad = 30
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-CAP - pad} {wm_w + 2*pad:.0f} {CAP + 2*pad:.0f}">'
        f"{wm_inner}</svg>"
    )


def symbol_svg(inner, w, h):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}">{inner}</svg>'


# ---------------- Direction definitions ----------------

def d1(variant):
    if variant == "colour":
        sym, sw, sh = symbol_monogram(INK, AMBER, WHITE)
        wm, ww = wordmark([("Craft ", mont, INK, 1.0), ("N", mont, AMBER, 1.0), (" Build", mont, INK, 1.0)])
    elif variant == "black":
        sym, sw, sh = symbol_monogram(BLACK, BLACK, WHITE)
        wm, ww = wordmark([("Craft N Build", mont, BLACK, 1.0)])
    else:  # reverse
        sym, sw, sh = symbol_monogram(WHITE, WHITE, INK)
        wm, ww = wordmark([("Craft N Build", mont, WHITE, 1.0)])
    return lockup(sym, sw, sh, wm, ww), symbol_svg(sym, sw, sh)


def d2(variant):
    if variant == "colour":
        sym, sw, sh = symbol_pixel_n(INK, TEAL)
        wm, ww = wordmark([("Craft ", jakarta, INK, 1.0), ("N", jakarta, TEAL, 1.0), (" Build", jakarta, INK, 1.0)])
    elif variant == "black":
        sym, sw, sh = symbol_pixel_n(BLACK, BLACK)
        wm, ww = wordmark([("Craft N Build", jakarta, BLACK, 1.0)])
    else:
        sym, sw, sh = symbol_pixel_n(WHITE, WHITE)
        wm, ww = wordmark([("Craft N Build", jakarta, WHITE, 1.0)])
    return lockup(sym, sw, sh, wm, ww, sym_scale_h=1.22), symbol_svg(sym, sw, sh)


def n_only_svg(fill):
    """Serif N alone — favicon candidate for the typographic direction."""
    d, adv, b = fraunces.glyph("N")
    s = (CAP * 1.10) / fraunces.cap
    x0, y0, x1, y1 = b
    w, h = (x1 - x0) * s, (y1 - y0) * s
    inner = f'<path d="{d}" fill="{fill}" transform="translate({-x0 * s:.1f},{y1 * s:.1f}) scale({s:.5f},{-s:.5f})"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}">{inner}</svg>'


def d3(variant):
    if variant == "colour":
        wm, ww = wordmark([("Craft ", mont, INK, 1.0), ("N", fraunces, AMBER, 1.10), (" Build", mont, INK, 1.0)])
        nsvg = n_only_svg(AMBER)
    elif variant == "black":
        wm, ww = wordmark([("Craft ", mont, BLACK, 1.0), ("N", fraunces, BLACK, 1.10), (" Build", mont, BLACK, 1.0)])
        nsvg = n_only_svg(BLACK)
    else:
        wm, ww = wordmark([("Craft ", mont, WHITE, 1.0), ("N", fraunces, WHITE, 1.10), (" Build", mont, WHITE, 1.0)])
        nsvg = n_only_svg(WHITE)
    return wordmark_only_svg(wm, ww), nsvg


DIRECTIONS = {
    1: ("Interlocked C+B Monogram", d1, True),
    2: ("Pixel-Block N (Gen Z)", d2, True),
    3: ("Typographic — Serif N Hero", d3, True),
}


# ---------------- Rendering ----------------

def render(svg_str, width):
    return cairosvg.svg2png(bytestring=svg_str.encode(), output_width=width)


def img_from_png_bytes(b):
    import io
    return Image.open(io.BytesIO(b)).convert("RGBA")


def make_sheet(num, title, builder, has_symbol):
    colour_svg, sym_svg = builder("colour")
    black_svg, _ = builder("black")
    rev_svg, _ = builder("reverse")

    W, H = 1800, 1680
    sheet = Image.new("RGB", (W, H), "white")
    dr = ImageDraw.Draw(sheet)
    f_title = ImageFont.truetype(FONTS + "realmedia/Montserrat-ExtraBold.ttf", 44)
    f_label = ImageFont.truetype(FONTS + "Inter.ttf", 26)
    f_small = ImageFont.truetype(FONTS + "Inter.ttf", 22)

    dr.text((90, 56), f"CRAFT N BUILD — DIRECTION {num}", font=f_title, fill=(14, 27, 44))
    dr.text((90, 118), title, font=f_label, fill=(90, 102, 120))

    def paste_lockup(svg, y_top, band_h, width=1380):
        im = img_from_png_bytes(render(svg, width))
        x = (W - im.width) // 2
        y = y_top + (band_h - im.height) // 2
        sheet.paste(im, (x, y), im)
        return y + im.height

    # Panel A colour
    dr.text((90, 196), "COLOUR — ON WHITE", font=f_small, fill=(138, 148, 166))
    paste_lockup(colour_svg, 230, 300)
    # Panel B black
    dr.text((90, 566), "ONE COLOUR — BLACK", font=f_small, fill=(138, 148, 166))
    paste_lockup(black_svg, 600, 300)
    # Panel C reverse on ink
    dr.rectangle([0, 940, W, 1300], fill=(14, 27, 44))
    dr.text((90, 976), "REVERSE — WHITE ON INK NAVY", font=f_small, fill=(150, 165, 190))
    paste_lockup(rev_svg, 1010, 260)
    # Panel D small sizes
    dr.text((90, 1340), "SMALL-SIZE TEST — SYMBOL AT 64 / 32 / 16 PX (REAL SIZE) + LOCKUP AT 240 PX WIDE", font=f_small, fill=(138, 148, 166))
    x = 90
    if has_symbol:
        for px in (64, 32, 16):
            im = img_from_png_bytes(render(sym_svg, px))
            sheet.paste(im, (x, 1400), im)
            dr.text((x, 1480), f"{px}px", font=f_small, fill=(90, 102, 120))
            x += px + 60
        # on ink chip
        dr.rectangle([x, 1390, x + 190, 1474], fill=(14, 27, 44))
        im = img_from_png_bytes(render(builder("reverse")[1], 64))
        sheet.paste(im, (x + 20, 1400), im)
        dr.text((x + 20, 1480), "64px on ink", font=f_small, fill=(90, 102, 120))
        x += 260
    im = img_from_png_bytes(render(colour_svg, 240))
    sheet.paste(im, (x, 1400), im)
    dr.text((x, 1480), "lockup 240px", font=f_small, fill=(90, 102, 120))

    sheet.save(OUT + f"direction-{num}.png")
    with open(OUT + f"direction-{num}.svg", "w") as f:
        f.write(colour_svg)
    if sym_svg:
        with open(OUT + f"direction-{num}-symbol.svg", "w") as f:
            f.write(sym_svg)
    print(f"direction-{num} done")


if __name__ == "__main__":
    for num, (title, builder, has_symbol) in DIRECTIONS.items():
        make_sheet(num, title, builder, has_symbol)
