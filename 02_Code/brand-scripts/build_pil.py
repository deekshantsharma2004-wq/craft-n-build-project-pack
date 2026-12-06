#!/usr/bin/env python3
"""V3 craft directions 1 & 3 — hand-built geometry, grain, real easing."""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.expanduser("~/workspace/craft-and-build/brand/v3-craft")
FONT_BLACK = os.path.expanduser("~/.local/share/fonts/satoshi/Satoshi-Black.ttf")
FONT_BOLD = os.path.expanduser("~/.local/share/fonts/satoshi/Satoshi-Bold.ttf")
FONT_MED = os.path.expanduser("~/.local/share/fonts/satoshi/Satoshi-Medium.ttf")

DARK = (11, 11, 16)
INK = (26, 26, 31)
PAPER = (248, 250, 252)
VIOLET = (124, 92, 255)
PURPLE = (168, 85, 247)
LIME = (182, 255, 0)
GREY = (150, 152, 165)

FPS = 30
SS = 2  # supersample

def ease_out_cubic(t): return 1 - (1 - t) ** 3
def ease_inout(t): return t * t * (3 - 2 * t)
def ease_out_back(t, s=1.2):
    return 1 + (s + 1) * (t - 1) ** 3 + s * (t - 1) ** 2
def clamp01(x): return max(0.0, min(1.0, x))
def seg(t, a, b): return clamp01((t - a) / (b - a))

def font(path, size): return ImageFont.truetype(path, int(size))

def add_grain(img, seed, strength=7):
    rng = np.random.default_rng(seed)
    arr = np.asarray(img).astype(np.int16)
    noise = rng.integers(-strength, strength + 1, arr.shape[:2])[..., None]
    out = np.clip(arr + noise, 0, 255).astype(np.uint8)
    return Image.fromarray(out)

def vignette(img, strength=0.35):
    w, h = img.size
    y, x = np.mgrid[0:h, 0:w]
    cx, cy = w / 2, h / 2
    d = np.sqrt(((x - cx) / (w * 0.75)) ** 2 + ((y - cy) / (h * 0.75)) ** 2)
    mask = np.clip(1 - strength * np.clip(d - 0.55, 0, None) ** 2 * 2.2, 0, 1)
    arr = (np.asarray(img).astype(np.float32) * mask[..., None]).astype(np.uint8)
    return Image.fromarray(arr)

def bg(w, h, base=DARK, glow=(38, 28, 66), glow_pos=(0.5, 0.42), glow_r=0.55):
    img = Image.new("RGB", (w, h), base)
    ov = Image.new("RGB", (w, h), (0, 0, 0))
    d = ImageDraw.Draw(ov)
    gx, gy, gr = w * glow_pos[0], h * glow_pos[1], w * glow_r
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=glow)
    ov = ov.filter(ImageFilter.GaussianBlur(w * 0.18))
    arr = np.clip(np.asarray(img).astype(np.int16) + np.asarray(ov).astype(np.int16), 0, 255)
    return Image.fromarray(arr.astype(np.uint8))

def text_tracked(draw, xy, text, fnt, fill, tracking=0, anchor_left=True):
    """Draw text with manual letter tracking. Returns total width."""
    x, y = xy
    widths = []
    for ch in text:
        bbox = draw.textbbox((0, 0), ch, font=fnt)
        widths.append(draw.textlength(ch, font=fnt))
    total = sum(widths) + tracking * (len(text) - 1)
    if not anchor_left:
        x -= total / 2
    cx = x
    for ch, wd in zip(text, widths):
        draw.text((cx, y), ch, font=fnt, fill=fill)
        cx += wd + tracking
    return total

def text_width(draw, text, fnt, tracking=0):
    return sum(draw.textlength(c, font=fnt) for c in text) + tracking * (len(text) - 1)

