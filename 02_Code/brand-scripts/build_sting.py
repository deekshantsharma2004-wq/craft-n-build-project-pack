#!/usr/bin/env python3
"""Craft N Build — logo sting (DRAFT). 1080x1920, 30fps, 3s, silent.
Motion (brand-bound, D-015): dark bg -> N ribbon wipe reveal -> wordmark letter build -> lime spark pop -> hold."""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = os.path.expanduser('~/workspace/craft-and-build/brand/final')
MOTION = os.path.join(BASE, 'motion')
FRAMES = os.path.join(MOTION, 'frames')
os.makedirs(FRAMES, exist_ok=True)
FONTS = os.path.expanduser('~/.local/share/fonts/satoshi')

W, H, FPS, DUR = 1080, 1920, 30, 3.0
NFRAMES = int(FPS * DUR)
WHITE = (248, 250, 252)
GREY = (148, 152, 166)
LIME = (182, 255, 0)


def F(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def ease_out(t):
    return 1 - (1 - t) ** 3


def ease_out_back(t, s=1.7):
    return 1 + (s + 1) * (t - 1) ** 3 + s * (t - 1) ** 2


def clamp01(x):
    return max(0.0, min(1.0, x))


def vgrad(w, h, top, bottom):
    t = np.linspace(0, 1, h)[:, None, None]
    arr = (np.array(top)[None, None, :] * (1 - t) + np.array(bottom)[None, None, :] * t)
    return Image.fromarray(np.repeat(arr, w, axis=1).astype(np.uint8), 'RGB').convert('RGBA')


# static background with violet glow
bg = vgrad(W, H, (16, 14, 26), (11, 11, 16))
glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse([540 - 420, 760 - 420, 540 + 420, 760 + 420], fill=(108, 58, 237, 80))
bg.alpha_composite(glow.filter(ImageFilter.GaussianBlur(210)))

n_img = Image.open(os.path.join(MOTION, 'n-only.png')).convert('RGBA').resize((560, 560), Image.LANCZOS)
spark_img = Image.open(os.path.join(MOTION, 'spark-only.png')).convert('RGBA')
SYM_X, SYM_Y = 260, 470  # same as end-card mock
# spark center in symbol coords: spark center (168,46) in 200-grid -> in 560px symbol: (168+15.5)/200*560, (46-3.5)/200*560
SPK_CX = SYM_X + (168 - 15.5) / 200 * 560
SPK_CY = SYM_Y + (46 + 3.5) / 200 * 560

word = 'Craft N Build'
wfont = F('Satoshi-Black.ttf', 104)
tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
letter_w = [tmp.textlength(ch, font=wfont) for ch in word]
total_w = sum(letter_w)
start_x = (W - total_w) / 2
BASE_Y = 1120


def gradient_letter(ch, font):
    """Render one letter filled with purple->violet gradient."""
    w = int(tmp.textlength(ch, font=font)) + 8
    h = 160
    layer = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.text((4, 10), ch, font=font, fill=(255, 255, 255, 255))
    grad = vgrad(w, h, (168, 85, 247), (108, 58, 237))
    grad.putalpha(layer.split()[3])
    return grad


n_letter = gradient_letter('N', wfont)

for f in range(NFRAMES):
    t = f / FPS
    frame = bg.copy()
    # bg fade-in first 0.3s
    if t < 0.3:
        black = Image.new('RGBA', (W, H), (11, 11, 16, int(255 * (1 - ease_out(t / 0.3)))))
        frame.alpha_composite(black)

    # --- N reveal: diagonal wipe 0.3s..1.3s + scale settle ---
    rt = clamp01((t - 0.3) / 1.0)
    if rt > 0:
        e = ease_out(rt)
        scale = 0.96 + 0.04 * e
        sz = int(560 * scale)
        n = n_img.resize((sz, sz), Image.LANCZOS)
        # wipe mask: diagonal band sweeping left->right
        mask = Image.new('L', (sz, sz), 0)
        md = ImageDraw.Draw(mask)
        sweep = e * (sz * 1.5)
        md.polygon([(0, 0), (sweep, 0), (sweep - sz * 0.5, sz), (0, sz)], fill=255)
        alpha = n.split()[3].point(lambda a: a)
        from PIL import ImageChops
        n.putalpha(ImageChops.multiply(alpha, mask))
        frame.alpha_composite(n, (int(540 - sz / 2), int(750 - sz / 2)))

    # --- Wordmark letters: stagger fade+rise 1.1s..1.9s ---
    cx = start_x
    for i, ch in enumerate(word):
        lt = clamp01((t - (1.1 + i * 0.045)) / 0.35)
        if lt > 0 and ch != ' ':
            e = ease_out(lt)
            dy = int(26 * (1 - e))
            if ch == 'N' and i == 6:
                let = n_letter.copy()
                let.putalpha(let.split()[3].point(lambda a: int(a * e)))
                frame.alpha_composite(let, (int(cx - 4), BASE_Y - 10 + dy))
            else:
                layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(layer).text((cx, BASE_Y + dy), ch, font=wfont,
                                           fill=WHITE + (int(255 * e),))
                frame.alpha_composite(layer)
        cx += letter_w[i]

    # --- Spark pop 1.9s..2.3s (ease-out-back) ---
    st = clamp01((t - 1.9) / 0.4)
    if st > 0:
        s = max(0.01, ease_out_back(st))
        base = 104  # spark tight-cropped: 36u of 40u viewBox -> ~94px actual at 560px symbol
        sz = int(base * s)
        sp = spark_img.resize((sz, sz), Image.LANCZOS)
        frame.alpha_composite(sp, (int(SPK_CX - sz / 2), int(SPK_CY - sz / 2)))

    # --- Underline + sub-lines fade 2.1s..2.5s ---
    ut = clamp01((t - 2.1) / 0.4)
    if ut > 0:
        e = ease_out(ut)
        d = ImageDraw.Draw(frame)
        uw = int(200 * e)
        d.rounded_rectangle([540 - uw // 2, 1270, 540 + uw // 2, 1282], 6,
                            fill=LIME + (int(255 * e),))
        layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        for txt, yy, fnt in [('Software · Websites · Design', 1330, F('Satoshi-Medium.ttf', 40)),
                             ('Jaipur', 1395, F('Satoshi-Medium.ttf', 36))]:
            w = ld.textlength(txt, font=fnt)
            ld.text(((W - w) / 2, yy), txt, font=fnt, fill=GREY + (int(255 * e),))
        frame.alpha_composite(layer)

    frame.convert('RGB').save(os.path.join(FRAMES, f'f{f:03d}.png'))

print('frames done:', NFRAMES)
