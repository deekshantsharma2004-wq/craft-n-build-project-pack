<!-- Original: /home/hatch/workspace/re-agency-constitution/FAILURE_AUDIT.md -->

# FAILURE AUDIT — Real Media Full System (Devil's Advocate)

**Date:** 2026-11-27 | **Auditor:** Muse (independent QA topi) | **Founder order:** "Poora system dekho — kahan fail ho sakta hai, kahan dikkat aa sakti hai, kahan galat hai, kahan bekaar hai — saare failure reasons jo business/result/quality ko down le ja sakte hain."
**Labels:** CONFIRMED = khud check kiya (file/code/live test) · RESEARCHED = file/source se padha · ANDAAZ = estimate, pakka number nahi · UNVERIFIED = saboot nahi mila.
**Rule:** Founder ke faislon ko galat nahi kaha gaya hai — sirf risk likha hai, faisla uska hai. Koi sugar-coating nahi.

**Live smoke tests (aaj khud chalaye):**
- `pipeline/qa_check.py --help` → chalta hai (exit 0). Sample par QA: specs PASS, licence log FAIL (sahi pakda). CONFIRMED.
- Sample reel ffprobe: 1080×1920, H.264, 30fps, AAC, 16.4s, −14.0 LUFS naapa gaya. CONFIRMED.
- `faster_whisper` + `av 15.1.0` + `scenedetect 0.7.3` import OK. CONFIRMED. Lekin saare modules ek saath import karne me 60s timeout lag gaya — is VM par tools dheere khulte hain. CONFIRMED.
- **Sabse bada saboot:** `pipeline/work/words.json` kehta hai ki asal pipeline test me **faster-whisper FAIL hua tha** (`metadata_errors`) aur captions **even-timing fallback** se bane. Matlab "end-to-end proven" wala test asal me primary tools ke bina chala tha. CONFIRMED (file me likha hai).

---

## 1. Readiness Table — har hissa kitna taiyaar hai

| Hissa | Status | Saboot |
|---|---|---|
| **Tools (install)** | PARTIAL | 6 tools venv me installed + L1 PASS synthetic par (BENCHMARKS). Lekin faster-whisper asal pipeline run me fail hua (words.json); auto-editor test ke time PATH par nahi tha; Hindi speech kabhi test nahi hua. |
| **Pipeline (edit system)** | PARTIAL | Synthetic footage par end-to-end chala (234s / 20s clip). Real footage par kabhi nahi chala. Grade presets UNTESTED, ducking UNTESTED, masking v1 me hai hi nahi, beat-sync (librosa) code me use hi nahi hota. |
| **Skills (7 RE skills)** | PARTIAL | 7 SKILL.md likhi hain, sab khud "RESEARCHED / UNTESTED" kehti hain. Kisi asal job par ek bhi use nahi hui. |
| **Rules (Rule Book ~185)** | READY (document) / RISK (amal) | RULE_BOOK.md 351 lines, QA_WATCHDOG 15K+, Mistake Register. Document taiyaar hai — lekin itne rules par amal karna hi ek failure point hai (§2 F-29). |
| **References** | READY | 20 videos + INDEX (KYUN LIYA/QUALIFICATION/SEEKH) + 6 audits + REFERENCE_LINKS. Ek reel (DZuK) ka audit baki hai. Trending list page-summary level ki hai, frame-audit nahi. |
| **Domain Knowledge** | PARTIAL | 5 files + 17 domain-decode files seeded hain. Sab RESEARCHED/AUDITED hai — apni kisi reel ka asal data (retention/views) hai hi nahi. |
| **Brand (naam/rang/font/logo)** | NOT READY | Naam FINAL (D-018) lekin clearance waive. Palette 3 options PROPOSED, logo bana hi nahi, brand font (Anton) machine par installed nahi, pipeline abhi bhi placeholder peela rang + Noto Sans use karta hai. 7 open decisions (BRAND_MOTION_SYSTEM §10). |
| **Team Roles** | PARTIAL | 7 roles kagaz par hain. Asal me ek hi Muse hai (alag topi) + zarurat par subagents. Watchdog ki "independence" sirf process hai, asal alag banda nahi. |
| **Legal / Compliance** | NOT READY | LEGAL_COMPLIANCE_REGISTER = checklist only, "NOTHING VERIFIED YET". RERA (Rajasthan), DPDP commencement, ASCI — kuch bhi official source par verify nahi hua. |
| **Business Model** | NOT READY | Koi client nahi, koi pricing nahi, koi pilot nahi, koi Instagram/WhatsApp/CRM setup nahi, koi lead funnel nahi. AGENCY_BLUEPRINT khud "PROPOSED — NOT APPROVED, NOT BUILT" hai. |
| **CGI / Under-Construction** | NOT READY | Research complete (UNDER_CONSTRUCTION_DOMAIN.md). Blender installed nahi, modeling skill unproven, Kaggle sirf practice (D-023), AI-visuals policy founder-gated. Progress-video format hi abhi sellable hai — wo bhi pilot ke bina nahi. |

