# Code Index — 02_Code (real files)

Is folder me 3 sub-folders hain: `pipeline/`, `brand-scripts/`, `skills/`. (GitHub pack me code real files me hai, zip nahi.) Venv, __pycache__ aur bade media files pack me NAHI hain. Dependencies: `pipeline/requirements-lock.txt` (69 packages locked) + `pipeline/rebuild_venv.sh`.

## pipeline/ — Video editing pipeline v1 (2026-11-27, synthetic footage par benchmark PASS)
- `run_pipeline.py` — poori pipeline chalane wala main script (ingest → scenes → autocut → captions → grade → soundmix → export → QA).
- `ingest.py` — raw clips ko andar lena, normalize karna.
- `scenes.py` — PySceneDetect se scene cuts pehchanna.
- `autocut.py` — auto-editor se silence/dead parts kaatna.
- `captions.py` — faster-whisper se captions; Hindi benchmark FAIL hua tha (critical words galat sune), isliye pilot par script-based captions + forced alignment ka plan hai.
- `grade.py` — colour grade presets (asal footage par UNTESTED-PRESET).
- `soundmix.py` — loudness −14 LUFS (ffmpeg-normalize), beat-sync.
- `export.py` — final export (1080×1920, 30fps).
- `qa_check.py` — Watchdog QA: specs PASS/FAIL dono taraf test se prove.
- `beat_sync.py`, `fast_finish.py`, `masking_hook.py` (masking v2 ka hook, v1 me integrated nahi), `make_test_footage.py` (synthetic test footage banana), `preflight.py` (run se pehle checks).
- `README.md` — pipeline ki apni documentation.

## brand-scripts/ — Brand/visuals banane wale scripts
- `futuristic_build.py` — Futuristic directions (REJECTED) ke stings/posts banane wala script.
- `blender_chrome.py`, `blender_chrome2.py` — V3 Direction 2 ka asli Blender 3D chrome N.
- `build_pil.py`, `composite_dir2.py` — V3 poster/post compositing (PIL).
- `build_board.py`, `build_sting.py`, `build_final.js`, `sting_assets.js`, `package.json` — N Ribbon brand board + sting (REJECTED draft) ke scripts (SVGO/resvg/opentype.js use hue).
- `build_v2.py` — Logo V2 directions banane wala script.
- `build_logos.py` — Logo V1 directions ka builder.

## skills/ — 7 dedicated RE skills (SKILL.md text)
- `re_shooting_guide.md` — property shoot kaise karein.
- `re_edit_pipeline.md` — edit pipeline ka tareeka.
- `re_caption_style.md` — caption style rules.
- `re_colour_look.md` — colour look/grade rules.
- `re_sound_mix.md` — sound mix rules.
- `re_reference_decode.md` — reference reel ko decode karke seekhna.
- `re_qa_gate.md` — QA gate checklist.

**Sach:** Ye code asal client footage par abhi proven nahi hai — sirf synthetic test par benchmark PASS hai. Real pilot founder ke clips par ruka hai.
