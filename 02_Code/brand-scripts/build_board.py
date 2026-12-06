#!/usr/bin/env python3
"""Craft N Build — Brand Board visuals (DRAFT / APPROVAL PENDING).
Mocks only: no fake stats, no fake contact numbers, no slogan (hold per D-026)."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = os.path.expanduser('~/workspace/craft-and-build/brand/final')
PNG = os.path.join(BASE, 'png')
OUT = os.path.join(BASE, 'board')
os.makedirs(OUT, exist_ok=True)
FONTS = os.path.expanduser('~/.local/share/fonts/satoshi')

INK = (26, 26, 31)
DARK = (11, 11, 16)
DARK2 = (20, 20, 28)
WHITE = (248, 250, 252)
VIOLET = (108, 58, 237)
PURPLE = (168, 85, 247)
LIME = (182, 255, 0)
GREY = (148, 152, 166)
LIGHT_BG = (246, 247, 250)


def F(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def vgrad(w, h, top, bottom):
    t = np.linspace(0, 1, h)[:, None, None]
    arr = (np.array(top)[None, None, :] * (1 - t) + np.array(bottom)[None, None, :] * t)
    arr = np.repeat(arr, w, axis=1).astype(np.uint8)
    return Image.fromarray(arr, 'RGB').convert('RGBA')


def glow(img, cx, cy, r, color, alpha=90):
    g = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color + (alpha,))
    g = g.filter(ImageFilter.GaussianBlur(r // 2))
    img.alpha_composite(g)


def center_text(d, cx, y, text, font, fill):
    w = d.textlength(text, font=font)
    d.text((cx - w / 2, y), text, font=font, fill=fill)
    return w


def load(name):
    return Image.open(os.path.join(PNG, name)).convert('RGBA')


def circle_crop(img, size):
    img = img.resize((size, size), Image.LANCZOS)
    mask = Image.new('L', (size, size), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, size, size], fill=255)
    out = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    return out


# ---------- 1. Reel end-card 1080x1920 ----------
def reel_endcard():
    img = vgrad(1080, 1920, (16, 14, 26), DARK)
    glow(img, 540, 760, 420, VIOLET, 80)
    sym = load('logo-symbol-color-1024.png').resize((560, 560), Image.LANCZOS)
    img.alpha_composite(sym, (260, 470))
    d = ImageDraw.Draw(img)
    center_text(d, 540, 1120, 'Craft N Build', F('Satoshi-Black.ttf', 104), WHITE)
    # lime underline accent
    d.rounded_rectangle([440, 1270, 640, 1282], 6, fill=LIME)
    center_text(d, 540, 1330, 'Software · Websites · Design', F('Satoshi-Medium.ttf', 40), GREY)
    center_text(d, 540, 1395, 'Jaipur', F('Satoshi-Medium.ttf', 36), GREY)
    img.convert('RGB').save(os.path.join(OUT, '01-reel-endcard.png'))
    return img


# ---------- 2. Instagram profile mock ----------
def instagram_mock():
    img = Image.new('RGBA', (1080, 1350), (255, 255, 255, 255))
    d = ImageDraw.Draw(img)
    # top bar
    d.text((60, 46), 'craftnbuild', font=F('Satoshi-Bold.ttf', 44), fill=INK)
    d.ellipse([930, 46, 976, 92], outline=INK, width=4)
    d.ellipse([945, 61, 961, 77], fill=INK)
    # DP with gradient ring
    ring = Image.new('RGBA', (300, 300), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    for i in range(300):
        t = i / 300
        c = tuple(int(PURPLE[k] * (1 - t) + LIME[k] * t * 0.35) for k in range(3))
        rd.line([(i, 0), (i, 300)], fill=c + (255,))
    ringmask = Image.new('L', (300, 300), 0)
    ImageDraw.Draw(ringmask).ellipse([0, 0, 300, 300], fill=255)
    ring.putalpha(ringmask)
    img.alpha_composite(ring, (60, 170))
    dpbg = Image.new('RGBA', (272, 272), (20, 20, 28, 255))
    symdp = load('logo-symbol-color-1024.png').resize((190, 190), Image.LANCZOS)
    dpbg.alpha_composite(symdp, (41, 41))
    dp = circle_crop(dpbg, 272)
    img.alpha_composite(dp, (74, 184))
    # stats (no fake numbers)
    for i, lab in enumerate(['Posts', 'Followers', 'Following']):
        x = 470 + i * 195
        center_text(d, x, 240, '—', F('Satoshi-Black.ttf', 46), INK)
        center_text(d, x, 300, lab, F('Satoshi-Medium.ttf', 30), INK)
    # name + bio
    d.text((60, 520), 'Craft N Build', font=F('Satoshi-Bold.ttf', 42), fill=INK)
    d.text((60, 580), 'Software · Websites · Design', font=F('Satoshi-Medium.ttf', 36), fill=INK)
    d.text((60, 630), 'Jaipur', font=F('Satoshi-Medium.ttf', 36), fill=GREY)
    # buttons
    d.rounded_rectangle([60, 710, 520, 800], 18, fill=VIOLET)
    center_text(d, 290, 733, 'Follow', F('Satoshi-Bold.ttf', 38), WHITE)
    d.rounded_rectangle([545, 710, 1020, 800], 18, fill=(238, 239, 243, 255))
    center_text(d, 782, 733, 'Message', F('Satoshi-Bold.ttf', 38), INK)
    # post grid placeholders (brand-coloured tiles, no fake content claims)
    tiles = [(VIOLET, 'N'), (DARK2, 'N'), (PURPLE, 'N'), (DARK2, 'N'), (VIOLET, 'N'), (PURPLE, 'N')]
    for i, (c, ch) in enumerate(tiles):
        x = 8 + (i % 3) * 360
        y = 840 + (i // 3) * 250
        d.rectangle([x, y, x + 352, y + 242], fill=c + (255,))
        center_text(d, x + 176, y + 78, ch, F('Satoshi-Black.ttf', 84), WHITE)
    img.convert('RGB').save(os.path.join(OUT, '02-instagram-profile.png'))
    return img


# ---------- 3. WhatsApp DP mock ----------
def whatsapp_mock():
    img = Image.new('RGBA', (1080, 800), (255, 255, 255, 255))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 1080, 130], fill=(0, 92, 75, 255))
    d.text((60, 42), 'WhatsApp', font=F('Satoshi-Bold.ttf', 44), fill=WHITE)
    d.text((60, 190), 'Chats', font=F('Satoshi-Black.ttf', 40), fill=INK)
    # chat row with our DP
    dpbg = Image.new('RGBA', (150, 150), (20, 20, 28, 255))
    symdp = load('logo-symbol-color-1024.png').resize((104, 104), Image.LANCZOS)
    dpbg.alpha_composite(symdp, (23, 23))
    dp = circle_crop(dpbg, 150)
    img.alpha_composite(dp, (60, 290))
    d.text((250, 310), 'Craft N Build', font=F('Satoshi-Bold.ttf', 44), fill=INK)
    d.text((250, 375), 'Business Account', font=F('Satoshi-Medium.ttf', 34), fill=(0, 140, 110, 255))
    d.text((250, 425), 'Software · Websites · Design — Jaipur', font=F('Satoshi-Medium.ttf', 32), fill=GREY)
    d.line([(250, 500), (1020, 500)], fill=(230, 231, 235, 255), width=2)
    # profile header preview
    d.text((60, 560), 'Profile preview', font=F('Satoshi-Bold.ttf', 34), fill=GREY)
    dpbg2 = Image.new('RGBA', (110, 110), (20, 20, 28, 255))
    symdp2 = load('logo-symbol-color-1024.png').resize((76, 76), Image.LANCZOS)
    dpbg2.alpha_composite(symdp2, (17, 17))
    dp2 = circle_crop(dpbg2, 110)
    img.alpha_composite(dp2, (60, 630))
    d.text((200, 655), 'Craft N Build', font=F('Satoshi-Bold.ttf', 40), fill=INK)
    d.text((200, 712), 'Jaipur', font=F('Satoshi-Medium.ttf', 32), fill=GREY)
    img.convert('RGB').save(os.path.join(OUT, '03-whatsapp-dp.png'))
    return img


# ---------- 4. App icon home-screen grid ----------
def homescreen_mock():
    img = vgrad(1080, 1350, (24, 18, 44), DARK)
    d = ImageDraw.Draw(img)
    generic = [(58, 62, 78), (38, 92, 70), (90, 70, 40), (52, 52, 96), (96, 52, 62),
               (40, 84, 96), (84, 84, 40), (62, 40, 96), (44, 66, 44), (96, 76, 52), (70, 70, 70)]
    glyphs = ['Aa', 'Bb', 'Cc', 'Dd', 'Ee', 'Ff', 'Gg', 'Hh', 'Ii', 'Jj', 'Kk']
    ours = load('app-icon-512.png').resize((190, 190), Image.LANCZOS)
    pos = 0
    for r in range(3):
        for c in range(4):
            x = 70 + c * 250
            y = 140 + r * 320
            if r == 1 and c == 1:
                img.alpha_composite(ours, (x, y))
                center_text(d, x + 95, y + 205, 'Craft N Build', F('Satoshi-Bold.ttf', 30), WHITE)
            else:
                col = generic[pos % len(generic)]
                d.rounded_rectangle([x, y, x + 190, y + 190], 44, fill=col + (255,))
                center_text(d, x + 95, y + 62, glyphs[pos % len(glyphs)], F('Satoshi-Bold.ttf', 58), WHITE)
                center_text(d, x + 95, y + 205, 'App', F('Satoshi-Medium.ttf', 28), (200, 202, 212, 255))
                pos += 1
    center_text(d, 540, 70, 'Home Screen', F('Satoshi-Bold.ttf', 38), GREY)
    img.convert('RGB').save(os.path.join(OUT, '04-appicon-homescreen.png'))
    return img


# ---------- 5. Visiting card front + back ----------
def card_mock():
    img = Image.new('RGBA', (1600, 1150), (30, 30, 38, 255))
    # front card
    front = vgrad(1050, 600, (18, 16, 30), DARK)
    glow(front, 210, 300, 260, VIOLET, 70)
    sym = load('logo-symbol-color-1024.png').resize((300, 300), Image.LANCZOS)
    front.alpha_composite(sym, (60, 150))
    fd = ImageDraw.Draw(front)
    fd.text((400, 215), 'Craft N Build', font=F('Satoshi-Black.ttf', 74), fill=WHITE)
    fd.text((404, 315), 'Software · Websites · Design', font=F('Satoshi-Medium.ttf', 32), fill=GREY)
    fd.rounded_rectangle([404, 375, 504, 383], 4, fill=LIME)
    img.alpha_composite(front, (60, 60))
    # back card
    back = Image.new('RGBA', (1050, 600), WHITE + (255,))
    bd = ImageDraw.Draw(back)
    logo = load('logo-full-color-1200.png').resize((560, 196), Image.LANCZOS)
    back.alpha_composite(logo, (60, 50))
    bd.text((64, 300), 'Deekshant Sharma', font=F('Satoshi-Bold.ttf', 46), fill=INK)
    bd.text((64, 365), 'Founder', font=F('Satoshi-Medium.ttf', 34), fill=GREY)
    bd.text((64, 450), 'Phone: +91 __________', font=F('Satoshi-Medium.ttf', 34), fill=INK)
    bd.text((64, 500), 'Jaipur', font=F('Satoshi-Medium.ttf', 34), fill=INK)
    bd.rectangle([0, 584, 1050, 600], fill=VIOLET + (255,))
    img.alpha_composite(back, (490, 490))
    img.convert('RGB').save(os.path.join(OUT, '05-visiting-card.png'))
    return img


# ---------- 6. Website hero mock ----------
def website_mock():
    img = Image.new('RGBA', (1600, 1000), (245, 246, 248, 255))
    d = ImageDraw.Draw(img)
    # browser chrome
    d.rectangle([0, 0, 1600, 84], fill=(232, 233, 238, 255))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([30 + i * 44, 26, 62 + i * 44, 58], fill=c + (255,))
    d.rounded_rectangle([200, 18, 1100, 66], 12, fill=(255, 255, 255, 255))
    d.text((224, 30), 'craftnbuild — website (mock)', font=F('Satoshi-Medium.ttf', 26), fill=GREY)
    # hero
    hero = vgrad(1600, 916, (16, 14, 28), DARK)
    glow(hero, 1250, 300, 380, VIOLET, 70)
    img.alpha_composite(hero, (0, 84))
    d = ImageDraw.Draw(img)
    logo = load('logo-full-reversed-1200.png').resize((430, 150), Image.LANCZOS)
    img.alpha_composite(logo, (70, 120))
    for i, t in enumerate(['Work', 'Services', 'About', 'Contact']):
        d.text((960 + i * 150, 168), t, font=F('Satoshi-Medium.ttf', 32), fill=WHITE)
    d.text((90, 380), 'Software, Websites', font=F('Satoshi-Black.ttf', 96), fill=WHITE)
    d.text((90, 495), '& Design — Jaipur', font=F('Satoshi-Black.ttf', 96), fill=WHITE)
    d.text((94, 640), 'Digital-first creative studio with in-house production.', font=F('Satoshi-Medium.ttf', 36), fill=GREY)
    d.rounded_rectangle([90, 730, 420, 820], 16, fill=VIOLET)
    center_text(d, 255, 752, 'Start a project', F('Satoshi-Bold.ttf', 36), WHITE)
    d.rounded_rectangle([450, 730, 740, 820], 16, outline=GREY, width=3)
    center_text(d, 595, 752, 'See our work', F('Satoshi-Bold.ttf', 36), WHITE)
    img.convert('RGB').save(os.path.join(OUT, '06-website-hero.png'))
    return img


# ---------- 7. Quotation header mock ----------
def quotation_mock():
    img = Image.new('RGBA', (1240, 1600), (255, 255, 255, 255))
    d = ImageDraw.Draw(img)
    logo = load('logo-full-color-1200.png').resize((470, 165), Image.LANCZOS)
    img.alpha_composite(logo, (70, 60))
    d.text((830, 90), 'QUOTATION', font=F('Satoshi-Black.ttf', 52), fill=INK)
    d.text((832, 160), 'No: CNB-Q-____', font=F('Satoshi-Medium.ttf', 32), fill=GREY)
    d.text((832, 205), 'Date: ____', font=F('Satoshi-Medium.ttf', 32), fill=GREY)
    d.rectangle([0, 280, 1240, 288], fill=VIOLET + (255,))
    d.text((70, 330), 'Client: ____________', font=F('Satoshi-Medium.ttf', 34), fill=INK)
    d.text((70, 390), 'Property / Project: ____________', font=F('Satoshi-Medium.ttf', 34), fill=INK)
    # table
    d.rectangle([70, 480, 1170, 560], fill=INK + (255,))
    for x, t in [(90, '#'), (170, 'Service'), (700, 'Qty'), (830, 'Rate'), (990, 'Amount')]:
        d.text((x, 500), t, font=F('Satoshi-Bold.ttf', 32), fill=WHITE)
    rows = ['Property Reel (1080×1920)', 'Presenter Reel', 'Progress Video (monthly)']
    for i, r in enumerate(rows):
        y = 580 + i * 90
        d.text((90, y), str(i + 1), font=F('Satoshi-Medium.ttf', 32), fill=INK)
        d.text((170, y), r, font=F('Satoshi-Medium.ttf', 32), fill=INK)
        d.text((700, y), '__', font=F('Satoshi-Medium.ttf', 32), fill=GREY)
        d.text((830, y), 'Rs ____', font=F('Satoshi-Medium.ttf', 32), fill=GREY)
        d.text((990, y), 'Rs ____', font=F('Satoshi-Medium.ttf', 32), fill=GREY)
        d.line([(70, y + 62), (1170, y + 62)], fill=(230, 231, 235, 255), width=2)
    d.text((830, 900), 'Total: Rs ____', font=F('Satoshi-Black.ttf', 40), fill=INK)
    d.text((70, 1010), 'Terms: payment terms founder-approved draft ke hisaab se.', font=F('Satoshi-Medium.ttf', 30), fill=GREY)
    d.text((70, 1060), 'RERA No. client se likhit me confirm hoga.', font=F('Satoshi-Medium.ttf', 30), fill=GREY)
    d.rectangle([0, 1570, 1240, 1600], fill=VIOLET + (255,))
    img.convert('RGB').save(os.path.join(OUT, '07-quotation-header.png'))
    return img


mocks = [reel_endcard(), instagram_mock(), whatsapp_mock(), homescreen_mock(),
         card_mock(), website_mock(), quotation_mock()]

# ---------- Overview board ----------
labels = ['01 · Reel End-Card', '02 · Instagram Profile', '03 · WhatsApp DP',
          '04 · App Icon (Home Screen)', '05 · Visiting Card', '06 · Website Hero',
          '07 · Quotation Header']
BW, BH = 2400, 3200
board = Image.new('RGBA', (BW, BH), DARK + (255,))
bd = ImageDraw.Draw(board)
bd.text((70, 50), 'CRAFT N BUILD — BRAND BOARD (DRAFT · APPROVAL PENDING)', font=F('Satoshi-Black.ttf', 56), fill=WHITE)
bd.text((72, 130), 'Final logo direction: N Ribbon Mark (V2-D2) · Dark premium · Violet/Purple + Lime', font=F('Satoshi-Medium.ttf', 34), fill=GREY)

# layout: 2 columns, dynamic row heights (no overlap)
colw = (BW - 210) // 2
thumbs = []
for m in mocks:
    t = m.copy()
    t.thumbnail((colw, 900), Image.LANCZOS)
    thumbs.append(t)
positions = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (1, 2), (0, 3)]
row_h = [0, 0, 0, 0]
for i, t in enumerate(thumbs):
    row_h[positions[i][1]] = max(row_h[positions[i][1]], t.height)
row_y = [220]
for r in range(3):
    row_y.append(row_y[-1] + row_h[r] + 160)
need_h = row_y[3] + row_h[3] + 140
if need_h > BH:
    newboard = Image.new('RGBA', (BW, need_h), DARK + (255,))
    newboard.alpha_composite(board, (0, 0))
    board = newboard
    bd = ImageDraw.Draw(board)
for i, t in enumerate(thumbs):
    c, r = positions[i]
    x = 70 + c * (colw + 70)
    y = row_y[r]
    bd.text((x, y), labels[i], font=F('Satoshi-Bold.ttf', 38), fill=WHITE)
    board.alpha_composite(t, (x, y + 60))

board.convert('RGB').save(os.path.join(OUT, '00-brand-board-overview.png'))
print('BOARD DONE:', sorted(os.listdir(OUT)))