# ---------------- Dir1: custom C+N+B monogram geometry ----------------
# Grid space 1000x1000. Stroke-based construction.
STROKE = 62
def draw_mark(draw, cx, cy, size, progress, color=PAPER, lime=LIME):
    """Interlocking C + N + B. progress 0..1 draws strokes in sequence."""
    s = size / 1000.0
    def P(x, y): return (cx + (x - 500) * s, cy + (y - 500) * s)
    wdt = max(2, int(STROKE * s))
    # stroke sequence with weights: C arc, N left, N diag, N right(=B stem), B bump1, B bump2
    seq = [("arcC", 0.34), ("line", 0.14), ("diag", 0.18), ("lineR", 0.14), ("bump1", 0.10), ("bump2", 0.10)]
    acc = 0.0
    parts = {}
    for name, wt in seq:
        parts[name] = clamp01((progress - acc) / wt)
        acc += wt
    # C arc: center 500,500 r 300, from 52deg to 308deg (PIL clockwise through west)
    p = parts["arcC"]
    if p > 0:
        x0, y0 = P(200, 200); x1, y1 = P(800, 800)
        draw.arc([x0, y0, x1, y1], start=52, end=52 + 256 * p, fill=color, width=wdt)
    # N left stem 400,660 -> 400,340
    p = parts["line"]
    if p > 0:
        x0, y0 = P(400, 660); x1, y1 = P(400, 660 - 320 * p)
        draw.line([x0, y0, x1, y1], fill=color, width=wdt)
        if p >= 1: draw.ellipse([x1 - wdt/2, y1 - wdt/2, x1 + wdt/2, y1 + wdt/2], fill=color)
    # N diagonal 400,340 -> 600,660
    p = parts["diag"]
    if p > 0:
        x0, y0 = P(400, 340); x1, y1 = P(400 + 200 * p, 340 + 320 * p)
        draw.line([x0, y0, x1, y1], fill=color, width=wdt)
    # N right stem / B stem 600,660 -> 600,340
    p = parts["lineR"]
    if p > 0:
        x0, y0 = P(600, 660); x1, y1 = P(600, 660 - 320 * p)
        draw.line([x0, y0, x1, y1], fill=color, width=wdt)
        if p >= 1: draw.ellipse([x1 - wdt/2, y1 - wdt/2, x1 + wdt/2, y1 + wdt/2], fill=color)
    # B bumps on right stem: centers (600,418) r92, (600,582) r92, east half
    for name, cyy in (("bump1", 418), ("bump2", 582)):
        p = parts[name]
        if p > 0:
            x0, y0 = P(508, cyy - 92); x1, y1 = P(692, cyy + 92)
            draw.arc([x0, y0, x1, y1], start=-90, end=-90 + 180 * p, fill=color, width=int(wdt * 0.82))
    # lime point: single accent at top-left joint of N, appears at end
    if progress >= 0.98:
        lx, ly = P(400, 340); r = wdt * 0.62
        draw.ellipse([lx - r, ly - r, lx + r, ly + r], fill=lime)

def render_dir1_sting_frame(t, W=1080, H=1920):
    img = bg(W * SS, H * SS)
    d = ImageDraw.Draw(img)
    mark_p = ease_out_cubic(seg(t, 0.25, 2.0))
    draw_mark(d, W * SS * 0.5, H * SS * 0.40, 620 * SS, mark_p)
    # wordmark letters rise
    f_wm = font(FONT_BLACK, 92 * SS)
    word = "Craft N Build"
    tw = text_width(d, word, f_wm, tracking=2 * SS)
    x = (W * SS - tw) / 2
    base_y = H * SS * 0.565
    for i, ch in enumerate(word):
        p = ease_out_back(seg(t, 1.55 + i * 0.045, 2.15 + i * 0.045))
        if p <= 0: continue
        dy = (1 - p) * 46 * SS
        col = VIOLET if ch == "N" and i == 6 else PAPER
        alpha = clamp01(p)
        # fake fade by blending toward bg color
        col = tuple(int(c * alpha + b * (1 - alpha)) for c, b in zip(col, DARK))
        d.text((x, base_y + dy), ch, font=f_wm, fill=col)
        x += d.textlength(ch, font=f_wm) + 2 * SS
    # rule + descriptor
    p = ease_out_cubic(seg(t, 2.25, 2.9))
    if p > 0:
        rw = 150 * SS * p
        cx = W * SS / 2
        d.line([cx - rw / 2, H * SS * 0.645, cx + rw / 2, H * SS * 0.645], fill=LIME, width=5 * SS)
        f_desc = font(FONT_MED, 34 * SS)
        desc = "SOFTWARE  ·  WEBSITES  ·  DESIGN"
        a = clamp01((p - 0.25) / 0.75)
        col = tuple(int(c * a + b * (1 - a)) for c, b in zip(GREY, DARK))
        text_tracked(d, (W * SS / 2, H * SS * 0.662), desc, f_desc, col, tracking=6 * SS, anchor_left=False)
    img = img.resize((W, H), Image.LANCZOS)
    img = vignette(img)
    return img