**Saar: 0 READY (poori tarah), 6 PARTIAL, 4 NOT READY, 1 READY-document-only.** System kagaz par bahut bada hai, asal footage par abhi ek bhi cheez proven nahi hai.

---

## 2. Failure List — kahan, kyun, asar, chance, upaay

Chance = High / Medium / Low (andaaz hai, pakka number nahi).

### A. Technical failures

**F-01 — Render speed client ko jhootha vaada karwa degi**
- Kahan: Pipeline speed. 20s synthetic clip par 234s laga (~12x realtime). Synthetic content compress bhi aasan hota hai — asal 45s reel par isse zyada lagega (ANDAAZ: 10–30 min per render pass).
- Kyun: 1.5 shared CPU, GPU nahi. Har step (grade, caption burn, loudnorm 2-pass, export) alag encode karta hai.
- Asar: Quality (revision rounds slow) + Business (turnaround promise tootega).
- Chance: **High** (naapa hua number hai).
- Upaay: Pilot par asal samay naapo, phir hi turnaround bolo (RISK_REGISTER R-04 pehle se hai). Render passes kam karna v2 ka kaam hai — abhi koi upaay implemented nahi.

**F-02 — Hindi/Hinglish captions galat ya late aayenge**
- Kahan: faster-whisper small int8 — asal speech par kabhi test nahi hua; pipeline test me wo fail hua aur even-timing fallback chala (words.json CONFIRMED).
- Kyun: Hindi word-timing quality unknown; WhisperX Hindi alignment bhi UNVERIFIED (sourcing plan).
- Asar: Quality seedha girti hai — caption awaaz ke peeche bhagega ya shabd galat hoga. Sumit-style ka poora vaada hi caption sync hai.
- Chance: **High**.
- Upaay: Pilot ki pehli test yahi ho. Fallback (phrase captions + haath se 10–15 shabd check) plan me hai, lekin haath-wala check = Muse ka samay = slow.

**F-03 — av pin tootega to captions chup-chaap gir jayenge**
- Kahan: `av==15.1.0` pin. av 19 aate hi faster-whisper crash hua tha (ek baar ho chuka hai).
- Kyun: Venv rebuild / pip upgrade / dusri machine = pin gaya.
- Asar: Quality (fallback even-timing) — aur pata bhi nahi chalega kyunki fallback "graceful" hai, sirf log me likhta hai.
- Chance: **Medium**.
- Upaay: Pin BENCHMARKS me likha hai. Lekin koi requirements.txt / lockfile nahi hai (CONFIRMED — pipeline folder me nahi mila). Upaay abhi aadha hai.

**F-04 — Masking (text-behind-presenter) asal me uplabdh nahi hai**
- Kahan: rembg u2net = 5.3s/frame, 1.16 GB RAM (naapa gaya). 15s hook = 450 frames ≈ 40 min (ANDAAZ) + flicker ka risk. Pipeline v1 me masking hai hi nahi.
- Kyun: CPU-only. Sumit/DX7G ka sabse pehchan wala move yahi hai.
- Asar: Quality — reference jaisa hook nahi banega; founder/client ko "waisa nahi hai" lagega.
- Chance: **High** (v1 me to pakka nahi banega).
- Upaay: Segment-only (2–3s) + frame-skip jaise tareeke sochne padenge — abhi koi implemented upaay nahi.

