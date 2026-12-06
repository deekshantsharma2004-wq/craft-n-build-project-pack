# Craft N Build — Complete Project Overview

Pack date: 2026-12-06. Ye document poore project ko ek jagah samjhata hai — kya bana rahe hain, kyun, kaise, aur kya abhi baki hai. Jo verify nahi hua wo UNVERIFIED likha hai. Koi price number yahan nahi hai (pricing founder-gated hai).

## 1. Kya bana rahe hain (What)
Craft N Build (spoken: "Craft & Build") ek solo-founder agency hai — Jaipur se shuru, software + websites + design + real-estate video/growth services. Ek hi founder (is pack me "Founder"), Muse AI agent operations chalata hai (research, build, QA), founder ke kaam sirf: real-life shooting, client meetings, approvals/permissions, accounts connect karna.

## 2. Kyun (Why) / Aim
- Jaipur ke real-estate brands (builders, brokers, colonies) ko premium content + design + tech ek hi studio se dena.
- Positioning (big-agency branding research se): "digital-first creative studio with in-house production" — Creative + Digital + Production ka hybrid, Jaipur-first.
- Quality bar: big-company level, generic/template output reject; har cheez brand-bound, kuch bhi AI-generated nahi lagna chahiye.

## 3. Current state (ek nazar me)
- **DONE:** Video editing system v1 (7 skills + FFmpeg pipeline + tools benchmark PASS on synthetic footage); 20/20 ₹0 fixes round; reference audits (Sumit, Aaun, DigiBeez, Karrar, OC Infraventures, Deep Homes Jaipur, Four Horsemen Media); domain knowledge files; business setup blueprint (38 steps); brand kit documents; logo V1/V2/V3 directions.
- **DRAFT:** N Ribbon brand system (founder ne "cheap" keh kar REJECT kiya); Futuristic directions (founder ne "AI generated" keh kar REJECT kiye).
- **PENDING founder pick:** V3 hand-crafted logo directions (3) — pick pending; palette lock pending; font lock pending; pricing pending (founder-gated); AI-visuals policy pending (CGI service isi par atki hai).
- **BLOCKED:** Real pilot — founder ke paas abhi clips nahi hain (D-016). Apni live website abhi NAHI hai (PLANNED service). Koi client nahi, koi revenue nahi, ₹0 kharcha hua hai.

## 4. Algorithm / Logic — Video pipeline v1
Stages: ingest → scenes (PySceneDetect) → autocut (auto-editor) → captions (faster-whisper) → grade → soundmix (−14 LUFS, beat-sync) → export (1080×1920, 30fps) → QA (qa_check.py watchdog).
- Benchmark sach: 20s synthetic clip par ~234s laga (~12x realtime, CPU-only VM, no GPU).
- Hindi captions benchmark FAIL: faster-whisper ne critical words galat sune (e.g. "बीएचके" → "भीज के"). Isliye pilot par script-based captions + forced alignment hoga; asal human-speech test abhi baki hai.
- Masking (rembg) v1 me integrated nahi (v2; sirf u2net Apache-2.0 client-use allowed — isnet/birefnet DIS5K licence wajah se REJECT, bria-rmbg CC BY-NC REJECT).
- Grade presets asal footage par UNTESTED hain.

## 5. Features / Services (status ke saath)
- PIPELINE-READY: Property Reel Editing; Hindi Captions (script-based); Construction Progress Videos (₹0 route, abhi possible).
- READY (knowledge): Script + Hook Writing (hooks library: 10 hook types).
- PLANNED: Social Media Management; Landing Page/Website; CRM + WhatsApp Automation (sirf official route — unofficial WhatsApp APIs REJECT, ban risk); 3D Floor Plan.
- PLANNED/FOUNDER-GATED: CGI Walkthrough (photoreal CGI video local VM par possible nahi — rented GPU ya outsource lagega; Kaggle free GPU sirf practice ke liye, client paid render wahan kabhi nahi — terms non-commercial).
- Under-construction projects: progress videos + CGI/3D pre-visualization; RERA rule — CGI renders par "Artist's Impression" label, kabhi asal photo ke roop me nahi.

