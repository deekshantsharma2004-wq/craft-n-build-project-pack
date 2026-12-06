<!-- Original: /home/hatch/workspace/re-agency-constitution/PROJECT_STATUS.md -->

# Project Status — Real Estate Digital Growth Agency (Fresh Start)

Owner: Muse (operations) | Version: 0.2 | Last updated: 2026-11-27 | Status: SYSTEM BUILD v1 DONE (sandbox-proven on synthetic footage); REAL PILOT BLOCKED ON FOUNDER CLIPS

## Current phase
Phase 0 — Baseline audit: DONE 2026-11-27 (BASELINE_AUDIT_2026-11-27.md).
Founder GO received 2026-11-27 03:23 IST (D-017: "Real Media hi hai — poora system banao").
System build v1: DONE 2026-11-27 — 7 RE skills, tool installs + benchmarks (all 6 PASS L1), FFmpeg pipeline v1 with synthetic end-to-end test (sample_reel.mp4, QA-measured), brand/motion draft (PROPOSED), watchdog QA (qa_check.py proven both ways).
Phase 1 — Video pilot on REAL footage: NOT STARTED. Blocked on founder clips (none available right now, D-016) + reference + brief. Nothing here is production-proven on real footage yet.

## Done (with evidence)
- Constitution received and validated (CONSTITUTION_VALIDATION_2026-11-27.md, verdict GO-SMALLER).
- Fresh-start scope recorded (DECISIONS.md D-001).
- Environment inspected: FFmpeg 8.1.2 present; no GPU; Blender/Whisper/SoX/ImageMagick missing; Python system pkgs PIL/numpy/requests only.
- Capability matrix + gaps + roadmap + pilot pass/fail written (baseline audit).

## System build v1 (2026-11-27, D-017 GO ke baad)
- 7 dedicated RE skills: ~/workspace/custom-skills/re_shooting_guide, re_edit_pipeline, re_caption_style, re_colour_look, re_sound_mix, re_reference_decode, re_qa_gate (SKILL.md each; UNTESTED on real footage).
- Tools installed in venv (~/workspace/re-agency-constitution/venv, 1.3G) + benchmarked L1 PASS: PySceneDetect 0.7.3, auto-editor 29.3.1, faster-whisper 1.2.1 (small int8; av==15.1.0 pin), librosa 1.0.1, rembg 2.0.88 + u2net (Apache-2.0 ONLY — isnet/birefnet DIS5K wajah se client-use REJECT, bria CC BY-NC REJECT), ffmpeg-normalize 1.45.3. Numbers: BENCHMARKS.md.
- Pipeline v1: pipeline/ (ingest→scenes→autocut→captions→grade→soundmix→export) + synthetic end-to-end test: pipeline/test_output/sample_reel.mp4 (1080×1920 H.264 30fps, −14.0 LUFS measured, captions burned Sumit-style). 20s clip par 234s laga (~12x realtime, CPU sach).
- Brand/motion draft: BRAND_MOTION_SYSTEM.md (PROPOSED — founder verdict pending; naam "Craft and Build" hai D-026 se, clearance founder ne khud waive ki hai).
- Watchdog: QA_WATCHDOG.md + pipeline/qa_check.py (PASS/FAIL dono taraf test se prove; sample par specs PASS, licence-log/captions-sidecar FAIL sahi pakda).

## Not done (honest list)
- No real-footage pilot produced or tested. Hindi/English speech word-timing UNTESTED (synthetic audio me speech thi hi nahi).
- Masking/rembg pipeline v1 me nahi hai (v2; segment-only realistic: 5.3s/frame naapa gaya).
- Grade presets UNTESTED-PRESET (asal footage par benchmark baki). Emphasis-word heuristic hai, semantic nahi.
- No legal position verified on official sources yet (LEGAL_COMPLIANCE_REGISTER.md = checklist only).
- No client, no pricing, no outreach, no publishing. No spend (₹0). Naam "Craft and Build" hai (D-026; clearance founder ne waive ki — risk DECISIONS.md me record hai).

## Blockers
1. Founder ke real clips (abhi nahi hain) + reference video + written brief (property facts confirmed in writing) — Phase 1 pilot ke liye.
2. Founder verdict: brand palette/font/name (BRAND_MOTION_SYSTEM.md ke 7 open decisions).

## Next action
Founder clips + reference + brief → Phase 1 pilot (Version A reference-faithful + Version B Muse direction) → independent QA → founder verdict. Client delivery/publishing/outreach/spend ab bhi gated hai.
