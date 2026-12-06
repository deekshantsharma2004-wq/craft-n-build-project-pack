#!/usr/bin/env python3
"""masking_hook.py — text-behind-presenter, sirf chhote hook segment ke liye (F-04).

rembg (u2net ONLY — Apache-2.0 weights; isnet/birefnet DIS5K wajah se
client-use REJECT, bria REJECT) se presenter ka mask banao, text ko presenter
ke peeche rakho. CPU par ~5.3s/frame naapa gaya tha — isliye sirf 2-3s
segment. --frame-skip 2 = har dusra frame process, beech wala pichhle mask
se (samay aadha, kinare par halka flicker ho sakta hai — khud dekh kar check).

Usage: masking_hook.py <video> <start_s> <duration_s> <text> <out_video> [--frame-skip 1|2]
Output: out_video (1080x1920 crop/scale) + masking_report.json (samay naapa gaya).
"""
import json, subprocess, sys, time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


def main():
    t0 = time.time()
    if len(sys.argv) < 6:
        print("Usage: masking_hook.py <video> <start_s> <duration_s> <text> <out> [--frame-skip 1|2]",
              file=sys.stderr)
        sys.exit(2)
    video, start, dur, text, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], Path(sys.argv[5])
    skip = int(sys.argv[sys.argv.index("--frame-skip") + 1]) if "--frame-skip" in sys.argv else 1
    # /tmp chhota hai (PNG frames bhar dete hain) — work dir workspace me rakho
    work = Path(__file__).resolve().parent / "work" / "masking_hook"
    work.mkdir(parents=True, exist_ok=True)
    for old in work.glob("*.png"):
        old.unlink()
    out.parent.mkdir(parents=True, exist_ok=True)

    # 1) Segment ke frames nikaalo (1080x1920 crop/scale ke saath)
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-ss", str(start), "-i", video,
                    "-t", str(dur),
                    "-vf", "crop='min(iw,ih*9/16)':'min(ih,iw*16/9)',scale=1080:1920,fps=30",
                    str(work / "f_%04d.png")], check=True, capture_output=True)
    frames = sorted(work.glob("f_*.png"))
    if not frames:
        print("[masking] ERROR: frames nahi nikle", file=sys.stderr); sys.exit(1)
    print(f"[masking] {len(frames)} frames, frame-skip={skip}")

    # 2) rembg session (u2net only)
    from rembg import new_session, remove
    session = new_session("u2net")

    font_path = "/home/hatch/.local/share/fonts/realmedia/Anton-Regular.ttf"
    font = ImageFont.truetype(font_path, 190)

    last_mask = None
    processed = 0
    t_mask = time.time()
    for i, fp in enumerate(frames):
        img = Image.open(fp).convert("RGB")
        if i % skip == 0 or last_mask is None:
            cut = remove(img, session=session)  # RGBA, presenter foreground
            last_mask = cut.split()[3]  # alpha = presenter mask
            processed += 1
        # Text layer: beech-upar, presenter ke PEECHE
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        tw = d.textlength(text, font=font)
        d.text(((img.width - tw) / 2, img.height * 0.30), text, font=font,
               fill=(247, 243, 236, 255), stroke_width=6, stroke_fill=(26, 26, 30, 255))
        # Composite: frame -> text -> presenter (mask se)
        base = img.convert("RGBA")
        base.alpha_composite(layer)
        presenter = Image.new("RGBA", img.size, (0, 0, 0, 0))
        presenter.paste(img, (0, 0), last_mask)
        base.alpha_composite(presenter)
        base.convert("RGB").save(work / f"o_{i:04d}.png")
    mask_time = time.time() - t_mask

    # 3) Frames ko video banao (audio: segment ka asal audio)
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-framerate", "30",
                    "-i", str(work / "o_%04d.png"),
                    "-ss", str(start), "-i", video, "-t", str(dur),
                    "-map", "0:v", "-map", "1:a?",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", str(out)],
                   check=True, capture_output=True)

    meta = {"video": video, "start_s": start, "duration_s": dur, "text": text,
            "frames_total": len(frames), "frames_processed": processed,
            "frame_skip": skip, "model": "u2net (Apache-2.0 weights only)",
            "mask_time_s": round(mask_time, 1),
            "per_processed_frame_s": round(mask_time / max(processed, 1), 2),
            "total_s": round(time.time() - t0, 1), "output": str(out),
            "note": "flicker/kinare khud frames dekh kar check karne hain (U20) — report me likho"}
    (out.parent / "masking_report.json").write_text(json.dumps(meta, indent=2))
    print(f"[masking] {meta['frames_total']} frames, processed={processed}, "
          f"mask_time={meta['mask_time_s']}s ({meta['per_processed_frame_s']}s/frame), "
          f"total={meta['total_s']}s -> {out}")


if __name__ == "__main__":
    main()
