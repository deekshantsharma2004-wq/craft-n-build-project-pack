#!/usr/bin/env python3
"""export.py — final delivery encode (EDITING_DOMAIN_MAP §13).

1080x1920 (9:16), H.264, 30fps, ~10 Mbps, AAC 48kHz, faststart.
Scale: centre-crop to 9:16 then scale — NO distortion (no stretching).
Usage: export.py <video> <output_video>
"""
import json, subprocess, sys, time
from pathlib import Path

def main():
    t0 = time.time()
    if len(sys.argv) < 3:
        print("Usage: export.py <video> <output_video>", file=sys.stderr); sys.exit(2)
    video, out = sys.argv[1], Path(sys.argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)

    # Centre crop to 9:16: crop width/height to target AR, then scale to 1080x1920.
    vf = ("crop='min(iw,ih*9/16)':'min(ih,iw*16/9)',"
          "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p")
    r = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-i", video, "-vf", vf,
                        "-c:v", "libx264", "-profile:v", "high", "-level", "4.1",
                        "-b:v", "10M", "-maxrate", "12M", "-bufsize", "20M",
                        "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                        "-movflags", "+faststart", str(out)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(f"[export] FAILED:\n{r.stderr[-1500:]}", file=sys.stderr); sys.exit(1)

    pr = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json",
                         "-show_format", "-show_streams", str(out)], capture_output=True, text=True)
    info = json.loads(pr.stdout)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), {})
    meta = {"spec": "1080x1920 H.264 30fps ~10Mbps AAC 48kHz faststart (DOMAIN_MAP §13)",
            "measured": {"width": v.get("width"), "height": v.get("height"),
                         "codec": v.get("codec_name"), "fps": v.get("avg_frame_rate"),
                         "duration_s": info["format"].get("duration"),
                         "bitrate_bps": info["format"].get("bit_rate"),
                         "size_bytes": out.stat().st_size,
                         "audio_codec": a.get("codec_name"), "audio_rate": a.get("sample_rate")},
            "output": str(out), "elapsed_s": round(time.time() - t0, 3)}
    (out.parent / "export_report.json").write_text(json.dumps(meta, indent=2))
    print(f"[export] {meta['measured']} -> {out} ({meta['elapsed_s']}s)")

if __name__ == "__main__":
    main()