**F-05 — Grade presets andaze ke number hain**
- Kahan: `grade.py` ke eq/curves values khud "UNTESTED-PRESET" kehte hain.
- Kyun: Asal footage par kabhi naapa nahi gaya.
- Asar: Quality — chehra narangi, aasmaan cyan, deewar peeli ho sakta hai → REJECT loop (har loop = ek aur slow render, F-01).
- Chance: **High**.
- Upaay: Pilot me 3 presets ko asal footage par benchmark karna hi upaay hai — abhi nahi hua.

**F-06 — Emphasis word galat shabd banega**
- Kahan: `captions.py` heuristic = phrase ka aakhiri ya sabse lamba shabd. Semantic nahi hai (code khud kehta hai).
- Kyun: "3 BHK sirf 95 lakh me hai" — sabse lamba shabd "lakh" ho sakta hai, "95" nahi.
- Asar: Quality — galat shabd bada/peela = amateur lagta hai, Sumit discipline toot-ti hai.
- Chance: **High**.
- Upaay: Manual emphasis marking (script me pehle se mark karna) — abhi pipeline me aisi suvidha nahi hai.

**F-07 — Ducking (music dabna) kaan se kabhi suna nahi gaya**
- Kahan: soundmix sidechain values UNTESTED-PRESET (README khud kehta hai).
- Kyun: Synthetic test me asal bolna tha hi nahi.
- Asar: Quality — music awaaz ko kha sakta hai ya pump kar sakta hai.
- Chance: **Medium**.
- Upaay: Pilot me founder ke kaan se check — abhi nahi hua.

**F-08 — Brand font machine par hai hi nahi**
- Kahan: Anton/Montserrat installed nahi (fc-list me sirf Noto Sans mila, CONFIRMED). Pipeline Noto Sans + placeholder peela (`&H0000FFFF`) use karta hai.
- Kyun: "No font downloads (₹0 rule)" — lekin OFL font download bhi ₹0 hai. Rule sahi hai, uska matlab galat lagaya gaya hai.
- Asar: Quality/Brand — caption look reference (bubble/kinetic) se milega hi nahi; peela rang teeno proposed palettes me se kisi ka nahi hai.
- Chance: **High** (abhi ki haalat).
- Upaay: OFL font download karke licence file rakhna — ₹0 me ho jayega. Abhi kiya nahi gaya.

**F-09 — Export bitrate target se neeche naapa gaya**
- Kahan: Synthetic par ~5.2 Mbps (target 8–12). README kehta hai asal footage par alag hoga — UNVERIFIED.
- Asar: Quality — Instagram compression ke baad dhundla lag sakta hai.
- Chance: **Medium**.
- Upaay: Pilot par ffprobe se naapna. qa_check.py bitrate check karta hi nahi (QA_WATCHDOG §3.1 me gap likha hai).

**F-10 — Ek hi machine, koi backup nahi**
- Kahan: Saara system ek VM par hai (venv 1.3 GB, disk 70 GB free, RAM 7.7 GB jisme ~1 GB free dekha gaya). rembg (1.16 GB) + whisper + render ek saath = RAM khatm ho sakti hai (ANDAAZ).
- Kyun: VM down / disk full / venv corrupt = poori agency band. Koi dusri machine nahi (2026-11-26 ko founder ko ye bataya bhi gaya tha).
- Asar: Business — delivery ruk jayegi.
- Chance: **Medium**.
- Upaay: Abhi koi upaay nahi. Kam se kam venv ka requirements lock + project files ka backup plan banna chahiye.

**F-11 — Beat-sync ka daawa hai, code me hai nahi**
- Kahan: librosa benchmark PASS hai lekin `pipeline/*.py` me librosa/beat ka koi use nahi (grep CONFIRMED). Cuts beat par nahi girenge.
- Asar: Quality — DX7G-style beat pacing nahi milegi.
- Chance: **High** (v1 me pakka).
- Upaay: v2 ka kaam. Abhi skills me beat-sync aise likha hai jaise hota ho — ye A2 (tested bolna) ke paas hai.

**F-12 — Silent fallback = chhupa hua quality drop**
- Kahan: Har step "gracefully degrade" hota hai aur sirf log me likhta hai. Test me auto-editor PATH par nahi tha, FFmpeg fallback chala — report me hai, lekin founder ko sirf final video dikhta hai.
- Asar: Quality — kamzor output "system chala" bolkar nikal sakta hai.
- Chance: **Medium**.
- Upaay: Watchdog ko fallback flags lazmi padhne chahiye — QA_WATCHDOG me ye check saaf nahi hai. Aadha upaay hai.

