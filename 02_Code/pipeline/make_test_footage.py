#!/usr/bin/env python3
"""make_test_footage.py — synthetic test footage (FFmpeg only, NO downloads).

Simulates 3 "rooms" (different colours/patterns, 1080x1920, 30fps, ~20s total)
+ audio: tone bursts with silence gaps (to test autocut) + a quiet "music" tone.
Speech is NOT synthesised — captions test uses transcript fallback (honest).

Rooms:
  Room 1 (0-7s):   testsrc2 pattern (moving, colourful)
  Room 2 (7-14s):  gradients (smooth colour) — different scene
  Room 3 (14-20s): smptebars-ish colour bars via testsrc + hue shift
Audio: 440Hz bursts 0-3s, silence 3-5s, 660Hz 5-9s, silence 9-11s, 550Hz 11-20s
Music (separate file): soft 220Hz sine at low volume for ducking test.

Usage: make_test_footage.py <output_dir>
"""
import subprocess, sys
from pathlib import Path

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-2000:], file=sys.stderr); sys.exit(1)

def main():
    out_dir = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    video = out_dir / "synthetic_rooms.mp4"
    music = out_dir / "synthetic_music.wav"

    # Video: 3 segments concat. Each 1080x1920 30fps.
    # Room1 testsrc2 7s, Room2 gradients 7s, Room3 testsrc+hue 6s = 20s
    fc = ("[0:v]trim=0:7,setpts=PTS-STARTPTS[v0];"
          "[1:v]trim=0:7,setpts=PTS-STARTPTS[v1];"
          "[2:v]trim=0:6,setpts=PTS-STARTPTS,hue=h=90[v2];"
          "[v0][v1][v2]concat=n=3:v=1:a=0[outv]")
    run(["ffmpeg", "-y", "-hide_banner",
         "-f", "lavfi", "-i", "testsrc2=size=1080x1920:rate=30",
         "-f", "lavfi", "-i", "gradients=size=1080x1920:rate=30:speed=0.02",
         "-f", "lavfi", "-i", "testsrc=size=1080x1920:rate=30",
         "-filter_complex", fc, "-map", "[outv]",
         "-t", "20", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-pix_fmt", "yuv420p", str(out_dir / "_video_only.mp4")])

    # Audio: tone bursts + silence gaps (20s, 48kHz stereo)
    # 440Hz 0-3, silence 3-5, 660Hz 5-9, silence 9-11, 550Hz 11-20
    af = ("[0:a]atrim=0:3,asetpts=PTS-STARTPTS[a0];"
          "[1:a]atrim=0:2,asetpts=PTS-STARTPTS[a1];"
          "[2:a]atrim=0:4,asetpts=PTS-STARTPTS[a2];"
          "[1:a]atrim=0:2,asetpts=PTS-STARTPTS[a3];"
          "[3:a]atrim=0:9,asetpts=PTS-STARTPTS[a4];"
          "[a0][a1][a2][a3][a4]concat=n=5:v=0:a=1[outa]")
    run(["ffmpeg", "-y", "-hide_banner",
         "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000",
         "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-f", "lavfi", "-i", "sine=frequency=660:sample_rate=48000",
         "-f", "lavfi", "-i", "sine=frequency=550:sample_rate=48000",
         "-filter_complex", af, "-map", "[outa]", "-t", "20",
         "-c:a", "aac", "-b:a", "192k", str(out_dir / "_audio_only.m4a")])

    run(["ffmpeg", "-y", "-hide_banner",
         "-i", str(out_dir / "_video_only.mp4"), "-i", str(out_dir / "_audio_only.m4a"),
         "-c", "copy", "-shortest", str(video)])
    (out_dir / "_video_only.mp4").unlink(missing_ok=True)
    (out_dir / "_audio_only.m4a").unlink(missing_ok=True)

    # Music: quiet 220Hz sine, 20s (for ducking test)
    run(["ffmpeg", "-y", "-hide_banner", "-f", "lavfi",
         "-i", "sine=frequency=220:sample_rate=48000", "-t", "20",
         "-af", "volume=0.15", str(music)])

    # Sample transcript for caption fallback test (Hindi/English mix, RE-style)
    (out_dir / "sample_transcript.txt").write_text(
        "Ye hai Jaipur ka sabse bada 3 BHK flat Vaishali Nagar me sirf 95 lakh me")

    print(f"[test-footage] video -> {video}")
    print(f"[test-footage] music -> {music}")
    print(f"[test-footage] transcript -> {out_dir/'sample_transcript.txt'}")

if __name__ == "__main__":
    main()
