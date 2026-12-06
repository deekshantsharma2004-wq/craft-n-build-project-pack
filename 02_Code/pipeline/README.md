# Real Media — Edit Pipeline v1

FFmpeg-first edit pipeline for Jaipur RE reels. Built 2026-11-27 (Track C).
Stack: Python stdlib + FFmpeg 8.1.2. Optional venv tools (PySceneDetect,
faster-whisper, auto-editor, librosa) used when present; every step degrades
gracefully to an FFmpeg fallback and LOGS it — never fakes a result.

## How to run

```bash
cd ~/workspace/re-agency-constitution/pipeline

# Full pipeline (uses ../venv/bin/python if present, else system python3)
# Shuru me preflight.py version check chalega (galat version = ruk jayega, F-03)
python3 run_pipeline.py <input_video> <work_dir> \
    [--transcript transcript.txt] [--music music.wav] [--preset day|interior|evening] \
    [--emphasis-words "95,lakh,3BHK"] [--palette A|B|C]

# Synthetic test (no downloads, FFmpeg-generated footage)
python3 make_test_footage.py test_output
python3 run_pipeline.py test_output/synthetic_rooms.mp4 work \
    --transcript test_output/sample_transcript.txt \
    --music test_output/synthetic_music.wav --preset day
```

Individual steps (each usable alone):
| Script | Job | Primary tool | Fallback |
|---|---|---|---|
| `ingest.py` | ffprobe probe + safe copy (original never overwritten) | ffprobe | — |
| `scenes.py` | Scene/cut detection | PySceneDetect | FFmpeg `select='gt(scene,0.4)'` |
| `autocut.py` | Silence/dead-air trim | auto-editor | FFmpeg `silencedetect` + trim/concat |
| `captions.py` | Word timings → ASS (Sumit style) → burn-in | faster-whisper small int8 | Transcript file, even timing (logged) |
| `grade.py` | Correction → grade presets (day/interior/evening) | FFmpeg eq/curves/colorbalance | — |
| `soundmix.py` | Music ducking + loudness −14 LUFS / −1 dBTP | FFmpeg sidechaincompress + loudnorm 2-pass | No-music mode = loudnorm only (logged) |
| `export.py` | 1080×1920 H.264 30fps ~10Mbps AAC 48kHz faststart | FFmpeg libx264 | — |
| `run_pipeline.py` | Orchestrator + `pipeline_report.md` + `run_report.json` (har step PASS/FALLBACK, F-12) | — | — |
| `preflight.py` | Version check — lockfile se match na ho to pipeline rukegi (F-03) | importlib.metadata | — |
| `beat_sync.py` | Music beats → cuts ko beat par snap (voice-led ±250ms, F-11) | librosa beat_track | — |
| `fast_finish.py` | Grade + caption burn + export EK pass me; `--proxy` 540p check render (F-01) | FFmpeg single filter graph | — |
| `masking_hook.py` | Text-behind-presenter, sirf 2–3s hook segment (F-04) | rembg u2net (Apache-2.0 only) | — |
| `qa_check.py` | QA watchdog: specs + loudness + bitrate (F-09) + run-report/fallback (F-12) + licence log | ffprobe/ffmpeg | — |
| `rebuild_venv.sh` | Venv ek command se wapas (lockfile se, F-10) | pip | — |

## Caption style (Sumit placement discipline)

Centred (alignment 2), small warm-white words + one huge brand-colour emphasis
word, word-by-word cumulative pop. Safe-zone margins for 1080×1920: sides 65px
(~6%), bottom MarginV 460 (~24%) — per EDITING_DOMAIN_MAP §12.
Emphasis = MARKED-ONLY (F-06 fix, 2026-11-27): transcript me *word* ya
--emphasis-words se mark kiya shabd hi bada hoga; purani last/longest
heuristic hata di gayi hai. Mark na ho to koi shabd bada nahi hoga.
Fonts (F-08 fix): Montserrat ExtraBold (base) + Anton (emphasis) — dono OFL,
~/.local/share/fonts/realmedia/ me installed, fc-list verified, licence files
assets/fonts/ me. Palette default A (Jaipur Heritage, PROPOSED — founder pick
baki): emphasis Deep Maroon #7A1F2B, base Warm White #F7F3EC. --palette B|C.

## Tested vs untested (honest)

TESTED (synthetic footage, 2026-11-27, see test_output/pipeline_report.md):
- Ingest probe + copy; PySceneDetect found 3/3 synthetic scenes at correct boundaries.
- Autocut FFmpeg fallback removed exactly the 2 planted silence gaps (3.6s of 20s).
- ASS generation + burn-in renders correctly (visually verified frames in test_output/).
- Two-pass loudnorm hit −14.0 LUFS measured by ebur128 (target −14).
- Export: 1080×1920 H.264 30fps AAC 48kHz (ffprobe-verified).

UNTESTED / known limits:
- Grade preset values are UNTESTED-PRESET starting points — not benchmarked on real footage.
- Hindi speech test (2026-11-27, Kokoro TTS SYNTHETIC awaaz): timing 2/3 clips
  par ±200ms ke andar, lekin critical words (बीएचके, पचानवे) GALAT aaye —
  benchmark FAIL (BENCHMARKS.md). Asal human speech ka test pilot par hoga;
  tab tak script-based captions (transcript path) zyada bharosemand hai.
- auto-editor: venv me hai; PATH me venv/bin ho tabhi primary chalega,
  warna FFmpeg fallback (run_report.json me FALLBACK saaf dikhega — F-12).
- Ducking sidechain values are UNTESTED-PRESET; verify by ear on pilot.
- Export bitrate ~5.2 Mbps synthetic par (qa_check ab FAIL deta hai — F-09);
  asal footage par pilot me naapna baki hai.
- CPU speed: ~234s total for a 20s clip (purana tareeka). fast_finish.py
  single-pass 26% tez, proxy 85% tez (naapa gaya, BENCHMARKS.md).
- Masking: masking_hook.py alag se hai (run_pipeline me auto nahi juda).
  3s segment: skip-1 = 295.8s, skip-2 = 180s (naapa gaya). Kinare par halka
  halo hai; motion flicker pilot par full-watch me check hoga.

## Rules baked in

- Originals never overwritten (ingest copies; refuses dest==source).
- Every number in reports is measured (ffprobe/ebur128), never guessed (B4).
- Missing tool = "TOOL MISSING — fallback used" in log, never silent, never faked.
- ₹0 only: no downloads of stock/music/fonts. Synthetic test media is FFmpeg-generated.
