#!/usr/bin/env python3
"""beat_sync.py — music beats nikaalo, cut points ko beat par rakho (F-11 fix).

librosa beat_track se beats (seconds me) milte hain. Cut points (scene cuts
ya autocut keeps ke starts) ko sabse kareeb wale beat par snap kiya jata hai —
LEKIN voice-led rule: shabd pehle, beat dusra. Cut sirf tab hilega jab beat
cut se ±MAX_SHIFT_S ke andar ho; warna cut wahi rahega (shabd nahi katega).

Usage:
  beat_sync.py <music_file> <cuts_json> <out_json>
  cuts_json: {"cuts": [t1, t2, ...]}  (seconds)
Output JSON: beats, snapped cuts, har cut ka offset (ms) — naapa gaya, andaaz nahi.
"""
import json, sys
from pathlib import Path

MAX_SHIFT_S = 0.25  # isse zyada cut nahi hilega (voice-led rule)


def detect_beats(music: str):
    import librosa
    y, sr = librosa.load(music, sr=None, mono=True)
    tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr)
    beats = librosa.frames_to_time(beat_frames, sr=sr).tolist()
    # librosa 1.x me tempo array aa sakta hai
    try:
        tempo_f = float(tempo[0]) if hasattr(tempo, "__len__") else float(tempo)
    except Exception:
        tempo_f = float(tempo)
    return tempo_f, [round(b, 3) for b in beats]


def snap_cuts(cuts, beats, max_shift=MAX_SHIFT_S):
    snapped, offsets = [], []
    for c in cuts:
        if not beats:
            snapped.append(c); offsets.append(0.0); continue
        nearest = min(beats, key=lambda b: abs(b - c))
        if abs(nearest - c) <= max_shift:
            snapped.append(round(nearest, 3))
            offsets.append(round(abs(nearest - c) * 1000, 1))
        else:
            snapped.append(c)
            offsets.append(0.0)  # nahi hila — voice-led rule
    return snapped, offsets


def main():
    if len(sys.argv) < 4:
        print("Usage: beat_sync.py <music_file> <cuts_json> <out_json>", file=sys.stderr)
        sys.exit(2)
    music, cuts_path, out_path = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    cuts = json.loads(cuts_path.read_text()).get("cuts", [])
    tempo, beats = detect_beats(music)
    snapped, offsets = snap_cuts(cuts, beats)
    moved = [o for o in offsets if o > 0]
    result = {
        "music": music, "tempo_bpm": round(tempo, 1), "beat_count": len(beats),
        "beats_s": beats,
        "cuts_in": cuts, "cuts_snapped": snapped, "offsets_ms": offsets,
        "max_shift_s": MAX_SHIFT_S,
        "moved_count": len(moved),
        "max_offset_ms": max(offsets) if offsets else 0,
        "note": "voice-led: cut sirf ±250ms ke andar wale beat par hilta hai (F-11 fix)",
    }
    out_path.write_text(json.dumps(result, indent=2))
    print(f"[beat_sync] tempo={result['tempo_bpm']} BPM beats={len(beats)} "
          f"cuts={len(cuts)} moved={len(moved)} max_offset={result['max_offset_ms']}ms -> {out_path}")


if __name__ == "__main__":
    main()
