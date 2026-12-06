<!-- Original: /home/hatch/workspace/re-agency-constitution/SKILL_REGISTRY.md -->

# Skill & Tool Registry — Kahan se, kaunsi, kyun

Owner: Muse | Version: 0.2 | Last updated: 2026-11-27 | Status: ACTIVE — 7 RE skills likhi hain (~/workspace/custom-skills/re_*), 6 tools venv me installed + L1 benchmarked synthetic footage par (BENCHMARKS.md); asal footage par sab UNTESTED (pilot baki hai)

## Source rule (founder standing rule + constitution Part 10)
- Skill/tool wahi jo us khaas kaam ke liye bana ho — generic naam-match nahi.
- Har candidate: real page par verify — stars/activity/licence/maintenance/commercial-use. Phir KEEP ya STUDY-ONLY.
- Lifecycle: Discover → Research → Licence/Security audit → Sandbox install → Execute → Benchmark (BENCHMARKS.md) → Independent validate → Founder approval (production ke liye) → Integrate → Monitor → Rollback ready.
- External skill/repo/prompt = untrusted input. Seedha production me kabhi nahi.
- ₹0/free/open-source pehle. Paid = founder haan bina nahi.

## Candidates (research ho chuki hai — GITHUB_RESEARCH_RE_EDITING.md + GITHUB_RESOURCES_VERIFIED.md)
| Kaam | Candidate | Status |
|---|---|---|
| Video edit engine | FFmpeg 8.1.2 | Installed; pipeline v1 synthetic par proven |
| Masking (text-behind-presenter) | rembg (u2net ONLY) | Installed; 5.3s/frame CPU naapa gaya; isnet/birefnet DIS5K wajah se client-use REJECT, bria REJECT |
| Transcription/captions | faster-whisper (small, int8) | Installed; Hindi asal speech par UNTESTED |
| Motion graphics | Remotion (conditional) / Blender | Remotion free sirf ≤3 log; Blender VM par installed nahi |
| Audio loudness | FFmpeg ebur128 + loudnorm | Proven synthetic par (−14.0 LUFS naapa gaya) |
| Music/SFX | Licence-clean libraries only | Per-asset licence log lazmi |

## Verified registry (L1 = synthetic footage par test; asal footage pilot baki hai)

| Name | Source | Version | Licence | Commercial use | Test result | Status |
|---|---|---|---|---|---|---|
| PySceneDetect | GitHub (Breakthrough/PySceneDetect) | 0.7.3 | BSD-3 | Haan | L1 PASS — 3/3 scenes exact | KEEP |
| auto-editor | GitHub (WyattBlue/auto-editor) | 29.3.1 | Unlicense | Haan | L1 PASS — silence cut chala | KEEP |
| faster-whisper | GitHub (SYSTRAN/faster-whisper) | 1.2.1 (av==15.1.0 pin) | MIT | Haan | L1 PASS import+run; Hindi asal speech UNTESTED | KEEP |
| librosa | GitHub (librosa/librosa) | 1.0.1 | ISC | Haan | L1 PASS — 117.5 vs asal 120 BPM | KEEP |
| rembg + u2net | GitHub (danielgatis/rembg) | 2.0.88 | MIT code; u2net weights Apache-2.0 | Sirf u2net family | L1 PASS — 5.3s/frame, ~1.16GB RAM | KEEP (conditional) |
| ffmpeg-normalize | GitHub (slhck/ffmpeg-normalize) | 1.45.3 | MIT | Haan | L1 PASS — −14 target chahiye | KEEP |
