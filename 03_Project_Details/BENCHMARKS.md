<!-- Original: /home/hatch/workspace/re-agency-constitution/BENCHMARKS.md -->

# Benchmarks — Top quality kaise naapi jayegi

Owner: Muse | Version: 0.2 | Last updated: 2026-11-27 | Status: ACTIVE — L1 scores darj hain (6 tools PASS, synthetic footage par); asal footage ke scores pilot par aayenge

Founder rule 2026-11-27: "hamesha top notch work, benchmark ke saath. 3–4 options milein to sabse top wala use karna hai."
Matlab: TOP ka faisla feeling se nahi, naap se hoga.

## Option chunne ka rule (har tool/skill/model/approach par)
1. Kam se kam 2–4 asal options list karo (jab available hon).
2. Har option ko SAME test par chalao (same input, same criteria).
3. Naapo: output quality, galtiyan, speed/time, cost (₹0 pehle), licence (commercial use allowed?), security/privacy, maintenance (active hai?), is machine par chalta hai?
4. Sabse top scorer chuno; dusre kyun haare, likho.
5. Licence/security fail = option bahar, score kitna bhi achha ho.
6. Ek hi test par "best" pakka nahi — sample size + uncertainty likho; zarurat par dobara test.

## Benchmark levels (constitution Part 11.1)
- L1 Component: ek tool/function chalta hai?
- L2 Specialist: specialist apna kaam sahi karta hai?
- L3 Workflow: poori pipeline ek saath chalti hai?
- L4 End-to-end: usable final deliverable banta hai?
- L5 Business outcome: asal result (enquiry/lead) behtar hua? (sirf asal data se)

## Video pilot ke naap (Phase 1 pass/fail)
Creative quality (founder verdict) + brief compliance + beat/voice sync (measured ms) + masking edge quality (regression test) + typography readability + colour consistency + loudness (LUFS measured) + export specs (ffprobe) + render time + cost (₹0 target) + repeatability (dobara wahi result?).
Critical fail (galat claim, licence gap, toota export, face par text) = poora FAIL, average score se nahi bachta.

## Score likhne ka rule
Score ke saath: test kya tha, kitni baar chalaya, kya fail hua, confidence (High/Medium/Low). Bina test ke number = invent karna = mana hai (Mistake Register A7).

## Results table
| Date | Kya test hua | Options | Top option | Evidence | Status |
|---|---|---|---|---|---|
| 2026-11-27 | PySceneDetect 0.7.3 scene detection, synthetic 9s clip (3 scenes, cuts 4.0/8.0) | PySceneDetect vs FFmpeg scene filter | PySceneDetect | 3/3 scenes exact (4.000/8.000), 6.7s, rc=0 | PASS (L1) |
| 2026-11-27 | auto-editor 29.3.1 silence trim (3s tone+3s silence+3s tone) | auto-editor vs FFmpeg silencedetect | auto-editor | 9.0s→6.4s (silence gaya, margins rahe), 8.1s | PASS (L1) |
| 2026-11-27 | faster-whisper 1.2.1 small int8 CPU transcribe (tone audio) | faster-whisper (av pin 15.1.0 fix ke baad) | faster-whisper | Model load 10.0s, transcribe 7.6s/9s audio, 0 segments (sahi — speech nahi thi). Asli speech/Hindi word-timing ABHI UNTESTED | PASS (L1, partial) |
| 2026-11-27 | librosa 1.0.1 beat_track (120 BPM click track, 10s) | librosa | librosa | 117.5 BPM detected (2% error), 19/20 beats, 8.9s (pehli baar JIT ke saath 91.6s) | PASS (L1) |
| 2026-11-27 | rembg 2.0.88 u2net (Apache-2.0) 1 frame 720×1280 | u2net only (bria/isnet/birefnet licence wajah se bahar — neeche note) | u2net | Session load 126.5s (176MB download sahit), remove 5.3s/frame, peak RSS 1156MB, RGBA PNG sahi. 5.3s/frame = poora video masking unrealistic, sirf hook segment | PASS (L1, segment-only) |
| 2026-11-27 | ffmpeg-normalize 1.45.3 target −14 LUFS + ebur128 verify | ffmpeg-normalize vs FFmpeg loudnorm | ffmpeg-normalize | Measured −14.2 LUFS, TP −12.3 dBFS, 3.3s. Note: default target −23 LUFS hota hai, `-t -14` lazmi | PASS (L1) |