### B. Quality failures

**F-13 — AI-generated / generic look**
- Kahan: FFmpeg eq-grade + Noto Sans ASS captions + ek hi pipeline har client ke liye. Founder ne synthetic sample ko ek nazar me reject kar diya tha (2026-11-27 incident, register me darj).
- Kyun: References CapCut/gimbal/drone se bane hain; hum FFmpeg + phone se bana rahe hain. D-021 ka niyam ("AI nahi lagna chahiye") sabse mushkil niyam hai.
- Asar: Quality + Business — founder ka pehla verdict hi sab kuch hai; generic laga to pilot FAIL.
- Chance: **High**.
- Upaay: Brand-bound design (D-015) + founder verdict gate. Lekin brand abhi lock hi nahi hai (F-08) — upaay kagaz par hai.

**F-14 — Phone footage ki chhat (ceiling)**
- Kahan: DX7G/Karrar ka premium feel gimbal + drone + luxury ghar par tika hai (audits khud kehte hain). Founder phone se shoot karega.
- Asar: Quality — client reference dikha kar "aisa chahiye" bolega, hum "phone se itna hi hoga" bolenge. Expectation gap = dissatisfaction.
- Chance: **High**.
- Upaay: Shooting guide (re_shooting_guide) + sach bolna pehle se. Drone/gimbal hired operator ka rasta research me hai, setup nahi.

**F-15 — Ek hi template har client par = DigiBeez wala jaal**
- Kahan: Pipeline ek hi style (Sumit captions, ek grade, ek export) har video par lagata hai. DigiBeez audit me yahi kamzori mili thi — same template, kuch reels par 15–33 likes.
- Asar: Quality/Business — pehchan nahi banegi, har client ek jaisa lagega.
- Chance: **Medium**.
- Upaay: Version B (Muse direction) rule hai — lekin wo bhi isi pipeline se banega. Asli variety ka koi system abhi nahi.

**F-16 — Watchdog asal me alag banda nahi hai**
- Kahan: Builder aur Watchdog ek hi Muse hai (AGENTS.md khud kehta hai "alag topi"). Same model = same andhe kone (blind spots).
- Asar: Quality — galti dono ko nahi dikhegi. Synthetic-sample incident iska saboot hai: number-check pass tha, video bekaar tha, aur wo founder tak gaya.
- Chance: **Medium–High**.
- Upaay: Watch-before-send rule + full-watch + founder verdict. Ye upaay process hai, guarantee nahi.

### C. Legal failures

**F-17 — RERA position official source par verify hi nahi hua**
- Kahan: LEGAL_COMPLIANCE_REGISTER = "CHECKLIST ONLY, NOTHING VERIFIED YET". Rajasthan RERA ke niyam guides se hain (UNDER_CONSTRUCTION_DOMAIN khud kehta hai UNVERIFIED).
- Kyun: Client ke ad me galat disclosure/number/format = client par fine/complaint, hum par bharosa khatm.
- Asar: Business (sabse bada legal risk).
- Chance: **Medium** (galti hone ka), Asar: **Critical**.
- Upaay: Phase 2 compliance research plan me hai — abhi hua nahi. Tab tak koi client ad nahi jana chahiye (gate maujood hai, ye achhi baat hai).

**F-18 — Naam clearance waive hai (D-018)**
- Kahan: "Real Media" FINAL hai bina trademark/domain/handle jaanch ke. Naam generic hai — dusra haqdaar nikalne ka chance asal hai.
- Asar: Business — baad me rebrand = logo, handle, visiting card, sab badalna. Ye founder ka faisla hai; risk yahan sirf record hai.
- Chance: **Medium** (ANDAAZ — jaanch hui hi nahi, isliye pakka kuch nahi kaha ja sakta).
- Upaay: Founder ne jaanch mana ki hai. Kam se kam Instagram handle/domain ki khaali-hai-ya-nahi wali muft jaanch bhi abhi nahi hui — wo bhi founder ke "koi jaanch nahi" ke neeche hai.

