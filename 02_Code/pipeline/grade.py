#!/usr/bin/env python3
"""grade.py — colour correction -> grade presets (FFmpeg eq/curves/colorbalance).

Rule (EDITING_DOMAIN_MAP §10): correction FIRST (shots ko "sahi" karo), then grade ("feel" do).
All values below are UNTESTED-PRESET v1 starting points — NOT benchmarked on real footage yet.
They will be tuned on the real pilot. Nothing here claims a proven look.

Usage: grade.py <video> <output_video> [--preset day|interior|evening]
"""
import json, subprocess, sys, time
from pathlib import Path

# Correction (applied first, mild normalize-ish): slight contrast + saturation lift, no clipping push.
CORRECTION = "eq=contrast=1.04:saturation=1.05:brightness=0.0"

PRESETS = {
    # Day exterior: mild punch — sky/grass alive but NOT cartoon (skin-tone safe).
    "day": "eq=saturation=1.12:contrast=1.06",
    # Interior: lift shadows slightly + gentle warm-neutral balance (walls stay white-ish).
    "interior": "eq=brightness=0.03:contrast=1.03,colorbalance=rs=0.04:gs=0.01:bs=-0.03:rm=0.03:gm=0.0:bm=-0.02",
    # Evening: warm curves — golden feel, shadows slightly deepened.
    "evening": "curves=r='0/0 0.5/0.56 1/1':g='0/0 0.5/0.51 1/0.98':b='0/0.02 0.5/0.45 1/0.92',eq=saturation=1.08",
}

def main():
    t0 = time.time()
    if len(sys.argv) < 3:
        print("Usage: grade.py <video> <output_video> [--preset day|interior|evening]", file=sys.stderr); sys.exit(2)
    video, out = sys.argv[1], Path(sys.argv[2])
    preset = "day"
    if "--preset" in sys.argv:
        preset = sys.argv[sys.argv.index("--preset") + 1]
    if preset not in PRESETS:
        print(f"ERROR: unknown preset '{preset}'. Choose: {list(PRESETS)}", file=sys.stderr); sys.exit(2)

    vf = f"{CORRECTION},{PRESETS[preset]}"
    out.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-i", video, "-vf", vf,
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                        "-c:a", "copy", str(out)], capture_output=True, text=True)
    if r.returncode != 0:
        print(f"[grade] FAILED:\n{r.stderr[-1500:]}", file=sys.stderr); sys.exit(1)

    meta = {"preset": preset, "status": "UNTESTED-PRESET (v1 values, not benchmarked on real footage)",
            "correction_filter": CORRECTION, "grade_filter": PRESETS[preset],
            "full_filter_chain": vf, "output": str(out), "elapsed_s": round(time.time() - t0, 3)}
    (out.parent / "grade_report.json").write_text(json.dumps(meta, indent=2))
    print(f"[grade] preset={preset} (UNTESTED-PRESET) -> {out} ({meta['elapsed_s']}s)")

if __name__ == "__main__":
    main()
