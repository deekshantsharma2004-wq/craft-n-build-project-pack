#!/usr/bin/env python3
"""ingest.py — probe input with ffprobe, copy to work dir (never overwrite original).

Real Media Edit Pipeline v1. Stdlib + ffprobe only.
Usage: ingest.py <input_video> <work_dir>
Writes: <work_dir>/ingest_report.json, <work_dir>/input.<ext> (copy)
"""
import json, shutil, subprocess, sys, time
from pathlib import Path

def probe(path: str) -> dict:
    cmd = ["ffprobe", "-v", "quiet", "-print_format", "json",
           "-show_format", "-show_streams", path]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"ffprobe failed: {r.stderr.strip()}")
    return json.loads(r.stdout)

def main():
    t0 = time.time()
    if len(sys.argv) < 3:
        print("Usage: ingest.py <input_video> <work_dir>", file=sys.stderr); sys.exit(2)
    src = Path(sys.argv[1]).resolve()
    work = Path(sys.argv[2]).resolve()
    work.mkdir(parents=True, exist_ok=True)
    if not src.exists():
        print(f"ERROR: input not found: {src}", file=sys.stderr); sys.exit(1)

    info = probe(str(src))
    fmt = info.get("format", {})
    streams = info.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), {})
    a = next((s for s in streams if s.get("codec_type") == "audio"), {})

    # fps from avg_frame_rate "30/1"
    fps = None
    afr = v.get("avg_frame_rate", "0/1")
    try:
        num, den = afr.split("/"); fps = round(int(num)/int(den), 3) if int(den) else None
    except Exception:
        fps = None

    report = {
        "source_path": str(src),
        "source_size_bytes": src.stat().st_size,
        "duration_s": float(fmt.get("duration", 0)) if fmt.get("duration") else None,
        "bitrate_bps": int(fmt.get("bit_rate", 0)) if fmt.get("bit_rate") else None,
        "video": {
            "codec": v.get("codec_name"), "width": v.get("width"), "height": v.get("height"),
            "fps": fps, "pix_fmt": v.get("pix_fmt"), "r_frame_rate": v.get("r_frame_rate"),
        },
        "audio": {
            "codec": a.get("codec_name"), "sample_rate": a.get("sample_rate"),
            "channels": a.get("channels"), "channel_layout": a.get("channel_layout"),
        } if a else None,
        "has_audio": bool(a),
        "tool": "ffprobe (CONFIRMED present)",
        "fallback_used": False,
        "elapsed_s": None,
    }

    # Copy — never overwrite original; refuse if dest == source
    dest = work / f"input{src.suffix.lower() or '.mp4'}"
    if dest.resolve() == src:
        print("ERROR: work dir copy would overwrite original — refusing.", file=sys.stderr); sys.exit(1)
    shutil.copy2(src, dest)
    report["work_copy"] = str(dest)
    report["elapsed_s"] = round(time.time() - t0, 3)

    out = work / "ingest_report.json"
    out.write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    print(f"[ingest] report -> {out} | copy -> {dest} | {report['elapsed_s']}s")

if __name__ == "__main__":
    main()