**F-19 — Licence traps har kadam par hain**
- Kahan: rembg (sirf u2net; isnet/birefnet DIS5K, bria paid), Remotion (≤3 log free), XTTS weights (non-commercial), edge-tts (unofficial), Mixkit music ≠ SFX licence, Pixabay licence page blocked tha (direct verify nahi), freepresets.io (personal only), LUT packs (koi pack verify nahi).
- Asar: Legal — ek galat asset = takedown / client ka ad band / licence todna.
- Chance: **Medium**.
- Upaay: Licence log gate qa_check.py me hai (FAIL pakda gaya — achhi baat). Lekin log bharna manual hai; ek entry bhoolna = ya to FAIL (rukega) ya galat entry = chhupa risk.

**F-20 — CGI par "Artist's Impression" bhoolna**
- Kahan: Under-construction CGI renders. Label bhoolna = buyer ko gumrah karna (RERA risk).
- Asar: Legal/Business.
- Chance: **Medium** (jab CGI service shuru hogi tab).
- Upaay: Rule likha hai (D-022, UNDER_CONSTRUCTION §6). Abhi CGI service hai hi nahi — risk future ka hai.

**F-21 — Client data isolation bana hi nahi**
- Kahan: CAPABILITY_REGISTRY: "Client isolation / security = 1 Discovered, no workspace built". DPDP commencement bhi TO VERIFY.
- Asar: Legal/Business — ek client ka data dusre me gaya to bharosa + kanoon dono toote (C6).
- Chance: **Low abhi** (koi client hi nahi), **High baad me** agar bina design ke client le liya.
- Upaay: Onboarding se pehle design — plan me hai, bana nahi.

### D. Business failures

**F-22 — System ban gaya, customer ek bhi nahi**
- Kahan: 7 skills, pipeline, 185 rules, 49+ documents — aur 0 clients, 0 pilot, 0 pricing, 0 outreach. Founder ka goal ₹50 lakh / 6 mahine hai; abhi revenue path ka pehla kadam (pilot) hi nahi utha.
- Kyun: Build pehle, proof baad me — RISK_REGISTER R-01 khud ye kehta hai.
- Asar: Business — samay ja raha hai, paisa nahi aa raha.
- Chance: **High** (abhi ki haalat yahi hai).
- Upaay: Pilot hi upaay hai. Wo founder ke clips par atka hai (F-23).

**F-23 — Founder hi ekmatra bottleneck hai**
- Kahan: Founder = shooter + approver + client-contact + paisa-gate. Clips D-016 se "abhi nahi hain" par atke hain. Upar se uske exam forms aur dusre kaam bhi chalte hain (memory se pata hai).
- Asar: Business — founder busy = poori agency ruki. Muse kitna bhi taiyaar ho, shoot founder hi karega.
- Chance: **High**.
- Upaay: Shooting guide taiyaar hai taaki shoot aasan ho. Lekin samay founder ka hi lagega — iska koi technical upaay nahi hai.

**F-24 — Pilot pass ho bhi jaye to jayega kahan?**
- Kahan: Agency ka Instagram account nahi, WhatsApp Business nahi, Google Business Profile nahi, lead funnel/CRM nahi, landing page nahi. Instagram CLI par koi account linked nahi (download agent ne report kiya tha).
- Asar: Business — achha video ban kar bhi dabbe me pada rahega.
- Chance: **High** (abhi kuch setup nahi).
- Upaay: Setup founder ke steps hain (account banana, OTP) — abhi shuru nahi hue.

**F-25 — Pricing andhere me hai**
- Kahan: PITCHING.md me jaanboojh kar koi rakam nahi (F10 gate). Market benchmarks hain (progress video ₹9,999/mo NCR; CGI ₹24k–₹5L) lekin hamari cost-per-reel (CPU samay + Muse samay + revision rounds) kabhi naapi nahi gayi.
- Asar: Business — kam price = ghata (samay), zyada price = client bhagega. Dono andaze se honge.
- Chance: **Medium–High**.
- Upaay: Pilot par asal samay naapna hi upaay hai.

**F-26 — Scope phailta ja raha hai, pilot peeche hai**
- Kahan: Constitution 24 domains; ab under-construction CGI, CRM, ads, GBP, SEO sab "plan" me hain — jabki Phase 1 pilot (ek asal reel) abhi tak nahi bana. D-022 se CGI scope aur jud gaya.
- Asar: Business — dhyaan bant-ta hai, pehla paisa late hota hai.
- Chance: **High** (ho raha hai).
- Upaay: GO-SMALLER verdict aur phase gates kagaz par hain — lekin har nayi research unhe bypass kar deti hai kyunki "research" gate ke neeche nahi aati.

