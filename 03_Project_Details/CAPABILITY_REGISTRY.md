<!-- Original: /home/hatch/workspace/re-agency-constitution/CAPABILITY_REGISTRY.md -->

# Capability Registry

Owner: Muse | Version: 0.1 | Last updated: 2026-11-27 | Status: BASELINE (from BASELINE_AUDIT_2026-11-27.md)

Maturity per constitution Part 11.4: 1 Discovered → 2 Researched → 3 Source verified → 4 Licence audited → 5 Installed → 6 Executed → 7 Benchmark tested → 8 Independently verified → 9 Production-proven. Never skip a level in reporting.

| Capability | Maturity | Evidence | Next step |
|---|---|---|---|
| Web research (search/fetch) | 2 Researched (tools present) | Tool list 2026-11-27 | First fresh RE research run |
| Video editing (FFmpeg) | 6 Executed (synthetic clip renders + normalize measured) | ffmpeg 8.1.2; BENCHMARKS 2026-11-27 | Pipeline v1 end-to-end (Track C) |
| Reference reverse-engineering | 2 Researched (3 audits done: Sumit, DX7G, Aaun) | SUMIT/DX7G/AAUN audit files | Pilot on real reference |
| Masking / text-behind-presenter | 7 Benchmark tested (L1, synthetic frame) | rembg 2.0.88 + u2net (Apache-2.0 ONLY): 5.3s/frame @720×1280, RSS 1156MB | Segment-only use; real presenter test in pilot |
| Captions / transcription | 6 Executed (tone audio; real speech UNTESTED) | faster-whisper 1.2.1 small int8 (av==15.1.0 pin) | Hindi/English speech word-timing test |
| Scene detection | 7 Benchmark tested | PySceneDetect 0.7.3: 3/3 exact, 6.7s | Real footage test |
| Silence trim | 7 Benchmark tested | auto-editor 29.3.1: 9→6.4s, 8.1s | Real footage test |
| Beat detection | 7 Benchmark tested | librosa 1.0.1: 117.5 vs 120 BPM, 19/20 beats | Real music test |
| Loudness mastering | 7 Benchmark tested | ffmpeg-normalize 1.45.3: −14.2 LUFS measured | Voice+music mix test |
| Edit pipeline v1 (end-to-end) | 6 Executed (synthetic footage only) | pipeline/test_output/sample_reel.mp4 + pipeline_report.md (234s/20s clip) | Real-footage pilot |
| Watchdog QA (automated checks) | 7 Benchmark tested (PASS+FAIL dono prove) | pipeline/qa_check.py runs 2026-11-27 | Manual full-watch on real pilot |
| Brand/motion system | 2 Researched (PROPOSED draft) | BRAND_MOTION_SYSTEM.md | Founder verdict (7 open decisions) |
| Motion graphics / 3D | 1 Discovered (Blender missing) | Binary check | Defer; evaluate only if pilot needs it |
| Architecture / CAD / BIM viz | 1 Discovered | No tools found | Defer (own GO) |
| CRM / lead management | 1 Discovered | No system built | Sandbox after pilot pass |
| Ads (Meta/Google) | 1 Discovered | No accounts | Client-owned accounts later, approval-gated |
| Legal/compliance checking | 2 Researched (requirement known) | Constitution Part 13 | Verify on official sources per project |
| Client isolation / security | 1 Discovered | No workspace built | Design before any client data |
| Dashboard / portal | 1 Discovered | Not built | Defer |
| Scheduling/automation | 2 Researched (cron/hooks exist) | Tool list | Only for proven workflows |

Rule: a capability moves up only with test evidence recorded here + CHANGELOG entry.
