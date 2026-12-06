#!/usr/bin/env python3
"""scenes.py — scene/cut detection.

Primary: PySceneDetect (if importable in venv/system python).
Fallback: FFmpeg scene filter select='gt(scene,0.4)' + showinfo parse.
Degrades gracefully: logs TOOL MISSING and uses fallback; never fakes results.

Usage: scenes.py <video> <output_json> [--threshold 0.4]
"""
import json, re, subprocess, sys, time
from pathlib import Path

def try_scenedetect(video: str, threshold: float):
    """Returns (scenes_list, None) on success or (None, error_str)."""
    try:
        from scenedetect import open_video, SceneManager
        from scenedetect.detectors import ContentDetector
    except Exception as e:
        return None, f"import failed: {e}"
    try:
        vid = open_video(video)
        sm = SceneManager()
        sm.add_detector(ContentDetector(threshold=threshold * 100 if threshold < 1 else threshold))
        sm.detect_scenes(vid)
        scenes = sm.get_scene_list()
        out = []
        for i, (s, e) in enumerate(scenes):
            out.append({"index": i, "start_s": round(s.get_seconds(), 3),
                        "end_s": round(e.get_seconds(), 3),
                        "duration_s": round(e.get_seconds() - s.get_seconds(), 3)})
        return out, None
    except Exception as e:
        return None, f"scenedetect run failed: {e}"

def ffmpeg_fallback(video: str, threshold: float):
    """Use ffmpeg scene-select + showinfo to find cut timestamps."""
    cmd = ["ffmpeg", "-hide_banner", "-i", video,
           "-vf", f"select='gt(scene,{threshold})',showinfo",
           "-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    stderr = r.stderr
    # showinfo lines contain pts_time
    times = [float(m) for m in re.findall(r"pts_time:\s*([\d.]+)", stderr)]
    # duration via ffprobe
    pr = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
                         "-of", "csv=p=0", video], capture_output=True, text=True)
    try:
        dur = float(pr.stdout.strip())
    except Exception:
        dur = None
    bounds = [0.0] + sorted(set(round(t, 3) for t in times)) + ([round(dur, 3)] if dur else [])
    scenes = []
    for i in range(len(bounds) - 1):
        scenes.append({"index": i, "start_s": bounds[i], "end_s": bounds[i+1],
                       "duration_s": round(bounds[i+1] - bounds[i], 3)})
    if not scenes and dur:
        scenes = [{"index": 0, "start_s": 0.0, "end_s": round(dur, 3), "duration_s": round(dur, 3)}]
    return scenes, stderr[-2000:]

def main():
    t0 = time.time()
    if len(sys.argv) < 3:
        print("Usage: scenes.py <video> <output_json> [--threshold 0.4]", file=sys.stderr); sys.exit(2)
    video, out_path = sys.argv[1], Path(sys.argv[2])
    threshold = 0.4
    if "--threshold" in sys.argv:
        threshold = float(sys.argv[sys.argv.index("--threshold") + 1])

    scenes, err = try_scenedetect(video, threshold)
    tool, fallback = "PySceneDetect", False
    if scenes is None:
        print(f"[scenes] TOOL MISSING — PySceneDetect unavailable ({err}). FALLBACK: FFmpeg scene filter.")
        scenes, _dbg = ffmpeg_fallback(video, threshold)
        tool, fallback = "FFmpeg scene filter (fallback)", True

    result = {"tool": tool, "fallback_used": fallback, "threshold": threshold,
              "scene_count": len(scenes), "scenes": scenes,
              "elapsed_s": round(time.time() - t0, 3)}
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2))
    print(f"[scenes] tool={tool} fallback={fallback} scenes={len(scenes)} -> {out_path} ({result['elapsed_s']}s)")
    for s in scenes:
        print(f"  scene {s['index']}: {s['start_s']}s -> {s['end_s']}s ({s['duration_s']}s)")

if __name__ == "__main__":
    main()