def render_dir1_post_frame(t, W=1080, H=1350):
    img = bg(W * SS, H * SS, glow_pos=(0.5, 0.3))
    d = ImageDraw.Draw(img)
    mark_p = ease_out_cubic(seg(t, 0.15, 1.1))
    draw_mark(d, 150 * SS, 150 * SS, 210 * SS, mark_p)
    # kicker
    p = ease_out_cubic(seg(t, 0.8, 1.5))
    if p > 0:
        f_k = font(FONT_BOLD, 34 * SS)
        col = tuple(int(c * p + b * (1 - p)) for c, b in zip(LIME, DARK))
        text_tracked(d, (84 * SS, 400 * SS), "NEW PROJECT", f_k, col, tracking=8 * SS)
    # headline words rise with overshoot
    lines = [("Property", PAPER), ("Reel", PAPER)]
    f_h = font(FONT_BLACK, 168 * SS)
    y = 470 * SS
    for i, (ln, col) in enumerate(lines):
        p = ease_out_back(seg(t, 1.0 + i * 0.22, 1.9 + i * 0.22))
        if p > 0:
            dy = (1 - p) * 70 * SS
            a = clamp01(p)
            c2 = tuple(int(c * a + b * (1 - a)) for c, b in zip(col, DARK))
            d.text((80 * SS, y + dy), ln, font=f_h, fill=c2)
        y += 195 * SS
    # sub line
    p = ease_out_cubic(seg(t, 1.9, 2.6))
    if p > 0:
        f_s = font(FONT_MED, 42 * SS)
        col = tuple(int(c * p + b * (1 - p)) for c, b in zip(GREY, DARK))
        d.text((84 * SS, 880 * SS), "Shot on location. Edited to sell.", font=f_s, fill=col)
    # bottom strip: rule + wordmark
    p = ease_out_cubic(seg(t, 2.4, 3.2))
    if p > 0:
        d.line([84 * SS, 1180 * SS, (84 + 912 * p) * SS, 1180 * SS], fill=VIOLET, width=4 * SS)
        f_wm = font(FONT_BLACK, 52 * SS)
        a = clamp01((p - 0.3) / 0.7)
        col = tuple(int(c * a + b * (1 - a)) for c, b in zip(PAPER, DARK))
        text_tracked(d, (84 * SS, 1215 * SS), "Craft N Build", f_wm, col, tracking=1 * SS)
        f_r = font(FONT_MED, 34 * SS)
        colg = tuple(int(c * a + b * (1 - a)) for c, b in zip(GREY, DARK))
        rw = text_width(d, "JAIPUR", f_r, tracking=6 * SS)
        text_tracked(d, (996 * SS - rw, 1228 * SS), "JAIPUR", f_r, colg, tracking=6 * SS)
    img = img.resize((W, H), Image.LANCZOS)
    img = vignette(img, 0.28)
    return img

