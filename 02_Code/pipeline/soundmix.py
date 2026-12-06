#!/usr/bin/env python3
"""soundmix.py — music ducking (sidechaincompress) + two-pass loudnorm to -14 LUFS / -1 dBTP.

Targets (EDITING_DOMAIN_MAP §11): integrated ≈ -14 LUFS, true peak ≤ -1 dBTP,
music 15-20 dB under voice while speaking (sidechain ducking).
Verification: ebur128 measured numbers reported — never guessed (B4).

Two modes:
  - With --music <file>: voice = video audio, music ducked under voice via sidechaincompress.
  - Without music: loudnorm-only pass on existing audio (ducking skipped, logged honestly).

Usage: soundmix.py <video> <output_video> [--music music.wav]
"""
import json, re, subprocess, sys, time
from pathlib import Path

TARGET_I, TARGET_TP, TARGET_LRA = -14.0, -1.0, 11.0

def measure_loudnorm(video: str, extra_filter: str = ""):
    """Pass 1: measure loudness stats (JSON in stderr)."""
    af = (extra_filter + "," if extra_filter else "") + \
         f"loudnorm=I={TARGET_I}:TP={TARGET_TP}:LRA={TARGET_LRA}:print_format=json"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", video, "-af", af, "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.search(r"\{\s*\"input_i\".*?\}", r.stderr, re.S)
    if not m:
        raise RuntimeError(f"loudnorm measurement parse failed: {r.stderr[-800:]}")
    return json.loads(m.group(0))

def measure_ebur128(video: str):
    """Verify final loudness with ebur128 (independent check)."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", video, "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True, text=True)
    # Last summary block
    tail = r.stderr[-3000:]
    def grab(pat):
        mm = re.findall(pat, tail)
        return float(mm[-1]) if mm else None
    return {
        "integrated_lufs": grab(r"I:\s*(-?[\d.]+)\s*LUFS"),
        "loudness_range_lu": grab(r"LRA:\s*([\d.]+)\s*LU"),
        "true_peak_dbtp": grab(r"Peak:\s*(-?[\d.]+)\s*dBFS"),
    }

def main():
    t0 = time.time()
    if len(sys.argv) < 3:
        print("Usage: soundmix.py <video> <output_video> [--music music.wav]", file=sys.stderr); sys.exit(2)
    video, out = sys.argv[1], Path(sys.argv[2])
    music = sys.argv[sys.argv.index("--music") + 1] if "--music" in sys.argv else None
    out.parent.mkdir(parents=True, exist_ok=True)

    ducking = "SKIPPED (no music provided)"
    work_video = video
    if music:
        # Duck music under voice: split voice -> sidechain; music compressed when voice present.
        # threshold/ratio tuned for ~15-20dB duck (UNTESTED-PRESET, verify by ear on pilot).
        ducked = out.parent / "_ducked.mp4"
        fc = ("[0:a]asplit=2[voice][sc];"
              "[1:a][sc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=300:level_sc=1[ducked];"
              "[voice][ducked]amix=inputs=2:duration=first:normalize=0[mix]")
        r = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-i", video, "-i", music,
                            "-filter_complex", fc, "-map", "0:v", "-map", "[mix]",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(ducked)],
                           capture_output=True, text=True)
        if r.returncode != 0:
            print(f"[soundmix] ducking FAILED:\n{r.stderr[-1500:]}", file=sys.stderr); sys.exit(1)
        work_video = str(ducked)
        ducking = "sidechaincompress (threshold=0.02 ratio=8 attack=20 release=300) — UNTESTED-PRESET"

    # Two-pass loudnorm
    stats = measure_loudnorm(work_video)
    print(f"[soundmix] pass1 measured: I={stats['input_i']} TP={stats['input_tp']} LRA={stats['input_lra']}")
    ln = (f"loudnorm=I={TARGET_I}:TP={TARGET_TP}:LRA={TARGET_LRA}"
          f":measured_I={stats['input_i']}:measured_TP={stats['input_tp']}"
          f":measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}"
          f":offset={stats['target_offset']}:linear=true")
    r = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-i", work_video,
                        "-af", ln, "-ar", "48000",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(out)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(f"[soundmix] loudnorm pass2 FAILED:\n{r.stderr[-1500:]}", file=sys.stderr); sys.exit(1)

    verify = measure_ebur128(str(out))
    meta = {"ducking": ducking, "loudnorm_target": {"I": TARGET_I, "TP": TARGET_TP, "LRA": TARGET_LRA},
            "pass1_measured": stats, "ebur128_verify": verify,
            "output": str(out), "elapsed_s": round(time.time() - t0, 3)}
    (out.parent / "soundmix_report.json").write_text(json.dumps(meta, indent=2))
    print(f"[soundmix] ebur128 verify: {verify} -> {out} ({meta['elapsed_s']}s)")

if __name__ == "__main__":
    main()