**Licence correction (2026-11-27, fresh check):** rembg ke `isnet-general-use` aur BiRefNet checkpoints DIS5K dataset par trained hain jiske terms commercial use mana karte hain — code licence (Apache/MIT) weights ko saaf nahi karta. Isliye: **sirf u2net family (Apache-2.0 weights) client kaam me chalegi**; isnet/birefnet = internal study only, bria-rmbg (CC BY-NC) = REJECT. Sources: creativeainews.com rembg model test (Oct 2026), buffermint.com model measurements (Oct 2026), hamedarab.academy DIS5K terms analysis, xuebinqin/U-2-Net LICENSE (Apache-2.0).
**Install note:** faster-whisper 1.2.1 + av 19.0.2 = crash (`metadata_errors` kwarg gaya). Pin: `av==15.1.0`. Venv: ~/workspace/re-agency-constitution/venv (1.3G).
**Confidence:** Medium — synthetic clip par L1 component tests hain; asli property footage + Hindi speech par L2/L3 abhi baki hai.
| 2026-11-27 | Hindi speech test — faster-whisper small int8, Kokoro TTS Hindi (SYNTHETIC speech, hm_omega voice), 3 clips word-separated + natural (F-02) | faster-whisper (akela option abhi) | — | Timing: clip2 mean 62ms (10/10 ±200ms andar), clip3 mean 112ms (7/9), clip1 FAIL (बीएचके 2 shabdon me toota, errors 456–1775ms). Transcription: critical words GALAT (बीएचके→"भीज के", पचानवे→"पचामबे", लाख→"लाक"). Benchmark (±200ms + critical 100%) = FAIL. Note: TTS awaaz hai, asal human speech pilot par test hogi; script-based captions + forced alignment agla kadam | FAIL (L1) |
| 2026-11-27 | Beat-sync — librosa beat_track + cut snap, 120 BPM click track 16s (F-11) | librosa (pipeline me naya beat_sync.py) | librosa | Tempo 117.5 BPM detected, beat detection error mean 19ms / max 29ms (benchmark ±100ms ke andar), 7/8 cuts snap hue (max shift 228ms, voice-led ±250ms rule). 220Hz sine "music" par 0 beats (usme beat hai hi nahi — sahi) | PASS (L1, synthetic) |
| 2026-11-27 | Single-pass finish vs purana 2-encode tareeka, 16.4s synthetic clip (F-01) | fast_finish.py (1 pass) vs grade.py+export.py (2 pass) | fast_finish | Purana 41.6s, single-pass 30.9s (26% tez), proxy (540p) 6.1s (85% tez). Single-pass output specs QA PASS (loudness −13.9 LUFS); bitrate 5.4 Mbps FAIL — synthetic simple content ki wajah se, asal footage pilot par naapna baki (F-09) | PASS (L1, synthetic) |
| 2026-11-27 | Emphasis marking — marked-only (F-06) + OFL fonts (F-08) | captions.py v2 (Anton+Montserrat ExtraBold, palette A PROPOSED) | — | 9/9 marked words sahi bade hue, 0 galat (ASS check); frames khud dekh kar verify (U20): Anton emphasis + Montserrat base render ho raha hai. Fonts OFL, fc-list verified, licence files assets/fonts/ me | PASS (L1) |
| 2026-11-27 | Preflight version check + lockfile (F-03) + run-report/PASS-WITH-FALLBACK (F-12) + bitrate check (F-09) | preflight.py, qa_check.py v2 | — | Lockfile 69 packages (av==15.1.0 pin); sahi version par PASS, galat lockfile par FAIL (dono prove). Bitrate: 5.2 Mbps FAIL / 10.0 Mbps PASS. Fallback wala run-report → OVERALL: PASS-WITH-FALLBACK; bina report → UNKNOWN | PASS (L1) |