# ---------------- Dir3: Editorial type-first ----------------
def render_dir3_sting_frame(t, W=1080, H=1920):
    img = Image.new("RGB", (W * SS, H * SS), DARK)
    d = ImageDraw.Draw(img)
    # top meta row
    p = ease_out_cubic(seg(t, 0.1, 0.8))
    if p > 0:
        f_m = font(FONT_MED, 30 * SS)
        col = tuple(int(c * p + b * (1 - p)) for c, b in zip(GREY, DARK))
        text_tracked(d, (84 * SS, 110 * SS), "EST. JAIPUR", f_m, col, tracking=5 * SS)
        rw = text_width(d, "SOFTWARE / WEBSITES / DESIGN", f_m, tracking=5 * SS)
        text_tracked(d, (996 * SS - rw, 110 * SS), "SOFTWARE / WEBSITES / DESIGN", f_m, col, tracking=5 * SS)
        d.line([84 * SS, 175 * SS, 996 * SS, 175 * SS], fill=(60, 60, 72), width=2 * SS)
    # hero lines — auto-fit so CRAFT never touches the right edge
    lines = [("CRAFT", PAPER), ("N", LIME), ("BUILD", PAPER)]
    size = 300 * SS
    while size > 80 * SS:
        f_try = font(FONT_BLACK, size)
        if text_width(d, "CRAFT", f_try, tracking=0) <= 900 * SS:
            break
        size -= 6 * SS
    f_h = font(FONT_BLACK, size)
    y = 560 * SS
    for i, (ln, col) in enumerate(lines):
        p = ease_out_back(seg(t, 0.35 + i * 0.28, 1.35 + i * 0.28), s=0.9)
        if p > 0:
            dx = (1 - p) * -140 * SS
            a = clamp01(p)
            c2 = tuple(int(c * a + b * (1 - a)) for c, b in zip(col, DARK))
            tracking = int((1 - ease_out_cubic(clamp01(p))) * 26) * SS
            text_tracked(d, (76 * SS + dx, y), ln, f_h, c2, tracking=tracking)
        y += int(size * 1.08)
    # bottom: index list
    items = [("01", "Software"), ("02", "Websites"), ("03", "Design")]
    yy = 1620 * SS
    for i, (num, name) in enumerate(items):
        p = ease_out_cubic(seg(t, 1.7 + i * 0.18, 2.4 + i * 0.18))
        if p > 0:
            f_n = font(FONT_MED, 36 * SS)
            f_i = font(FONT_BOLD, 44 * SS)
            cn = tuple(int(c * p + b * (1 - p)) for c, b in zip(VIOLET, DARK))
            ci = tuple(int(c * p + b * (1 - p)) for c, b in zip(PAPER, DARK))
            d.text((84 * SS, yy + 6 * SS), num, font=f_n, fill=cn)
            d.text((190 * SS, yy), name, font=f_i, fill=ci)
            d.line([84 * SS, yy + 78 * SS, 996 * SS, yy + 78 * SS], fill=(48, 48, 58), width=2 * SS)
        yy += 95 * SS
    img = img.resize((W, H), Image.LANCZOS)
    img = vignette(img, 0.22)
    return img

