<!-- Original: /home/hatch/workspace/re-agency-constitution/FIXES_ROUND1_REPORT.md -->

# Fixes Round 1 — Report (2026-11-27)

**Founder ka order (2026-11-27 14:47 IST):** FAILURE_SOLUTIONS.md §4 ke 20 ₹0 kaam karo.
**Rule:** har kaam benchmark par verify; jo na ho paya = "NAHI HUA + wajah". Is round
me founder ko koi video nahi gayi (watch-before-send). Test outputs sirf is report me.

**Nateeja: 20 me se 20 DONE, 0 NAHI HUA.**
Lekin ek kaam (#1 Hindi test) DONE hai aur uska benchmark **FAIL** aaya — ye
sabse badi khabar hai, chhupaya nahi gaya hai. Kuch kaamon ke hisse RESEARCHED
ya DRAFT hain (official page seedha khulna / founder ki haan baki) — table me
saaf likha hai.

## 20 kaamon ki table

| # | Kaam (Failure) | Status | Benchmark result (naapa hua) | Saboot |
|---|---|---|---|---|
| 1 | Hindi speech test (F-02) | **DONE — benchmark FAIL** | Kokoro TTS Hindi (SYNTHETIC awaaz, 3 clips): timing clip2 mean 62ms (10/10 ±200ms andar), clip3 mean 112ms (7/9), clip1 FAIL (बीएचके 2 shabdon me toota, error 456–1775ms). Critical words GALAT: बीएचके→"भीज के", पचानवे→"पचामबे", लाख→"लाक". Benchmark (±200ms + critical 100%) = **FAIL** | /tmp/kokoro/ clips + truth JSON; BENCHMARKS.md me darj. Asal human speech ka test pilot par hoga; tab tak script-based captions (transcript path) zyada bharosemand |
| 2 | OFL brand fonts (F-08) | DONE | Anton + Montserrat ExtraBold download, fc-list me dikhe, licence files saath. Frame khud dekh kar verify (U20): dono font render ho rahe hain | ~/.local/share/fonts/realmedia/ + assets/fonts/ (OFL files sahit) |
| 3 | Emphasis marking (F-06) | DONE | 9/9 marked words sahi bade hue, 0 galat (ASS check). Purani last/longest heuristic hata di; ab sirf *word* / --emphasis-words wala shabd bada hota hai | pipeline/captions.py v2; test ASS /tmp/emph_test/ |
| 4 | Lockfile + preflight (F-03) | DONE | requirements-lock.txt (69 packages, av==15.1.0 pin). preflight.py: sahi version par PASS, galat lockfile (av==99.0.0) par FAIL — dono prove. Pipeline step 0 me jud gaya | pipeline/requirements-lock.txt, pipeline/preflight.py |
| 5 | Fallback report (F-12) | DONE | Har run me work/run_report.json (har step PASS/FALLBACK). qa_check OVERALL ab "PASS-WITH-FALLBACK" dikhata hai; bina report = UNKNOWN. Dono taraf test prove | pipeline/run_pipeline.py, pipeline/qa_check.py |
| 6 | Bitrate check (F-09) | DONE | qa_check me 8–12 Mbps band: 5.2 Mbps par FAIL, 10.0 Mbps par PASS — dono prove. Asal footage par naap pilot par (synthetic simple content 5.3 Mbps hi deta hai) | pipeline/qa_check.py |
| 7 | Stale docs sudhar (F-28) | DONE | 5 files sudhari + grep-verify saaf: PROJECT_STATUS, SKILL_REGISTRY, BENCHMARKS header, DECISIONS pending, BRAND_MOTION_SYSTEM (D-018 naam FINAL, D-023 Kaggle) | wo 5 files; MASTER_FOLDER copies refresh (neeche) |
| 8 | Beat-sync (F-11) | DONE | beat_sync.py bana. 120 BPM click track: beat detection error mean 19ms / max 29ms (benchmark ±100ms andar), 7/8 cuts snap hue (voice-led ±250ms rule). 220Hz sine par 0 beats (usme beat hai hi nahi — sahi). Skill text bhi sudhara | pipeline/beat_sync.py; BENCHMARKS.md; re_sound_mix SKILL.md |
| 9 | Single-pass + proxy (F-01) | DONE | 16.4s synthetic clip: purana tareeka (grade+export 2 encode) 41.6s, single-pass 30.9s (26% tez), proxy 540p 6.1s (85% tez). Single-pass output specs QA PASS (loudness −13.9 LUFS); bitrate synthetic par FAIL (asal footage pilot par) | pipeline/fast_finish.py; BENCHMARKS.md |
| 10 | Masking segment (F-04) | DONE | masking_hook.py bana (rembg u2net only). DigiBeez reference se 3s segment: skip-1 = 295.8s (2.54s/frame), skip-2 = 180s (39% kam) — benchmark (<10 min) dono PASS. Frames khud dekhe (U20): text-behind-presenter kaam karta hai, kinare par halka halo hai. Motion flicker pilot par full-watch me check hoga | pipeline/masking_hook.py; masking_report.json |
| 11 | RERA official research (F-17) | DONE | Gazette text (indiacode.nic.in) se VERIFIED: Sec 3, 9, 10, 11(2), 12, 59–66; Rajasthan Rules 2017 fee/validity. "Artist's Impression" Act/Rules me nahi mila — industry practice hai, Rajasthan order UNVERIFIED. Portal (rera.rajasthan.gov.in) live khulna baki (browser task) | LEGAL_COMPLIANCE_REGISTER.md (115 lines) |
| 12 | Client folder template (F-21) | DONE | clients/_TEMPLATE/ (brief/clips/work/renders/delivery/licence) + brief format. Isolation test: 2 nakli clients, ek ka data dusre me nahi mila — PASS | clients/_TEMPLATE/ |
| 13 | Asset library (F-19) | DONE | assets/ folder + LICENCE_LOG.md: fonts ki verified entries; music/SFX/icons/LUTs abhi khaali (saaf likha); REJECT list darj | assets/LICENCE_LOG.md |
| 14 | Setup checklists (F-24/31/32) | DONE | Instagram, WhatsApp Business, Google Business Profile — teeno ki step-by-step checklist, founder ke steps ek-line me. Accounts brand lock ke baad hi banege (saaf likha) | SETUP_CHECKLISTS.md |
| 15 | Safe-zone verify (F-31) | DONE (RESEARCHED) | Upar 14% / neeche 35% / side 6% (1080×1920 par 269/672/65 px). 5 independent sources ne Meta ko quote karke ek hi numbers diye; Meta official page seedha nahi khula — "seedha VERIFIED nahi" saaf likha | SAFE_ZONE_VERIFIED.md |
| 16 | WhatsApp Cloud API plan (F-32) | DONE (RESEARCHED) | Ek-page plan: setup steps + pricing (Marketing ₹0.8631, Utility/Service ₹0.115 per message, 1,000 service/month muft). Official pricing page seedha confirm karna baki — saaf likha | WHATSAPP_CLOUD_API_PLAN.md |
| 17 | Rule tiers draft (F-27) | DONE (DRAFT) | Tier-1 lazmi (sach, licence, watch-before-send, founder gates, critical-fail, QA) + Tier-2 conditional (D-010 naya effect = poora 7-point, pass hua = 2-point). **Founder ki haan baki hai** — D-010 uska apna rule hai | RULE_TIERS_DRAFT.md |
| 18 | Rebuild script + backup (F-10) | DONE | rebuild_venv.sh fresh venv par PASS (preflight + qa_check smoke). Pipeline code zip Drive par backup (id 1HN6qbc0v2KdLjdSj782St8p_qGKwiDoM) | pipeline/rebuild_venv.sh |
| 19 | Kaggle practice plan (F-34) | DONE (PLAN) | 10–15s walkthrough practice project: kya naapna hai, steps, rent andaaz ka tareeka. Chalana founder ke Kaggle phone-verification ke baad (D-023: Kaggle sirf practice) | KAGGLE_PRACTICE_PLAN.md |
| 20 | Blender install + test still (F-35) | DONE | Blender 4.2.9 LTS install (apt me package nahi tha, official site 403, nluug mirror se tarball). Test still: 640×480, Cycles 32 samples, simple cube scene = **19.13s render** (frame khud dekh kar verify, U20). Andaaz: 900-frame walkthrough is speed par ghanton lagega — isiliye Kaggle practice (D-023) zaroori hai | ~/tools/blender/; pipeline/work/blender_test/test_still.png |

## Bonus fix (test ke dauraan mili asal dikkat)
- **auto-editor PATH dikkat khatm:** venv me hote hue bhi "not on PATH" fallback
  chalta tha. autocut.py ab venv/bin bhi dekhta hai — test: tool=auto-editor,
  fallback=False. Poora pipeline naye changes ke saath end-to-end chala (106s,
  run_report saaf: autocut FALLBACK purani run me tha, ab primary chalega).

## Jo baki reh gaya (sach list)
1. **Hindi captions ka pakka hal pilot par:** script-based captions + forced
   alignment (sherpa-onnx) — asal human speech par test hoga. Tab tak whisper
   ke shabdon par bharosa nahi (critical words galat aate hain).
2. **RERA portal live check** (rera.rajasthan.gov.in) — browser task lagega;
   vakil se ek sawaal: Real Media khud Sec 9 (agent) ke dayre me hai ya nahi.
3. **Meta official pages seedha khol kar** safe-zone + WhatsApp pricing ko
   VERIFIED karna (abhi RESEARCHED hain).
4. **Founder decisions:** palette pick, rule-tiers haan/na (ek sawaal),
   Kaggle phone verification step.
5. **Pilot** — founder ke clips aane par hi (D-016/D-017). Grade presets,
   ducking, bitrate asal footage par wahi naape jayenge.
6. masking_hook + beat_sync abhi run_pipeline me auto-jude nahi hain — alag se
   chalane padte hain (pilot par jodne ka faisla hoga).

## Files jo badli / bani
- Pipeline code: captions.py (v2), qa_check.py, run_pipeline.py, autocut.py,
  README.md; naye: preflight.py, beat_sync.py, fast_finish.py, masking_hook.py,
  requirements-lock.txt, rebuild_venv.sh
- Docs: PROJECT_STATUS, SKILL_REGISTRY, BENCHMARKS (+5 naye results), DECISIONS,
  BRAND_MOTION_SYSTEM, LEGAL_COMPLIANCE_REGISTER
- Naye docs: SAFE_ZONE_VERIFIED, WHATSAPP_CLOUD_API_PLAN, SETUP_CHECKLISTS,
  RULE_TIERS_DRAFT, KAGGLE_PRACTICE_PLAN, assets/LICENCE_LOG, clients/_TEMPLATE/
- Fonts: ~/.local/share/fonts/realmedia/ (Anton, Montserrat ExtraBold + OFL)
- MASTER_FOLDER copies refresh ho gayi hain (badli files ki).
