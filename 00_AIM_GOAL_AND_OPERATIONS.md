# Craft N Build — Aim, Goal & Operations

Pack date: 2026-12-06 (GitHub pack: 2026-12-07). Ye file sabse pehle padhni hai — project ka aim/goal kya hai, kya karna hai, kaise karna hai, aur kaise operate karenge. Jo verify nahi hua wo UNVERIFIED likha hai. Koi price number yahan nahi hai (pricing founder-gated hai).

## 1. Aim (hum kyun exist karte hain)
Jaipur ke real-estate brands (builders, brokers, colonies) ko premium content + design + tech ek hi studio se dena — ek hi jagah, big-company quality par, bina generic/template output ke.

## 2. Goal (kya achieve karna hai)
- **Positioning:** "digital-first creative studio with in-house production" — Creative + Digital + Production ka hybrid, Jaipur-first (big-agency branding research se nikli).
- **Services (poora package, ek-ek karke nahi):** Property Reel Editing, Hindi Captions (script-based), Construction Progress Videos, Script + Hook Writing — ye abhi pipeline-ready/knowledge-ready hain. Planned: Social Media Management, Landing Page/Website, CRM + WhatsApp Automation (sirf official route), 3D Floor Plan. Founder-gated: CGI Walkthrough (AI-visuals policy pending).
- **Quality bar:** Har cheez brand-bound, kuch bhi AI-generated nahi lagna chahiye, generic output reject. Jo verify nahi wo daava nahi banega.

## 3. Kya karna hai (kaam ki list, order me)
1. **Founder pick:** V3 hand-crafted logo directions (3) me se ek pick — abhi PENDING. Uske baad palette lock + font lock.
2. **Real pilot:** Founder asal clips + reference + written brief dega → Version A (reference-faithful) + Version B (better creative direction) banega → independent QA → founder verdict. Pilot ke bina koi client delivery/publishing nahi.
3. **Brand final:** Logo pick ke baad final logo suite + guidelines lock.
4. **Business setup:** 38-step blueprint (BUSINESS_SETUP_BLUEPRINT.md) — Udyam, domain, website (Cloudflare Pages free), WhatsApp Business, GBP — launch order ke hisaab se.
5. **Legal confirm:** RERA portal live check + vakil se sawaal (agency khud Sec 9 agent hai ya nahi).
6. **Pricing:** Founder faisla (F10 gate) — koi number pehle se invent nahi hoga.

## 4. Kaise karna hai (method)
- **Video pipeline v1:** ingest → scenes (PySceneDetect) → autocut (auto-editor) → captions (faster-whisper; Hindi benchmark FAIL hua, isliye pilot par script-based captions + forced alignment) → grade → soundmix (−14 LUFS) → export (1080×1920, 30fps) → QA watchdog. Code: `02_Code/pipeline/`.
- **Har kaam se pehle:** possible mistakes ki list, domain deconstruction, benchmark. Har effect/transition se pehle 7-point check (kyun, kis liye, kaise lagega, possible mistakes, kya galti bilkul nahi, achha ya bura, koi dusri cheez kharab to nahi).
- **Verification:** Builder ke "sab pass" par bharosa nahi — independent checker (builder se alag) har output khol kar dekhega. Koi video bina khud dekhe founder ko nahi jayega.

## 5. Kaise operate karenge (roz ka chalna)
- **Founder ke kaam sirf:** real-life shooting, client meetings/talking, approvals/permissions, accounts connect karna. Ek step ek time par.
- **Muse (AI agent) chalata hai:** research, build, QA, records — background me. Founder ko sirf asal permission gates par bulaya jayega.
- **Roles (ek hi Muse, alag topi — dikhawa team nahi):** Orchestrator, Research, Creative Director, Video Production, Independent QA/Red Team, Compliance, Operations/Finance record. Poore rules RULE_BOOK.md §4 me.
- **Gates:** Har bade kaam me Guardian Angel (independent verify, veto) + Devil's Advocate (todne ki koshish). Single deployer. 3-Pause Gate (Sign In / Time Out / Sign Out). Founder Gates F1–F12 (spend, signup, publish, client promise, outreach, legal claim, naam/branding lock, production integration, AI-visuals policy, pricing, client data out, locked script change) — bina founder ki likhit haan ke kabhi nahi.
- **₹0 rule:** Sab free routes pehle; paid spend founder approval-gated. Ab tak ₹0 kharcha, koi client nahi, koi revenue nahi.

## 6. Current sach (ek nazar me)
- **DONE:** Pipeline v1 + 7 skills + tools benchmark PASS (sirf synthetic footage par); 20/20 ₹0 fixes; reference audits; domain knowledge; business setup blueprint; brand research; logo V1/V2/V3 directions.
- **REJECTED by founder:** N Ribbon brand system ("cheap"); Futuristic directions ("AI generated"). Dono pack me REJECTED label ke saath hain.
- **PENDING founder pick:** V3 logo, palette, font, pricing, AI-visuals policy.
- **BLOCKED:** Real pilot (founder clips nahi hain); apni live website nahi hai (PLANNED); system 90% ready on paper, 0% proven on real footage.

## 7. Roadmap (aage ka rasta)
1. Logo V3 pick → palette/font lock → final brand suite.
2. Founder clips → real pilot (2 versions) → independent QA → founder verdict.
3. Pilot pass → business setup launch order (Udyam, domain, website, WhatsApp, GBP) + pricing faisla.
4. Pehla client → full package delivery (activation phase-wise, honest live/setup status ke saath).
5. Har product ke baad system update — rules living hain, purani galti repeat = STOP + REJECT.

## 8. Pack ka map
- `README.md` — pack map + screenshot gallery.
- `01_Screenshots/` — 31 labelled screenshots + index.
- `02_Code/` — pipeline code, brand scripts, 7 skills (real files, zip nahi).
- `03_Project_Details/` — 51 documents (overview, decisions, rules, audits, templates).
- `04_ChatGPT_Audit_Prompt/` — external auditor ke liye taiyaar prompt.