### E. Process failures

**F-27 — Rules itne zyada hain ki amal hi bojh ban jayega**
- Kahan: ~185 rules (RULE_BOOK) + 40 mistake codes + har effect par D-010 7-point check + har render par full-watch + har reference par 2 versions. Ek 30s reel par bhi ye sab lagao to kaam dinon me jayega aur tokens bhi bahut khayega — wahi token-wastage jisse founder bachna chahta hai.
- Asar: Business (speed) + Quality (rule-fatigue me check skip hoga).
- Chance: **High**.
- Upaay: D-014 kehta hai "jo rule kaam bigaade wo rule reject" — lekin kaunsa rule kab bigaad raha hai, ye naapne ka koi system nahi hai. Upaay aadha hai.

**F-28 — Documentation purani padti ja rahi hai (already dikh raha hai)**
- Kahan: PROJECT_STATUS + BRAND_MOTION_SYSTEM abhi bhi "name not final / working name" kehte hain jabki D-018 se naam FINAL hai (grep CONFIRMED). SKILL_REGISTRY "EMPTY REGISTRY" kehta hai jabki 6 tools installed hain. BENCHMARKS header "NO SCORES YET" kehta hai jabki table me 6 PASS hain. MASTER_FOLDER ki copies originals se peeche rahengi.
- Asar: Quality/Business — galat file padh kar galat faisla hoga; founder ko purani baat sach lagegi.
- Chance: **High** (ho chuka hai).
- Upaay: RULE_BOOK §9 me conflicts flag hain (CF1–CF6) — lekin sudharna "baki hai" par atka hai. Koi auto-sync nahi hai.

**F-29 — Two-version rule render samay doguna karti hai**
- Kahan: Har reference par Version A + Version B (constitution rule). F-01 ki speed ke saath ye pilot ko 2x slow karega.
- Asar: Business (samay).
- Chance: **Medium**.
- Upaay: Founder verdict ke baad ek version par aana — plan me hai, abhi dono banenge.

**F-30 — Subagent report bina dekhe aage badhna (D1)**
- Kahan: Ye galti ek baar ho chuki hai (synthetic sample founder tak gaya). Boss-audit rule hai, lekin har report ko khud khol kar dekhna samay leta hai — dabav me skip hoga.
- Asar: Quality/Business — galat cheez founder/client tak.
- Chance: **Medium**.
- Upaay: Watch-before-send rule (register me darj). Amal founder ke ek sawaal ("khud dekhoge?") ke baad aaya — matlab system khud nahi pakad paya tha.

### F. Platform failures

**F-31 — Instagram par hum hain hi nahi**
- Kahan: Koi agency account linked nahi; reference downloads yt-dlp se hue (research ke liye theek, lekin ye koi setup nahi hai). Safe-zone numbers RESEARCHED estimate hain, platform ke official nahi.
- Asar: Business — posting, insights, lead — kuch nahi hoga.
- Chance: **High** (abhi ki haalat).
- Upaay: Founder ko account banana/link karna padega — uska step hai, abhi hua nahi.

**F-32 — WhatsApp official route setup nahi hai**
- Kahan: Unofficial tools (Evolution API, WAHA) sahi REJECT hue — lekin official Meta Cloud API bhi setup nahi hai. Lead follow-up system (agency ka differentiator bola gaya tha) kagaz par hai.
- Asar: Business — video ke baad lead sambhalne ka koi system nahi.
- Chance: **High** (abhi ki haalat).
- Upaay: Official route ka setup founder-gated hai (number, verification) — shuru nahi hua.

### G. GPU / CGI failures

**F-33 — Kaggle par client ka kaam = terms todna**
- Kahan: Kaggle Terms: "personal, non-commercial use only, not on behalf of any third party" (UNDER_CONSTRUCTION §5, RESEARCHED). D-023 se Kaggle sirf practice hai — sahi faisla.
- Asar: Legal/Business — agar kabhi dabav me client render Kaggle par gaya to account band + terms violation.
- Chance: **Low** (rule saaf hai), Asar: **High**.
- Upaay: Rule darj hai. Client CGI ka asal rasta rented GPU hai (F-34).

