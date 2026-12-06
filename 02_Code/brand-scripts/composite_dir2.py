#!/usr/bin/env python3
"""Composite wordmark + grain over Blender chrome frames -> MP4 + poster."""
import glob, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_pil as B
from PIL import Image, ImageDraw

ROOT = os.path.expanduser("~/workspace/craft-and-build/brand/v3-craft")
FPS = 6  # raw render fps; interpolated to 30 at encode

def encode_interp(frames_dir, out_mp4):
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
           "-i", os.path.join(frames_dir, "f%04d.png"),
           "-vf", "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
           "-movflags", "+faststart", out_mp4]
    subprocess.run(cmd, check=True)

def crush(img, gamma=1.35):
    import numpy as np
    arr = np.asarray(img).astype(np.float32) / 255.0
    arr = np.clip(arr ** gamma, 0, 1)
    return Image.fromarray((arr * 255).astype("uint8"))

def composite_sting(frames, outdir):
    os.makedirs(outdir, exist_ok=True)
    fdir = os.path.join(outdir, "frames"); os.makedirs(fdir, exist_ok=True)
    n = len(frames)
    poster = None
    for i, fp in enumerate(frames):
        t = i / FPS
        img = Image.open(fp).convert("RGB").resize((1080, 1920), Image.LANCZOS)
        img = crush(img)
        W, H = img.size
        d = ImageDraw.Draw(img)
        # wordmark letters rise under the N (N sits centre ~42% height)
        f_wm = B.font(B.FONT_BLACK, 92)
        word = "Craft N Build"
        tw = B.text_width(d, word, f_wm, tracking=2)
        x = (W - tw) / 2; base_y = H * 0.615
        for j, ch in enumerate(word):
            p = B.ease_out_back(B.seg(t, 1.5 + j * 0.045, 2.1 + j * 0.045))
            if p <= 0: continue
            dy = (1 - p) * 40
            col = B.VIOLET if (ch == "N" and j == 6) else B.PAPER
            a = B.clamp01(p)
            col = tuple(int(c * a + b * (1 - a)) for c, b in zip(col, B.DARK))
            d.text((x, base_y + dy), ch, font=f_wm, fill=col)
            x += d.textlength(ch, font=f_wm) + 2
        p = B.ease_out_cubic(B.seg(t, 2.2, 2.85))
        if p > 0:
            rw = 150 * p; cx = W / 2
            d.line([cx - rw / 2, H * 0.695, cx + rw / 2, H * 0.695], fill=B.LIME, width=5)
            f_desc = B.font(B.FONT_MED, 34)
            a = B.clamp01((p - 0.25) / 0.75)
            col = tuple(int(c * a + b * (1 - a)) for c, b in zip(B.GREY, B.DARK))
            B.text_tracked(d, (W / 2, H * 0.712), "SOFTWARE  ·  WEBSITES  ·  DESIGN", f_desc, col, tracking=6, anchor_left=False)
        img = B.vignette(img, 0.3)
        img = B.add_grain(img, seed=2000 + i, strength=6)
        img.save(os.path.join(fdir, f"f{i:04d}.png"))
        if i == n - 4: poster = img
    poster.save(os.path.join(outdir, "poster.png"))
    encode_interp(fdir, os.path.join(outdir, "logo-sting.mp4"))
    print("sting done", flush=True)

def composite_post(frames, outdir):
    os.makedirs(outdir, exist_ok=True)
    fdir = os.path.join(outdir, "frames_post"); os.makedirs(fdir, exist_ok=True)
    n = len(frames)
    poster = None
    for i, fp in enumerate(frames):
        t = i / FPS
        img = Image.open(fp).convert("RGB").resize((1080, 1350), Image.LANCZOS)
        img = crush(img)
        W, H = img.size
        d = ImageDraw.Draw(img)
        # dark band bottom for text legibility
        band = Image.new("RGB", (W, int(H * 0.42)), B.DARK)
        img.paste(band, (0, int(H * 0.58)))
        d = ImageDraw.Draw(img)
        p = B.ease_out_cubic(B.seg(t, 0.7, 1.4))
        if p > 0:
            f_k = B.font(B.FONT_BOLD, 34)
            col = tuple(int(c * p + b * (1 - p)) for c, b in zip(B.LIME, B.DARK))
            B.text_tracked(d, (84, int(H * 0.615)), "NEW PROJECT", f_k, col, tracking=8)
        f_h = B.font(B.FONT_BLACK, 150)
        y = int(H * 0.66)
        for j, ln in enumerate(["Property", "Reel"]):
            p = B.ease_out_back(B.seg(t, 0.9 + j * 0.22, 1.8 + j * 0.22))
            if p > 0:
                dy = (1 - p) * 60
                a = B.clamp01(p)
                col = tuple(int(c * a + b * (1 - a)) for c, b in zip(B.PAPER, B.DARK))
                d.text((80, y + dy), ln, font=f_h, fill=col)
            y += 172
        p = B.ease_out_cubic(B.seg(t, 2.3, 3.1))
        if p > 0:
            d.line([84, int(H * 0.915), 84 + 912 * p, int(H * 0.915)], fill=B.VIOLET, width=4)
            f_wm = B.font(B.FONT_BLACK, 52)
            a = B.clamp01((p - 0.3) / 0.7)
            col = tuple(int(c * a + b * (1 - a)) for c, b in zip(B.PAPER, B.DARK))
            B.text_tracked(d, (84, int(H * 0.93)), "Craft N Build", f_wm, col, tracking=1)
        img = B.vignette(img, 0.26)
        img = B.add_grain(img, seed=3000 + i, strength=6)
        img.save(os.path.join(fdir, f"f{i:04d}.png"))
        if i == n - 4: poster = img
    if poster is not None:
        poster.save(os.path.join(outdir, "poster_post.png"))
    encode_interp(fdir, os.path.join(outdir, "post-new-project.mp4"))
    print("post done", flush=True)

if __name__ == "__main__":
    outdir = os.path.join(ROOT, "dir2-blender-chrome")
    sting_frames = sorted(glob.glob(os.path.join(outdir, "raw_sting", "*.png")))
    post_frames = sorted(glob.glob(os.path.join(outdir, "raw_post", "*.png")))
    print("frames:", len(sting_frames), len(post_frames), flush=True)
    if sting_frames: composite_sting(sting_frames, outdir)
    if post_frames: composite_post(post_frames, outdir)
    print("COMPOSITE DONE")
