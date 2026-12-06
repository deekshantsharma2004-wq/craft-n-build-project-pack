#!/usr/bin/env python3
"""autocut.py — silence/dead-air trim.

Primary: auto-editor binary (if on PATH).
Fallback: FFmpeg silencedetect -> keep non-silent segments -> concat trim.
Never crashes silently; never fakes a cut log.

Usage: autocut.py <video> <output_video> <cut_log_json>
"""
import json, re, shutil, subprocess, sys, time
from pathlib import Path

SILENCE_DB = "-40dB"
SILENCE_MIN_S = 0.4
PAD_S = 0.1  # keep a little breathing room around speech

def has_audio(video: str) -> bool:
    r = subprocess.run(["ffprobe", "-v", "quiet", "-select_streams", "a",
                        "-show_entries", "stream=codec_type", "-of", "csv=p=0", video],
                       capture_output=True, text=True)
    return "audio" in r.stdout

def duration_of(video: str) -> float:
    r = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
                        "-of", "csv=p=0", video], capture_output=True, text=True)
    return float(r.stdout.strip())

def detect_silence(video: str):
    cmd = ["ffmpeg", "-hide_banner", "-i", video,
           "-af", f"silencedetect=noise={SILENCE_DB}:d={SILENCE_MIN_S}",
           "-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    starts = [float(m) for m in re.findall(r"silence_start:\s*([\d.]+)", r.stderr)]
    ends = [float(m) for m in re.findall(r"silence_end:\s*([\d.]+)", r.stderr)]
    silences = []
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else None
        silences.append((s, e))
    return silences

def keep_segments(silences, dur):
    keeps, cursor = [], 0.0
    for s, e in silences:
        e = dur if e is None else e
        ks, ke = cursor, s
        if ke - ks > 0.05:
            keeps.append((max(0.0, ks - (PAD_S if ks > 0 else 0)), min(dur, ke + PAD_S)))
        cursor = e
    if dur - cursor > 0.05:
        keeps.append((max(0.0, cursor - PAD_S), dur))
    # merge overlaps from padding
    merged = []
    for k in keeps:
        if merged and k[0] <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], k[1]))
        else:
            merged.append(k)
    return [(round(a, 3), round(b, 3)) for a, b in merged]

def ffmpeg_trim(video, keeps, out_path):
    """Trim+concat via filter_complex (re-encode, frame-accurate)."""
    n = len(keeps)
    parts, labels = [], []
    for i, (s, e) in enumerate(keeps):
        parts.append(f"[0:v]trim=start={s}:end={e},setpts=PTS-STARTPTS[v{i}]")
        parts.append(f"[0:a]atrim=start={s}:end={e},asetpts=PTS-STARTPTS[a{i}]")
        labels.append(f"[v{i}][a{i}]")
    fc = ";".join(parts) + ";" + "".join(labels) + f"concat=n={n}:v=1:a=1[outv][outa]"
    cmd = ["ffmpeg", "-y", "-hide_banner", "-i", video, "-filter_complex", fc,
           "-map", "[outv]", "-map", "[outa]",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
           "-c:a", "aac", "-b:a", "192k", str(out_path)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"ffmpeg trim failed: {r.stderr[-1500:]}")

def main():
    t0 = time.time()
    if len(sys.argv) < 4:
        print("Usage: autocut.py <video> <output_video> <cut_log_json>", file=sys.stderr); sys.exit(2)
    video, out_video, log_path = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    out_video.parent.mkdir(parents=True, exist_ok=True)

    tool, fallback, keeps, silences = None, False, None, []
    # auto-editor ki khoj: PATH + is python ke venv bin (2026-11-27 fix —
    # pehle venv me hote hue bhi "not on PATH" fallback chalta tha)
    ae = shutil.which("auto-editor") or str(Path(sys.executable).parent / "auto-editor")
    if Path(ae).exists():
        tool = "auto-editor"
        r = subprocess.run([ae, video, "--output", str(out_video), "--no-open"],
                           capture_output=True, text=True)
        if r.returncode != 0:
            print(f"[autocut] auto-editor failed ({r.stderr[-300:]}). FALLBACK: FFmpeg.")
            tool, fallback = "FFmpeg silencedetect (fallback)", True
        else:
            keeps = "auto-editor internal (not enumerated)"
    else:
        print("[autocut] TOOL MISSING — auto-editor not on PATH. FALLBACK: FFmpeg silencedetect+trim.")
        tool, fallback = "FFmpeg silencedetect (fallback)", True

    if fallback:
        if not has_audio(video):
            print("[autocut] No audio stream — copying video through unchanged (logged, not faked).")
            subprocess.run(["ffmpeg", "-y", "-hide_banner", "-i", video, "-c", "copy", str(out_video)], check=True)
            keeps = []
        else:
            dur = duration_of(video)
            silences = detect_silence(video)
            keeps = keep_segments(silences, dur)
            print(f"[autocut] duration={dur:.3f}s silences={len(silences)} keeps={keeps}")
            if not keeps or (len(keeps) == 1 and keeps[0][0] == 0 and abs(keeps[0][1] - dur) < 0.05):
                print("[autocut] Nothing to trim — re-encoding copy.")
                subprocess.run(["ffmpeg", "-y", "-hide_banner", "-i", video,
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                                "-c:a", "aac", "-b:a", "192k", str(out_video)], check=True)
            else:
                ffmpeg_trim(video, keeps, out_video)

    in_dur = duration_of(video)
    out_dur = duration_of(str(out_video))
    log = {"tool": tool, "fallback_used": fallback,
           "silence_threshold": SILENCE_DB, "silence_min_s": SILENCE_MIN_S, "pad_s": PAD_S,
           "silences_detected": [[s, e] for s, e in silences],
           "kept_segments": keeps,
           "input_duration_s": round(in_dur, 3), "output_duration_s": round(out_dur, 3),
           "removed_s": round(in_dur - out_dur, 3),
           "output": str(out_video), "elapsed_s": round(time.time() - t0, 3)}
    log_path.write_text(json.dumps(log, indent=2))
    print(f"[autocut] {in_dur:.2f}s -> {out_dur:.2f}s (removed {log['removed_s']}s) tool={tool} -> {out_video} ({log['elapsed_s']}s)")

if __name__ == "__main__":
    main()