**F-34 — Rented GPU = paisa + unproven skill**
- Kahan: RTX 4090 rent $0.34–0.89/hr (RESEARCHED snapshots); 30s walkthrough render ANDAAZ $1.5–13. Lekin asli kharcha modeling ka samay hai — aur hamari 3D modeling skill kabhi test nahi hui (UNVERIFIED). Eevee headless Kaggle par bhi UNVERIFIED.
- Asar: Business — client ko CGI ka vaada kiya to samay/kharcha dono andaze se phat sakte hain.
- Chance: **High** (agar abhi vaada kiya to).
- Upaay: Pehle Kaggle par practice test project karke asal samay naapo — abhi hua nahi.

**F-35 — Blender hi installed nahi hai**
- Kahan: Local VM par Blender missing (CONFIRMED, UNDER_CONSTRUCTION §1). Sweet Home 3D bhi install nahi (research me hai).
- Asar: CGI domain ka koi bhi format abhi local par shuru hi nahi ho sakta.
- Chance: **High** (abhi ki haalat).
- Upaay: Install karna free hai — bas kiya nahi gaya kyunki pilot pehle hai. Sahi kram yahi hai, lekin "CGI ready hai" bolna jhooth hoga.

---

## 3. Top 10 Sabse Khatarnak Failures (ranked)

1. **F-22 — System taiyaar, customer zero.** 49+ documents, 0 pilot, 0 client. Paisa aane ka rasta abhi bana hi nahi.
2. **F-23 — Founder bottleneck.** Shoot + approval + client — sab ek bande par. Wo busy = sab ruka.
3. **F-02 — Hindi captions untested.** Hamari pehchan (Sumit-style captions) hi sabse kamzor kadi hai; asal test me whisper fail hua tha.
4. **F-13 — AI/generic look.** Founder ek nazar me reject kar chuka hai ek baar; pilot par wahi risk sabse bada hai.
5. **F-17 — RERA unverified.** Ek galat ad claim client ko legal musibat me daal sakta hai — asar Critical hai.
6. **F-01 — Render speed.** 12x realtime synthetic par; revision rounds ke saath delivery dinon me jayegi.
7. **F-24/F-31/F-32 — Distribution zero.** Instagram, WhatsApp, CRM — kuch setup nahi; achha video bhi kahin nahi jayega.
8. **F-04 — Masking unavailable.** Reference ka signature move v1 me hai hi nahi (5.3s/frame).
9. **F-27 — Rule bojh.** 185 rules + har effect par 7-point check = speed aur tokens dono ka nuksan; amal me skip hoga to rules ka matlab hi khatm.
10. **F-18 — Naam clearance waive.** Baad me rebrand ka kharcha — founder ka faisla hai, risk record hai.

---

## 4. Bekaar / Kamzor Cheezein — jo hai lekin kaam ki nahi ya bojh hai

1. **MASTER_FOLDER ki copies** (436K) — originals ki nakal; har badlav par purani padti hain. Ek hi sach ki do jagah = takraav pakka (F-28 me dikh bhi raha hai).
2. **Ek hi knowledge 3–4 jagah** — domain decode (17 files) + domain_knowledge (5 files) + skills (7 files) + EDITING_DOMAIN_MAP (32K). Ek baat sudharo to 4 jagah sudharna padega; koi nahi karega.
3. **SKILL_REGISTRY.md** — "EMPTY REGISTRY" kehta hai jabki tools installed hain. Galat jaankari dene wali file, bekaar se bhi buri hai.
4. **Scratch kachra** — `deephomes-search-raw.xml` (200K), `enriched-DfRAkn4xIZy.json`, `thumb-*.jpg`, `references_videos/_excluded/` ki 5 reject videos, `pipeline/work/` ke purane renders. Kaam ke nahi, jagah aur dhyaan khate hain.
5. **BENCHMARKS ke L4/L5 levels** — "usable deliverable" aur "business outcome" naapne ka system hai, lekin naapne ko abhi kuch hai hi nahi. Kagazi bojh.
6. **AGENCY_BLUEPRINT + PROJECT_MASTER_SPEC + MASTER_CONSTITUTION (pointer)** — teen overlapping "bade plan" wale documents, teeno PROPOSED. Ek hi kaafi tha.
7. **qa_check.py ka safe-zone check** — hamesha "MANUAL-CHECK-REQUIRED" deta hai. Sach hai, lekin iska matlab hai automated QA kabhi poora PASS de hi nahi sakta — founder ko ye pehle se pata hona chahiye.
8. **Caption emphasis peela rang** — placeholder hai jo teeno brand palettes me se kisi se nahi milta. Brand lock ke baad ye badalna padega; tab tak har test video "off-brand" dikhega.
9. **DZuK_mjN_JL reference** — download ho gaya, audit nahi hua, INDEX me UNVERIFIED pada hai. Founder ne bheja tha — aadha kaam.
10. **Trending list ke "DEKHA" labels** — page-summary verification hai, frame-by-frame audit nahi. List khud ye kehti hai (achhi baat), lekin iska matlab hai techniques "summary se confirm" hain — asal edit khol kar nahi dekha gaya.