def render_dir3_post_frame(t, W=1080, H=1350):
    img = Image.new("RGB", (W * SS, H * SS), DARK)
    d = ImageDraw.Draw(img)
    # top strip
    p = ease_out_cubic(seg(t, 0.1, 0.7))
    if p > 0:
        f_m = font(FONT_BOLD, 32 * SS)
        col = tuple(int(c * p + b * (1 - p)) for c, b in zip(PAPER, DARK))
        text_tracked(d, (84 * SS, 84 * SS), "CRAFT N BUILD", f_m, col, tracking=4 * SS)
        f_m2 = font(FONT_MED, 30 * SS)
        colg = tuple(int(c * p + b * (1 - p)) for c, b in zip(GREY, DARK))
        rw = text_width(d, "JAIPUR", f_m2, tracking=5 * SS)
        text_tracked(d, (996 * SS - rw, 86 * SS), "JAIPUR", f_m2, colg, tracking=5 * SS)
        d.line([84 * SS, 150 * SS, 996 * SS, 150 * SS], fill=(60, 60, 72), width=2 * SS)
    # kicker with lime block
    p = ease_out_back(seg(t, 0.5, 1.2), s=0.8)
    if p > 0:
        bw = 26 * SS
        d.rectangle([84 * SS, 300 * SS, 84 * SS + bw * clamp01(p), 300 * SS + 44 * SS], fill=LIME)
        f_k = font(FONT_BOLD, 38 * SS)
        a = clamp01(p)
        col = tuple(int(c * a + b * (1 - a)) for c, b in zip(PAPER, DARK))
        text_tracked(d, (140 * SS, 300 * SS), "NEW PROJECT", f_k, col, tracking=7 * SS)
    # headline
    lines = [("Property", PAPER), ("Reel", VIOLET)]
    f_h = font(FONT_BLACK, 196 * SS)
    y = 400 * SS
    for i, (ln, col) in enumerate(lines):
        p = ease_out_back(seg(t, 0.8 + i * 0.24, 1.8 + i * 0.24), s=0.9)
        if p > 0:
            dx = (1 - p) * -120 * SS
            a = clamp01(p)
            c2 = tuple(int(c * a + b * (1 - a)) for c, b in zip(col, DARK))
            d.text((76 * SS + dx, y), ln, font=f_h, fill=c2)
        y += 228 * SS
    # meta rows
    rows = [("Format", "Vertical reel"), ("Shot", "On location"), ("Edited", "In-house")]
    yy = 920 * SS
    for i, (k, v) in enumerate(rows):
        p = ease_out_cubic(seg(t, 1.8 + i * 0.2, 2.5 + i * 0.2))
        if p > 0:
            f_k = font(FONT_MED, 36 * SS)
            f_v = font(FONT_BOLD, 40 * SS)
            ck = tuple(int(c * p + b * (1 - p)) for c, b in zip(GREY, DARK))
            cv = tuple(int(c * p + b * (1 - p)) for c, b in zip(PAPER, DARK))
            d.text((84 * SS, yy), k, font=f_k, fill=ck)
            vw = d.textlength(v, font=f_v)
            d.text((996 * SS - vw, yy - 2 * SS), v, font=f_v, fill=cv)
            d.line([84 * SS, yy + 66 * SS, 996 * SS, yy + 66 * SS], fill=(48, 48, 58), width=2 * SS)
        yy += 82 * SS
    img = img.resize((W, H), Image.LANCZOS)
    img = vignette(img, 0.22)
    return img

def encode(frames_dir, out_mp4, fps=FPS):
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps),
           "-i", os.path.join(frames_dir, "f%04d.png"),
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
           "-movflags", "+faststart", out_mp4]
    subprocess.run(cmd, check=True)

def build(name, render_fn, dur, outdir, poster_t):
    os.makedirs(outdir, exist_ok=True)
    fdir = os.path.join(outdir, "frames")
    os.makedirs(fdir, exist_ok=True)
    n = int(dur * FPS)
    poster = None
    for i in range(n):
        t = i / FPS
        img = render_fn(t)
        img = add_grain(img, seed=1000 + i, strength=6)
        img.save(os.path.join(fdir, f"f{i:04d}.png"))
        if abs(t - poster_t) < 0.5 / FPS:
            poster = img
    if poster is None:
        poster = add_grain(render_fn(poster_t), seed=7, strength=6)
    poster.save(os.path.join(outdir, "poster.png"))
    encode(fdir, os.path.join(outdir, name))
    print("built", outdir, name, flush=True)

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "dir1"):
        build("logo-sting.mp4", render_dir1_sting_frame, 3.5, os.path.join(ROOT, "dir1-monogram"), 3.2)
        build("post-new-project.mp4", render_dir1_post_frame, 4.5, os.path.join(ROOT, "dir1-monogram"), 4.2)
    if which in ("all", "dir3"):
        build("logo-sting.mp4", render_dir3_sting_frame, 3.5, os.path.join(ROOT, "dir3-editorial"), 3.2)
        build("post-new-project.mp4", render_dir3_post_frame, 4.5, os.path.join(ROOT, "dir3-editorial"), 4.2)
    print("PIL DONE")