## 6. Operation / Working kaise hoga
- Founder real clips + reference + written brief dega → Muse Version A (reference-faithful) + Version B (better creative direction) banayega (two-version rule) → independent QA (builder se alag checker, Guardian veto power) → founder verdict → tabhi client delivery/publishing (abhi sab gated hai).
- Har effect/transition se pehle 7-point check (kyun, kis liye, kaise lagega, possible mistakes, kya galti bilkul nahi, achha ya bura, koi dusri cheez kharab to nahi).
- Har bade kaam me Guardian Angel (independent verify, veto) + Devil's Advocate (todne ki koshish, edge cases). Single deployer rule. 3-Pause Gate (Sign In / Time Out / Sign Out).

## 7. Teams / Roles + Skills
- Core roles (ek hi Muse, alag topi pehen kar — dikhawa team nahi): Orchestrator, Research, Creative Director, Video Production, Independent QA/Red Team, Compliance, Operations/Finance record. Har role ke poore rules RULE_BOOK.md §4 me hain.
- 7 dedicated RE skills: re_shooting_guide, re_edit_pipeline, re_caption_style, re_colour_look, re_sound_mix, re_reference_decode, re_qa_gate (SKILL_*.md files is folder me hain).
- Tools (venv, benchmark PASS L1): PySceneDetect, auto-editor, faster-whisper (small/int8), librosa, rembg+u2net, ffmpeg-normalize, Blender 4.2.9 LTS, FFmpeg. Fonts: Anton + Montserrat ExtraBold (OFL), Satoshi (ITF Free Font License v2.0 — logo drafts me use hua).
- Brand tools (verified, free): SVGO (MIT), resvg (Apache-2.0), opentype.js (MIT), Maker.js (Apache-2.0), chroma.js (BSD-3/Apache-2.0).

## 8. Mistakes jo avoid kar rahe hain
- Poora register: MISTAKE_AND_MISCONDUCT_REGISTER.md + FAILURE_AUDIT.md (35 failures; readiness: 0 parts fully READY, 6 PARTIAL, 4 NOT READY — brand, legal, business model, CGI).
- Sabse bade sach: system 90% ready on paper, 0% proven on real footage. Watchdog bhi Muse-family hai (same-model limit) — asal proof pilot + founder ki physical audit hogi.
- Licence traps: edge-tts REJECT, XTTS-v2 weights REJECT, Evolution API/WAHA (unofficial WhatsApp) REJECT.
- Permanent rules: koi jhootha claim/number nahi; jo verify nahi wo UNVERIFIED; koi video bina khud dekhe founder ko nahi jayega; builder ke "sab pass" par bharosa nahi — independent check lazmi.

## 9. Legal / Compliance (jo founder ko naam se nahi pata, wo bhi)
- **RERA (Gazette-verified):** Har project ad (reels included) me RERA registration number + Authority website clearly dikhna chahiye (Sec 11(2)). "Artist's Impression" industry practice hai, Act me nahi hai. RERA portal (rera.rajasthan.gov.in) live check abhi pending hai; vakil se ek sawaal baki: agency khud Sec 9 agent hai ya nahi.
- **Name clearance:** Founder ne khud waive ki hai (risk DECISIONS.md me record). Web-check: exact naam sirf ek Danish interior-design software company use karti hai (alag field/country); Indian same-field clash nahi mila; full IP-India trademark search launch-time pending.
- **Business setup:** Udyam free/lifetime; GST threshold ₹20 lakh (services); website ke liye Cloudflare Pages free (Vercel Hobby commercial-use trap hai). Poora 38-step blueprint BUSINESS_SETUP_BLUEPRINT.md me.
- **Terms & Conditions:** Client agreement draft, quotation/invoice templates, onboarding checklist — sab DRAFT hain (TEMPLATE_*.md files), pricing/payment/GST blanks founder bharega. Koi terms abhi live nahi hain.

## 10. Rules (short)
RULE_BOOK.md: ~185 rules, 10 sections (Universal U1–U40, Token/Time, Wrong-Direction, per-role, per-skill, Quality Gates Q1–Q9 + regression R1–R15, Self-Improvement, Founder Gates F1–F12 — spend, signup, publish, client promise/delivery, outreach, legal claim, naam/branding lock, production integration, AI-visuals policy, pricing, client data out, locked script change — bina founder ki likhit haan ke kabhi nahi).

## 11. Naam history (audit ke liye zaroori)
"Real Media" (2026-11-27, D-018) → "First 3 Seconds" (2026-11-28, D-025) → **"Craft N Build"** (2026-11-30, D-026, current). Slogan work HOLD par hai (founder order) — koi naya slogan nahi bana. "TM" symbol kabhi nahi lagaya (naam registered nahi hai — fake claim hota).