---

## 5. Workload Readiness — kal founder clips de de to kya chalega, kya atkega

Pilot ka rasta step-by-step (rukawat ke saath):

| Step | Kya hoga | Atkega kahan |
|---|---|---|
| 1. Brief + claims confirm | Founder/client se likhit me price/location/RERA | **Atkega** — client hi nahi hai; pilot ke liye founder ko khud facts confirm karne padenge. Bina confirm price screen par nahi jayega (gate sahi hai). |
| 2. Shoot | Founder phone se shoot karega (guide taiyaar hai) | **Atkega** — founder ka samay (F-23). Guide RESEARCHED hai, asal shoot par test nahi. |
| 3. Ingest + scenes | Pipeline chalega | Chalega — synthetic par proven hai. Asal footage par pehli baar hoga. |
| 4. Autocut | auto-editor ya FFmpeg fallback | **Aadha atkega** — auto-editor PATH fix karna padega warna fallback chalega (F-12). |
| 5. Captions | faster-whisper Hindi timing | **Sabse bada atkav** — pehli baar asal Hindi speech; fail/late hua to even-timing fallback + haath se check (F-02, F-06). |
| 6. Masking hook | Text-behind-presenter | **Nahi chalega** — v1 me hai hi nahi (F-04). Hook bina masking ke banana padega. |
| 7. Grade | 3 presets me se ek | **Atkega** — preset asal footage par pehli baar; galat laga to tune + re-render (F-05, F-01). |
| 8. Sound mix | Ducking + loudnorm | Loudnorm chalega (proven). Ducking kaan se check karna padega — founder ka kaan lagega (F-07). Music licence-clean source se lena padega + log entry. |
| 9. Export | 1080×1920 H.264 | Chalega — proven hai. Bitrate naapna padega (F-09). |
| 10. QA | qa_check.py + watchdog full-watch | Script chalega; licence log bharna padega warna FAIL (sahi hai). Full-watch = Muse frames nikaal kar dekhega. |
| 11. Founder verdict | Video founder ko jayega | **Asli pariksha** — AI/generic laga to REJECT (F-13). Font Noto Sans + peela rang brand se nahi milega (F-08) — verdict se pehle font fix karna samajhdari hogi. |
| 12. Client tak | — | **Nahi jayega** — client hai hi nahi, Instagram/WhatsApp setup nahi (F-24). Pilot ka kaam sirf founder ko pass karna hai. |

**Seedha saar:** Kal clips aayein to pipeline chalegi, lekin captions (Hindi timing), masking (nahi hai), grade (untested) aur font/brand (lock nahi) — ye 4 jagah pilot ko dheema aur kamzor karengi. Pehla pilot "system chalta hai" prove karega, "premium hai" shayad nahi — ye founder ko pehle se pata hona chahiye.

---

## 6. Auditor ki aakhiri baat (brutal truth)

System ki sabse badi taakat uski imaandari hai — har file khud "UNTESTED/UNVERIFIED" kehti hai, licence traps pakde gaye hain, gates sahi jagah hain. Sabse badi kamzori ye hai ki **taiyaari kagaz par 90% hai aur asal footage par 0% hai.** Ek asal pilot (ek property, ek reel, founder ka verdict) is poori list ke aadhe failures ko ya to khatm kar dega ya sach saamne la dega. Usse pehle aur research/documents banana = F-26 (scope creep) ko badhana hai.

*Ye audit founder ke faislon par sawaal nahi hai — D-018 (naam), D-023 (Kaggle practice) jaise faisle uske hain; yahan sirf unke risk likhe hain.*
