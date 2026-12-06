#!/usr/bin/env python3
"""Craft N Build — 3 futuristic dynamic brand directions. Renders 9 MP4s + 3 posters."""
import math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FPS = 30
FONT_DIR = os.path.expanduser("~/.local/share/fonts/satoshi")
BLACK = os.path.join(FONT_DIR, "Satoshi-Black.ttf")
BOLD  = os.path.join(FONT_DIR, "Satoshi-Bold.ttf")
MED   = os.path.join(FONT_DIR, "Satoshi-Medium.ttf")

DARK = (7, 7, 13)
VIOLET = (108, 58, 237)
PURPLE = (168, 85, 247)
PLIGHT = (192, 132, 252)
LIME = (182, 255, 0)
WHITE = (248, 250, 252)
GREY = (148, 155, 175)

BASE = os.path.expanduser("~/workspace/craft-and-build/brand/futuristic")

def font(path, size): return ImageFont.truetype(path, size)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(t): return 1 - (1 - t) ** 3
def lerp(a, b, t): return a + (b - a) * t
def lerp_c(c1, c2, t): return tuple(int(lerp(a, b, t)) for a, b in zip(c1, c2))

def text_size(draw, s, f):
    bb = draw.textbbox((0, 0), s, font=f)
    return bb[2] - bb[0], bb[3] - bb[1], bb

def grad_text(size, s, f, c1, c2, vertical=False):
    tmp = Image.new("L", (10, 10), 0); d = ImageDraw.Draw(tmp)
    w, h, bb = text_size(d, s, f)
    mask = Image.new("L", (w + 8, h + 8), 0); md = ImageDraw.Draw(mask)
    md.text((4 - bb[0], 4 - bb[1]), s, font=f, fill=255)
    arr = np.zeros((mask.size[1], mask.size[0], 3), dtype=np.uint8)
    if vertical:
        for y in range(mask.size[1]):
            arr[y, :, :] = lerp_c(c1, c2, y / max(1, mask.size[1] - 1))
    else:
        for x in range(mask.size[0]):
            arr[:, x, :] = lerp_c(c1, c2, x / max(1, mask.size[0] - 1))
    out = Image.new("RGBA", mask.size, (0, 0, 0, 0))
    out.paste(Image.fromarray(arr), (0, 0), mask)
    return out

def glow_paste(base, layer, xy, blur=25, alpha=160):
    g = layer.copy()
    g.putalpha(g.getchannel("A").point(lambda a: int(a * alpha / 255)))
    g = g.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(g, xy)
    base.alpha_composite(layer, xy)

