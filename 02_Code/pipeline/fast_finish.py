#!/usr/bin/env python3
"""fast_finish.py — grade + caption burn + export EK HI FFmpeg pass me (F-01 fix).

Purana tareeka: grade.py (encode) -> captions burn (encode) -> export.py (encode)
= 3 baar encode. Naya: ek hi filter graph, ek hi encode.
Loudnorm: single-pass filter (soundmix.py ka 2-pass proven tareeka final
delivery ke liye behtar hai — ye fast path proxy/check ke liye hai; final
render me soundmix 2-pass hi chalega, ye baat report me saaf likhi hai).

--proxy: 540x960, CRF 28, ultrafast — pehle proxy par poori reel check karo,
pass ho tab final. Galat final render dobara karne ka wastage khatm.

Usage: fast_finish.py <video> <captions.ass> <output> [--preset day|interior|evening] [--proxy]
"""
import json, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from grade import CORRECTION, PRESETS  # wahi UNTESTED-PRESET values, ek hi jagah


def main():
    t0 = time.time()
    if len(sys.argv) < 4:
        print("Usage: fast_finish.py <video> <captions.ass> <output> [--preset day] [--proxy]",
              file=sys.stderr)
        sys.exit(2)
    video, ass, out = sys.argv[1], Path(sys.argv[2]).resolve(), Path(sys.argv[3])
    preset = sys.argv[sys.argv.index("--preset") + 1] if "--preset" in sys.argv else "day"
    proxy = "--proxy" in sys.argv
    if preset not in PRESETS:
        print(f"ERROR: unknown preset '{preset}'", file=sys.stderr); sys.exit(2)
    out.parent.mkdir(parents=True, exist_ok=True)

    w, h = (540, 960) if proxy else (1080, 1920)
    # Ek hi filter graph: grade -> captions -> crop/scale -> fps/format
    vf = (f"{CORRECTION},{PRESETS[preset]},"
          f"ass={ass.name},"
          f"crop='min(iw,ih*9/16)':'min(ih,iw*16/9)',"
          f"scale={w}:{h}:flags=lanczos,fps=30,format=yuv420p")
    if proxy:
        enc = ["-c:v", "libx264", "-preset", "ultrafast", "-crf", "28"]
    else:
        enc = ["-c:v", "libx264", "-profile:v", "high", "-level", "4.1",
               "-b:v", "10M", "-maxrate", "12M", "-bufsize", "20M"]
    cmd = ["ffmpeg", "-y", "-hide_banner", "-i", str(Path(video).resolve()),
           "-vf", vf, *enc, "-r", "30",
           "-af", "loudnorm=I=-14:TP=-1:LRA=11",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-movflags", "+faststart", str(out.resolve())]
    # ass filter ko relative naam chahiye — ass wali folder se chalao
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=str(ass.parent))
    if r.returncode != 0:
        print(f"[fast_finish] FAILED:\n{r.stderr[-2000:]}", file=sys.stderr); sys.exit(1)

    pr = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json",
                         "-show_format", "-show_streams", str(out)],
                        capture_output=True, text=True)
    info = json.loads(pr.stdout)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), {})
    meta = {"mode": "proxy" if proxy else "final", "preset": preset,
            "single_pass": True,
            "measured": {"width": v.get("width"), "height": v.get("height"),
                         "codec": v.get("codec_name"),
                         "duration_s": info["format"].get("duration"),
                         "bitrate_bps": info["format"].get("bit_rate"),
                         "size_bytes": out.stat().st_size},
            "note": "loudnorm single-pass hai; final delivery me soundmix 2-pass proven tareeka chalega",
            "output": str(out), "elapsed_s": round(time.time() - t0, 3)}
    (out.parent / ("fast_finish_proxy_report.json" if proxy else "fast_finish_report.json")
     ).write_text(json.dumps(meta, indent=2))
    print(f"[fast_finish] mode={meta['mode']} preset={preset} {meta['measured']} "
          f"-> {out} ({meta['elapsed_s']}s)")


if __name__ == "__main__":
    main()