def glass_panel(base, box, radius=36, fill_a=26, border_a=70, glow=True):
    x0, y0, x1, y1 = box
    panel = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(panel)
    d.rounded_rectangle(box, radius, fill=(255, 255, 255, fill_a), outline=(255, 255, 255, border_a), width=2)
    if glow:
        g = panel.filter(ImageFilter.GaussianBlur(30))
        g.putalpha(g.getchannel("A").point(lambda a: int(a * 0.5)))
        base.alpha_composite(g)
    base.alpha_composite(panel)
    sheen = Image.new("RGBA", base.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sheen)
    sd.rounded_rectangle((x0, y0, x1, y0 + (y1 - y0) // 2), radius, fill=(255, 255, 255, 14))
    base.alpha_composite(sheen)

def particles(draw, W, H, t, T, seeds, color=WHITE, n=40):
    for i in range(n):
        sx, sy, sp, ph, sz = seeds[i]
        x = (sx * W + math.sin(2 * math.pi * (t / T) * sp + ph) * 30) % W
        y = (sy * H - (t / T) * 60 * sp) % H
        tw = 0.35 + 0.65 * abs(math.sin(math.pi * (t / T) * sp + ph))
        a = int(120 * tw)
        r = sz
        draw.ellipse((x - r, y - r, x + r, y + r), fill=color + (a,))

def make_seeds(n=60, seed=7):
    rnd = random.Random(seed)
    return [(rnd.random(), rnd.random(), rnd.uniform(0.5, 1.5), rnd.uniform(0, 6.28), rnd.uniform(1.5, 3.5)) for _ in range(n)]

SEEDS = make_seeds()

def radial_bg(W, H, center_col=(24, 16, 48), edge=DARK):
    y, x = np.mgrid[0:H, 0:W]
    d = np.sqrt(((x - W / 2) / (W * 0.75)) ** 2 + ((y - H / 2) / (H * 0.75)) ** 2)
    d = np.clip(d, 0, 1)[..., None]
    arr = (np.array(center_col) * (1 - d) + np.array(edge) * d).astype(np.uint8)
    return Image.fromarray(arr).convert("RGBA")

# ---------- Direction 1: Neon Glass ----------
def dir1_frame(W, H, t, T, mode):
    img = radial_bg(W, H, (26, 14, 58))
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy = W // 2, int(H * (0.42 if mode == "sting" else 0.36))
    for k in range(3):
        ang = 2 * math.pi * (t / T) * (1 + k * 0.5) + k * 2.1
        R = min(W, H) * (0.30 + 0.05 * k)
        pts = []
        for s in range(26):
            a = ang + s * 0.035
            pts.append((cx + R * math.cos(a), cy + R * math.sin(a) * 0.82))
        col = [VIOLET, PURPLE, PLIGHT][k]
        for i in range(len(pts) - 1):
            a = int(150 * (i / len(pts)))
            d.line([pts[i], pts[i + 1]], fill=col + (a,), width=4)
    particles(d, W, H, t, T, SEEDS, color=(200, 180, 255), n=45)
    pw, ph = int(W * 0.72), int(H * (0.34 if mode == "sting" else 0.30))
    glass_panel(img, (cx - pw // 2, cy - ph // 2, cx + pw // 2, cy + ph // 2))
    n_in = ease_out(clamp((t - 0.25) / 0.7))
    nsize = int(min(W, H) * 0.34 * (0.85 + 0.15 * n_in))
    if nsize > 10:
        nimg = grad_text((nsize, nsize), "N", font(BLACK, nsize), VIOLET, PLIGHT, vertical=True)
        nimg.putalpha(nimg.getchannel("A").point(lambda a: int(a * n_in)))
        glow_paste(img, nimg, (cx - nimg.size[0] // 2, cy - nimg.size[1] // 2), blur=28, alpha=170)
        sp_in = ease_out(clamp((t - 0.9) / 0.4))
        if sp_in > 0:
            sx, sy = cx + int(nimg.size[0] * 0.42), cy - int(nimg.size[1] * 0.44)
            r = int(16 * sp_in)
            d2 = ImageDraw.Draw(img, "RGBA")
            d2.polygon([(sx, sy - r), (sx + r // 3, sy - r // 3), (sx + r, sy), (sx + r // 3, sy + r // 3),
                        (sx, sy + r), (sx - r // 3, sy + r // 3), (sx - r, sy), (sx - r // 3, sy - r // 3)], fill=LIME + (255,))
    d = ImageDraw.Draw(img, "RGBA")
    if mode == "sting":
        name = "Craft N Build"
        f = font(BLACK, int(W * 0.085))
        w, h, bb = text_size(d, name, f)
        x = cx - w // 2
        y = cy + ph // 2 + int(H * 0.045)
        cxp = x
        for i, ch in enumerate(name):
            p = ease_out(clamp((t - 0.7 - i * 0.045) / 0.45))
            cw, _, _ = text_size(d, ch, f)
            if ch != " " and p > 0:
                col = PURPLE if ch == "N" else WHITE
                d.text((cxp, y + int((1 - p) * 46)), ch, font=f, fill=col + (int(255 * p),))
            cxp += cw if ch != " " else int(f.size * 0.32)
        sub_p = ease_out(clamp((t - 1.7) / 0.6))
        if sub_p > 0:
            sf = font(MED, int(W * 0.034))
            s = "Software  •  Websites  •  Design"
            sw, _, _ = text_size(d, s, sf)
            d.text((cx - sw // 2, y + int(H * 0.075)), s, font=sf, fill=GREY + (int(255 * sub_p),))
            lw = int(W * 0.16 * sub_p)
            d.rectangle((cx - lw // 2, y + int(H * 0.062), cx + lw // 2, y + int(H * 0.062) + 5), fill=LIME + (255,))
    else:
        post_text(d, W, H, t, mode, cy + ph // 2 + int(H * 0.05), accent=PURPLE)
    return img

# ---------- Direction 2: Liquid Chrome ----------
CHROME_STOPS = [(0.0, (38, 40, 52)), (0.22, (120, 130, 148)), (0.40, (236, 241, 248)),
                (0.52, (84, 92, 108)), (0.70, (198, 208, 224)), (0.85, (70, 76, 92)), (1.0, (44, 46, 58))]

def chrome_color(u):
    for i in range(len(CHROME_STOPS) - 1):
        u0, c0 = CHROME_STOPS[i]; u1, c1 = CHROME_STOPS[i + 1]
        if u0 <= u <= u1:
            return lerp_c(c0, c1, (u - u0) / max(1e-6, u1 - u0))
    return CHROME_STOPS[-1][1]

def chrome_N(size, t, T):
    f = font(BLACK, size)
    tmp = Image.new("L", (10, 10), 0); d = ImageDraw.Draw(tmp)
    w, h, bb = text_size(d, "N", f)
    mask = Image.new("L", (w + 8, h + 8), 0); md = ImageDraw.Draw(mask)
    md.text((4 - bb[0], 4 - bb[1]), "N", font=f, fill=255)
    W, H = mask.size
    arr = np.zeros((H, W, 3), dtype=np.float32)
    sweep = (t / T * 1.6) % 1.6 - 0.3
    for y in range(H):
        arr[y, :, :] = np.array(chrome_color(y / max(1, H - 1)), dtype=np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    diag = (xx + yy) / (W + H)
    shine = np.exp(-((diag - sweep) ** 2) / 0.004) * 130
    tint = np.array([60, 30, 110], dtype=np.float32) * 0.18
    arr = np.clip(arr + shine[..., None] + tint, 0, 255).astype(np.uint8)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.paste(Image.fromarray(arr), (0, 0), mask)
    return out

def dir2_frame(W, H, t, T, mode):
    img = radial_bg(W, H, (16, 16, 26))
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy = W // 2, int(H * (0.40 if mode == "sting" else 0.34))
    particles(d, W, H, t, T, SEEDS, color=(170, 180, 200), n=25)
    R = int(min(W, H) * 0.34)
    ring_a = int(70 + 40 * math.sin(2 * math.pi * t / T))
    d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(150, 160, 185, ring_a), width=2)
    n_in = ease_out(clamp((t - 0.2) / 0.8))
    pulse = 1 + 0.02 * math.sin(2 * math.pi * t / T * 2)
    nsize = int(min(W, H) * 0.40 * (0.8 + 0.2 * n_in) * pulse)
    if nsize > 10:
        nimg = chrome_N(nsize, t, T)
        nimg.putalpha(nimg.getchannel("A").point(lambda a: int(a * n_in)))
        sh = nimg.copy(); sh.putalpha(sh.getchannel("A").point(lambda a: int(a * 0.35)))
        sh = sh.filter(ImageFilter.GaussianBlur(24))
        img.alpha_composite(sh, (cx - nimg.size[0] // 2, cy - nimg.size[1] // 2 + 14))
        img.alpha_composite(nimg, (cx - nimg.size[0] // 2, cy - nimg.size[1] // 2))
        ref = nimg.transpose(Image.FLIP_TOP_BOTTOM)
        ref.putalpha(ref.getchannel("A").point(lambda a: int(a * 0.16)))
        img.alpha_composite(ref, (cx - nimg.size[0] // 2, cy + nimg.size[1] // 2 + 10))
    d = ImageDraw.Draw(img, "RGBA")
    if mode == "sting":
        p = ease_out(clamp((t - 0.8) / 0.7))
        if p > 0:
            f = font(BLACK, int(W * 0.082))
            name = "Craft N Build"
            w, h, bb = text_size(d, name, f)
            y = int(H * 0.72) + int((1 - p) * 40)
            d.text((cx - w // 2, y), name, font=f, fill=WHITE + (int(255 * p),))
            sf = font(MED, int(W * 0.033))
            s = "S O F T W A R E  •  W E B S I T E S  •  D E S I G N"
            sw, _, _ = text_size(d, s, sf)
            d.text((cx - sw // 2, y + int(H * 0.07)), s, font=sf, fill=GREY + (int(255 * p),))
    else:
        post_text(d, W, H, t, mode, int(H * 0.60), accent=(190, 200, 220))
    return img

# ---------- Direction 3: Aurora Mesh ----------
def aurora_bg(W, H, t, T):
    sw, sh = 240, int(240 * H / W)
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    img = np.zeros((sh, sw, 3), dtype=np.float32) + np.array(DARK, dtype=np.float32)
    blobs = [
        (VIOLET, 0.25, 0.22, 0.55, 0.85, 0.0),
        (PURPLE, 0.78, 0.35, 0.50, 0.85, 2.1),
        (PLIGHT, 0.60, 0.68, 0.45, 0.70, 4.0),
        (LIME,   0.85, 0.88, 0.20, 0.35, 1.0),
        ((59, 30, 160), 0.12, 0.75, 0.55, 0.9, 3.2),
        (PURPLE, 0.40, 0.50, 0.40, 0.55, 5.1),
        (VIOLET, 0.90, 0.10, 0.45, 0.6, 0.7),
    ]
    for col, bx, by, rad, inten, ph in blobs:
        cxx = (bx + 0.15 * math.sin(2 * math.pi * t / T + ph)) * sw
        cyy = (by + 0.15 * math.cos(2 * math.pi * t / T * 0.8 + ph)) * sh
        dist = ((xx - cxx) ** 2 + (yy - cyy) ** 2) / (rad * sw) ** 2
        g = np.exp(-dist * 1.6) * inten
        img += g[..., None] * np.array(col, dtype=np.float32)
    img = np.clip(img, 0, 255).astype(np.uint8)
    big = Image.fromarray(img).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(70))
    return big.convert("RGBA")

def dir3_frame(W, H, t, T, mode):
    img = aurora_bg(W, H, t, T)
    ov = Image.new("RGBA", (W, H), (5, 5, 12, 90))
    img.alpha_composite(ov)
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy = W // 2, int(H * (0.38 if mode == "sting" else 0.32))
    n_in = ease_out(clamp((t - 0.2) / 0.8))
    nsize = int(min(W, H) * 0.36 * (0.85 + 0.15 * n_in))
    if nsize > 10:
        nimg = grad_text((nsize, nsize), "N", font(BLACK, nsize), WHITE, PLIGHT, vertical=True)
        nimg.putalpha(nimg.getchannel("A").point(lambda a: int(a * n_in)))
        glow_paste(img, nimg, (cx - nimg.size[0] // 2, cy - nimg.size[1] // 2), blur=22, alpha=140)
    d = ImageDraw.Draw(img, "RGBA")
    if mode == "sting":
        words = ["Craft", "N", "Build"]
        f = font(BLACK, int(W * 0.10))
        widths = [text_size(d, w_, f)[0] for w_ in words]
        space = int(W * 0.03)
        total = sum(widths) + space * 2
        x = cx - total // 2
        y = int(H * 0.58)
        for i, w_ in enumerate(words):
            p = ease_out(clamp((t - 0.6 - i * 0.22) / 0.55))
            if p > 0:
                col = LIME if w_ == "N" else WHITE
                d.text((x, y + int((1 - p) * 60)), w_, font=f, fill=col + (int(255 * p),))
            x += widths[i] + space
        p2 = ease_out(clamp((t - 1.6) / 0.6))
        if p2 > 0:
            sf = font(BOLD, int(W * 0.036))
            s = "Software  •  Websites  •  Design"
            sw, _, _ = text_size(d, s, sf)
            d.text((cx - sw // 2, y + int(H * 0.085)), s, font=sf, fill=WHITE + (int(220 * p2),))
    else:
        post_text(d, W, H, t, mode, int(H * 0.56), accent=LIME)
    return img

# ---------- shared post text ----------
def post_text(d, W, H, t, mode, y0, accent=PURPLE):
    cx = W // 2
    if mode == "post_new":
        head, sub, foot = "NEW PROJECT", "Property Reel", "Craft N Build  •  Jaipur"
    else:
        head, sub, foot = "PROPERTY REEL", "Cinematic Walkthrough", "Craft N Build  •  Jaipur"
    p = ease_out(clamp((t - 0.3) / 0.8))
    if p <= 0: return
    fsize = int(W * 0.115)
    f = font(BLACK, fsize)
    w, h, bb = text_size(d, head, f)
    while w > W * 0.86 and fsize > 20:
        fsize -= 4
        f = font(BLACK, fsize)
        w, h, bb = text_size(d, head, f)
    d.text((cx - w // 2, y0 + int((1 - p) * 50)), head, font=f, fill=WHITE + (int(255 * p),))
    bw = int(W * 0.14 * p)
    d.rectangle((cx - bw // 2, y0 + int(H * 0.105), cx + bw // 2, y0 + int(H * 0.105) + 6), fill=accent + (255,))
    sf = font(BOLD, int(W * 0.048))
    sw, _, _ = text_size(d, sub, sf)
    d.text((cx - sw // 2, y0 + int(H * 0.135)), sub, font=sf, fill=(210, 215, 230, int(255 * p)))
    ff = font(MED, int(W * 0.032))
    fw, _, _ = text_size(d, foot, ff)
    d.text((cx - fw // 2, H - int(H * 0.07)), foot, font=ff, fill=GREY + (int(255 * p),))

# ---------- render ----------
DIRS = [
    ("dir1-neon-glass", dir1_frame),
    ("dir2-liquid-chrome", dir2_frame),
    ("dir3-aurora-mesh", dir3_frame),
]
JOBS = [
    ("sting", 1080, 1920, 3.5, "logo-sting"),
    ("post_new", 1080, 1350, 4.5, "post-new-project"),
    ("post_feature", 1080, 1350, 4.5, "post-property-reel"),
]

def render(dirname, fn, mode, W, H, dur, outname):
    outdir = os.path.join(BASE, dirname)
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, outname + ".mp4")
    frames = int(dur * FPS)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "medium",
           "-movflags", "+faststart", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    poster = None
    for i in range(frames):
        t = i / FPS
        img = fn(W, H, t, dur, mode).convert("RGB")
        if mode == "sting" and abs(t - 2.9) < 1 / FPS:
            poster = img.copy()
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    if proc.returncode != 0:
        print("FAIL", out); return None
    if poster is not None:
        p = os.path.join(outdir, "poster.png")
        poster.save(p)
        print("poster:", p)
    print("done:", out)
    return out

if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for dirname, fn in DIRS:
        if only and only not in dirname: continue
        for mode, W, H, dur, outname in JOBS:
            render(dirname, fn, mode, W, H, dur, outname)
    print("ALL DONE")
