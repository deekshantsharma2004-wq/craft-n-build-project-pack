<!-- Original: /home/hatch/workspace/re-agency-constitution/FAILURE_SOLUTIONS.md -->

# FAILURE SOLUTIONS — Real Media (35 Failures ke Jawab)

**Date:** 2026-11-27 | **Source:** FAILURE_AUDIT.md (F-01..F-35) | **Founder order:** "Jitne bhi 35 failure bataye hain, inko avoid kaise karna hai, benchmark dekhte hue sabke solution bata do — aur jinka solution nahi nikle, unko list karke de do."
**Labels:** CONFIRMED = khud check kiya · RESEARCHED = file/source se · ANDAAZ = estimate · UNVERIFIED = saboot nahi.
**Gates (RULE_BOOK F1–F12 / D-017):** ₹0/free-only; paisa, publish, client-contact, promise = founder ki haan bina nahi. Koi solution in gates ko todta nahi hai.
**Status matlab:** **ABHI** = Muse khud abhi kar sakta hai (₹0, founder ka kaam nahi) · **PILOT** = pehle asal pilot par hoga/test hoga · **FOUNDER** = founder ke faisle/step par atka hai.

**Har failure me 5 cheezein:** (a) Solution — concrete steps · (b) Benchmark — "fix ho gaya" ka naapne layak matlab · (c) Kaun karega · (d) Cost · (e) Status.

---

## A. Technical failures

### F-01 — Render speed (12x realtime synthetic par)
- **(a) Solution:** (1) Pipeline ke alag-alag encode passes ko ek hi **FFmpeg filter graph** (ek hi pass me saare badlav) me jodo — abhi grade, caption burn, loudnorm, export sab alag encode karte hain; ek pass = samay seedha ghatega. (2) Pehle **proxy render** (chhoti quality wala test render, 540p) par poori reel check karo; pass ho tabhi final 1080p render — galat final render dobara karne ka wastage khatm. (3) Pilot par asal samay naapo aur turnaround (delivery ka samay) usi naape hue number se bolo, andaze se kabhi nahi.
- **(b) Benchmark:** Asal 30–45s reel ka final render samay naapa jaye aur file me likha jaye; proxy-check ke baad final render ek hi baar me nikle (re-render rate = 0/1 pilot par). Turnaround promise = naapa gaya samay × 1.5 buffer se zyada kabhi nahi.
- **(c) Kaun:** Muse (pipeline v2 ka kaam).
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** (single-pass + proxy) + **PILOT** (asal samay naapna).
- **Sach:** CPU ki physics nahi badlegi — speed ka ek hissa hamesha rahega (dekho §2, No-Solution list). Ye solution usey kam karega, khatm nahi.

### F-02 — Hindi/Hinglish captions galat ya late
- **(a) Solution:** (1) Pilot se pehle ek chhota **speech test** chalao: founder ki awaaz ki 30–60s Hindi/Hinglish recording (ya koi licence-clean Hindi sample) par faster-whisper chalao aur **word-timing error** (har shabd kitna late/early aaya, milliseconds me) naapo. (2) Agar error zyada ho to dusra option same test par chalao — **sherpa-onnx forced alignment** (har shabd ka exact time nikaalne wala tool, GITHUB_RESOURCES me KEEP hai) ya WhisperX — jo top score kare wahi use hoga (D-003 benchmark rule). (3) Jo shabd phir bhi galat hon, unke liye haath se check wala step (pilot par sirf 10–15 sabse important shabd: price, BHK, location, number).
- **(b) Benchmark:** 3 alag Hindi clips par test; caption shabd awaaz se **±200ms** ke andar aaye (andaaz nahi — naapa jaye); price/number/BHK jaise critical shabd **100% sahi** (ek bhi galat = fail). Test ka result BENCHMARKS.md me darj ho.
- **(c) Kaun:** Muse (test + tool benchmark). Founder ka sirf ek chhota step: apni awaaz ki 1-minute recording dena (phone se) — ya licence-clean sample se bhi chalega.
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** (speech test) — pilot se pehle hi ho sakta hai, clips ka wait nahi.

### F-03 — av pin tootega to captions chup-chaap gir jayenge
- **(a) Solution:** (1) **requirements lockfile** banao (har tool ka exact version ek file me band) taaki venv dobara bane to wahi versions aayein. (2) Pipeline shuru hone par **version check** lagao — av ka version galat ho to pipeline ruk jaye aur saaf error de, chup-chaap fallback na chale. (3) Fallback chale to final report me bade aksharon me "FALLBACK CHALA" likha aaye (F-12 se judta hai).
- **(b) Benchmark:** Lockfile maujood ho; galat av version par pipeline **ruk kar** error de (test karke dikhaya jaye); koi bhi run bina version-log ke na nikle.
- **(c) Kaun:** Muse.
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** — poora solution, aaj hi ho sakta hai.

### F-04 — Masking (text-behind-presenter) uplabdh nahi (5.3s/frame)
- **(a) Solution (aadha):** (1) Masking sirf **2–3 second ke hook segment** par lagao (poori reel par nahi) — 90 frames ≈ 8 minute (ANDAAZ, 5.3s/frame se). (2) **Frame-skip** (har dusra frame process karke beech wala andaze se bharna) try karo — samay aadha, quality test karni hogi. (3) Hook ka design aisa rakho ki masking ke bina bhi kaam chale (text presenter ke side me, peeche nahi) — taaki masking fail ho to hook mare nahi.
- **(b) Benchmark:** 3s hook segment ka masking samay naapa jaye; edge par **flicker** (kinare ka kaanpna) founder ko dikhe nahi — full-watch me pass; segment ka kul samay 10 minute se neeche (ANDAAZ target, naap kar pakka hoga).
- **(c) Kaun:** Muse.
- **(d) Cost:** ₹0 (CPU par). Poori reel masking chahiye to GPU rent lagega — founder-gated paisa.
- **(e) Status:** **ABHI** (segment-only tareeka banana) + **PILOT** (asal presenter par test).
- **Sach:** Poori-reel masking CPU par realistic nahi hai — ye hard limit hai (dekho §2).

### F-05 — Grade presets andaze ke number
- **(a) Solution:** Pilot ki asal footage par teeno presets chalao, har ek ke frames nikaal kar side-by-side rakho, founder se ek pasand karwao, phir usi preset ke numbers ko asal footage ke hisaab se tune karo (skin tone, aasmaan, deewar — teeno check). Jo preset pass ho, usi ke numbers "TESTED" label ke saath file me lock karo.
- **(b) Benchmark:** Ek hi asal clip par 3 presets ke frames; founder ek ko chune; chehre ka rang natural lage (narangi nahi) — founder verdict hi benchmark hai (D-004/D-005). Chuna hua preset BENCHMARKS.md me "TESTED on real footage, date" ke saath darj ho.
- **(c) Kaun:** Muse (test) + Founder (ek nazar me pasand — 2 minute ka kaam).
- **(d) Cost:** ₹0.
- **(e) Status:** **PILOT** — asal footage bina nahi hoga.

### F-06 — Emphasis word galat shabd banta hai
- **(a) Solution:** Heuristic (sabse lamba shabd) hatao. Script/brief me pehle se **emphasis marking** rakho — jo shabd bada/peela hona hai (price, BHK, location, number) wo script me mark hoga, pipeline wahi uthayegi. Mark na ho to koi shabd bada nahi hoga (galat bada hone se behtar hai koi bada na ho).
- **(b) Benchmark:** Test script par pipeline wahi shabd bada kare jo mark kiya gaya tha — 10/10 marked shabd sahi, 0 galat emphasis. Test synthetic script par abhi chal sakta hai.
- **(c) Kaun:** Muse (code) + Founder/brief dene wala (script me mark karna — Muse brief format me ye column jodega).
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** — poora solution.

### F-07 — Ducking (music dabna) kaan se suna nahi gaya
- **(a) Solution:** Pilot par ek 20s ka test clip banao jisme asal bolna + music dono hon; ducking ke 2–3 settings (music kitna dabe) alag-alag render karke founder ko sunao; jo setting awaaz ko saaf rakhe aur music ko "pump" (upar-neeche uchhalna) na karaye, wahi lock karo.
- **(b) Benchmark:** Founder ke kaan se pass — bolna har shabd saaf sunai de, music peeche rahe. Loudness **−14 LUFS** naapa jaye (pehle se proven hai). Setting numbers file me "TESTED" darj hon.
- **(c) Kaun:** Muse (test renders) + Founder (sun kar haan/na — 2 minute).
- **(d) Cost:** ₹0.
- **(e) Status:** **PILOT** (asal bolna chahiye).

### F-08 — Brand font machine par hai hi nahi
- **(a) Solution:** **OFL** (muft licence wala) fonts download karo — Anton + Montserrat ExtraBold (BRAND_MOTION_SYSTEM me proposed hain) — licence file saath rakho, licence log me entry karo, pipeline ko Noto Sans ki jagah in par chalao. Placeholder peela rang hata kar proposed palette ka rang lagao (palette final founder karega, tab tak ek proposed palette default rahega aur "PROPOSED" label lagega).
- **(b) Benchmark:** fc-list me dono fonts dikhein; caption test frame me naya font render ho (frame nikaal kar khud dekha jaye — U20 rule); licence log entry maujood ho.
- **(c) Kaun:** Muse. Font ka final lock founder ke 7 brand decisions me hai — download abhi ho sakta hai, lock baad me.
- **(d) Cost:** ₹0 (OFL = muft, commercial allowed).
- **(e) Status:** **ABHI** — poora solution.

### F-09 — Export bitrate target se neeche
- **(a) Solution:** (1) qa_check.py me **bitrate check** jodo (abhi gap hai) — 1080×1920 reel ke liye target band (8–12 Mbps) se neeche ho to FAIL. (2) Export setting me **CRF** (quality number) aisa rakho ki asal footage par bitrate target me aaye; pilot par ffprobe se naapo.
- **(b) Benchmark:** qa_check.py bitrate FAIL/PASS sahi de (test file par prove ho); pilot reel ka bitrate 8–12 Mbps band me naapa jaye.
- **(c) Kaun:** Muse.
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** (check jodna) + **PILOT** (asal number naapna).

### F-10 — Ek hi machine, koi backup nahi
- **(a) Solution (aadha):** (1) Lockfile (F-03) + ek **rebuild script** — venv toot jaye to ek command se wapas ban jaye. (2) Project files ka **backup** — MASTER_FOLDER aur asal files Google Drive par pehle se hain; pipeline code + venv recipe bhi Drive par rakho. (3) RAM wala risk: bhaari tools (rembg + whisper) ek saath kabhi na chalao — pipeline me sequence pakka karo (ek khatm, tab dusra).
- **(b) Benchmark:** Rebuild script se fresh venv ban kar smoke test pass ho (qa_check chale); Drive par code+recipe ki copy maujood ho; pipeline log me do bhaari tools ek saath chalte kabhi na dikhein.
- **(c) Kaun:** Muse.
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** (mitigation).
- **Sach:** Dusri machine nahi hai — VM hi band ho jaye to kaam rukega. Iska poora solution nahi hai (dekho §2).

### F-11 — Beat-sync ka daawa hai, code me hai nahi
- **(a) Solution:** librosa (pehle se benchmark PASS: 117.5 vs 120 BPM, 19/20 beats) ko pipeline me jodo — music ke beats nikaalo, cuts ko sabse kareeb wale beat par rakho (voice-led rule: shabd pehle, beat dusra — reference reel ka yahi pattern tha). Skills me jahan beat-sync "hota hai" likha hai, wahan sach likho jab tak code na bane (U3 rule).
- **(b) Benchmark:** Test music par cuts beat se **±100ms** ke andar girein (naapa jaye); synthetic test pehle, asal music pilot par. Result BENCHMARKS.md me darj ho.
- **(c) Kaun:** Muse.
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** (code jodna + synthetic test) + **PILOT** (asal music par pakka karna).

### F-12 — Silent fallback = chhupa hua quality drop
- **(a) Solution:** Har pipeline step apna status ek **run-report** me likhe (PASS / FALLBACK / FAIL). Watchdog (qa_check.py) run-report padhe — koi bhi FALLBACK ho to QA result "PASS" nahi, **"PASS-WITH-FALLBACK"** aaye aur founder ko jaane wali report me saaf dikhe ki kaun sa step fallback chala. Bina run-report ke QA aage hi na badhe.
- **(b) Benchmark:** Jaaan-bujh kar ek step fail karke test karo (jaise auto-editor PATH se hatao) — QA use pakde aur report me dikhaye. Ye test abhi chal sakta hai.
- **(c) Kaun:** Muse.
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** — poora solution.

---

## B. Quality failures

### F-13 — AI-generated / generic look
- **(a) Solution (aadha):** (1) Brand lock hote hi (font F-08 + palette + motion rules) har output ek hi pehchan me bane — generic template look wahi se marega. (2) Pilot par **Version A vs B** dono banao; jo zyada "insaan ke haath ki" lage wahi direction pakki karo. (3) Har output par U20 (khud poora dekhna) + founder verdict gate — generic laga to REJECT, wajah likhi jayegi aur wahi wajah agle version me fix hogi (self-improvement loop).
- **(b) Benchmark:** Founder ka verdict hi benchmark hai — pilot reel ko wo "AI lag raha hai" bole to FAIL, "ye chalega" bole to PASS. Isse zyada pakka naap is cheez ka hota hi nahi — jhootha number nahi banaya jayega.
- **(c) Kaun:** Muse (banana + khud dekhna) + Founder (verdict).
- **(d) Cost:** ₹0.
- **(e) Status:** **PILOT**.
- **Sach:** "AI nahi lagega" ki guarantee koi nahi de sakta — ye founder ki aankh ka faisla hai. Solution sirf chance kam karta hai (dekho §2).

### F-14 — Phone footage ki chhat (ceiling)
- **(a) Solution:** **Koi solution nahi hai** — phone se drone/gimbal wala premium feel nahi aayega, ye physics hai. Mitigation: (1) Shooting guide se phone footage ka best nikalo (light, stability, angles — guide taiyaar hai). (2) Client ko pehle din sach bolo: "reference drone se bana hai; phone se ye milega" — expectation pehle set ho to dissatisfaction nahi hota. (3) Bade project par hired drone/gimbal operator ka rasta (research me hai) — paisa founder/client gate se.
- **(b) Benchmark:** Mitigation ka naap: pilot footage guide ke hisaab se shoot ho (checklist tick); client brief me "phone footage" saaf likha ho — baad me "aisa kyun nahi bana" wala jhagda na ho.
- **(c) Kaun:** Founder (shoot) + Muse (guide + sach bolna).
- **(d) Cost:** ₹0 (guide wala hissa). Drone hire = paisa, gated.
- **(e) Status:** **PILOT** (mitigation).

### F-15 — Ek hi template har client par (DigiBeez wala jaal)
- **(a) Solution:** Ek template ki jagah **3 style variants** banao (jaise: Sumit-style bubble captions / Karrar-style title-card cinematic / OC-style hero-word) — har client ko uski property aur audience ke hisaab se ek variant mile. Har variant ka caption style, grade aur hook alag ho. Naya client = purane client se alag dikhe, ye check QA me jodo.
- **(b) Benchmark:** 3 variants ek hi test clip par banein aur frames me saaf alag dikhein (khud dekh kar confirm — U20). Har client ki file me "kaun sa variant" darj ho.
- **(c) Kaun:** Muse (variants banana) + Founder (pilot par pasand).
- **(d) Cost:** ₹0 (samay lagega — 3 variants = 3 guna test renders; F-01 ki speed ke saath ye pilot ke baad ka kaam hai).
- **(e) Status:** **PILOT ke baad** — pehle ek variant pilot par pass ho, phir variants.

### F-16 — Watchdog asal me alag banda nahi hai
- **(a) Solution:** **Poora solution nahi hai** — builder aur checker ek hi Muse (ek hi model) hai; same blind spots rahenge. Mitigation jo pehle se hai aur sakht hoga: (1) U20 watch-before-send (frames nikaal kar khud dekhna) har output par, bina exception. (2) QA hamesha **alag pass** me hoga — render ke turant baad nahi, checklist (QA_WATCHDOG) khol kar ek-ek point tick karke. (3) Founder verdict final gate hai — Muse ki PASS founder ki haan nahi hai. (4) Jo galti ek baar founder ne pakdi, wo regression test banegi (register me hai).
- **(b) Benchmark:** Mitigation ka naap: har founder-bound output ke saath frame-check ka saboot (frames folder + checklist) maujood ho; bina iske kuch founder ko na jaye. Ek bhi bina-check output gaya = rule toota, record hoga.
- **(c) Kaun:** Muse.
- **(d) Cost:** ₹0 (samay lagta hai — har reel par full-watch ka samay budget me rahega).
- **(e) Status:** **ABHI** (mitigation sakht karna).

---

## C. Legal failures

### F-17 — RERA position official source par verify nahi
- **(a) Solution:** (1) Rajasthan RERA ki **official website** (rera.rajasthan.gov.in) aur RERA Act ke ad/disclosure wale sections khol kar padho — agent registration, ad me RERA number/disclaimer ke niyam, "artist's impression" label. (2) LEGAL_COMPLIANCE_REGISTER ko checklist se badal kar **verified rules** wali file banao — har rule ke saath official source ka link + date. (3) Jo baat official source par saaf na mile, wahan "UNVERIFIED — vakil se poochhna hoga" likho; andaza nahi.
- **(b) Benchmark:** Register ki har line ke saath official source link + padhne ki date ho; koi line bina source ke "pakki" na likhi ho. Client ad jaane se pehle register ke saare points tick hon — ye gate qa_check me jodein.
- **(c) Kaun:** Muse (official sources padhna). **Sach:** Muse vakil nahi hai — final legal salaah ke liye vakil lagega, wo founder-gated paisa hai. Research se risk kam hoga, khatm nahi.
- **(d) Cost:** ₹0 (research). Vakil = paisa, gated.
- **(e) Status:** **ABHI** (official-source research).

### F-18 — Naam clearance waive hai (D-018)
- **(a) Solution:** **Koi solution nahi hai** — founder ne jaanch mana ki hai ("koi jaanch wagera nahi karni"), ye uska faisla hai aur Muse use badlega nahi. Mitigation: (1) Naam par **kharcha kam rakho** jab tak agency chal na pade — logo/visiting card/website par bada paisa naam ke liye na lage, taaki kal rebrand karna pade to nuksan kam ho. (2) Brand assets aise banao ki naam badalna aasan ho (naam alag layer me, design naam ke bina bhi chale).
- **(b) Benchmark:** Mitigation ka naap: naam se juda kharcha abhi ₹0 rahe; logo/brand files me naam editable layer me ho.
- **(c) Kaun:** Founder ka faisla (record hai) + Muse (mitigation).
- **(d) Cost:** ₹0.
- **(e) Status:** **FOUNDER** — risk accept kiya gaya hai. Agar founder kabhi bole to jaanch usi din hogi.

### F-19 — Licence traps har kadam par
- **(a) Solution:** (1) Ek **pre-cleared asset library** banao — fonts, music, SFX, icons, LUTs jo pehle se licence-verify ho chuke hain (GITHUB_RESOURCES + sourcing plan se) — naya asset library ke bahar se aaye to pehle licence page khol kar log entry, tab use. (2) Licence log ko qa_check.py me **lazmi** rakho (pehle se FAIL pakadta hai — achhi baat, use sakht rakho). (3) Har asset ki entry me: naam, source link, licence ka naam, commercial Y/N, date.
- **(b) Benchmark:** Library ke har asset ki log entry maujood ho; bina entry wala asset pipeline me ghuse hi na (qa FAIL de — test karke prove ho). Ek bhi asset bina log ke final video me na ho.
- **(c) Kaun:** Muse.
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** (library banana) + **PILOT** (asal use par test).
- **Sach:** Licence trap kabhi poori tarah khatm nahi hoga — har naya asset naya risk hai. Solution use pakadne layak banata hai, gayab nahi karta.

### F-20 — CGI par "Artist's Impression" bhoolna
- **(a) Solution:** CGI template me label **baked-in** rakho (template ka hissa, alag se yaad rakhne wali cheez nahi) — har CGI frame ke neeche "Artist's Impression" + RERA number ki jagah pehle se bani ho. Template bina label ke render hi na ho. QA checklist me ye point critical-fail (U33) me rakho.
- **(b) Benchmark:** Test render me label har CGI frame par dikhe (frame nikaal kar khud dekha jaye); label gayab ho to QA FAIL de (test karke prove ho).
- **(c) Kaun:** Muse (template jab CGI kaam shuru ho).
- **(d) Cost:** ₹0.
- **(e) Status:** **PILOT ke baad** — CGI service abhi hai hi nahi; template CGI ke pehle test project ke saath banega.

### F-21 — Client data isolation bana nahi
- **(a) Solution:** Pehla client lene se **pehle** design pakka karo: har client ka alag folder (naam se), uska data (clips, script, numbers) usi folder me; dusre client ke kaam me pehle ka kuch nahi jayega (U17 pehle se rule hai — ab use folder structure me badlo). Client ke facts (price, RERA number) sirf usi ki brief file se aayenge, yaad-dasht se nahi.
- **(b) Benchmark:** Client folder template maujood ho (brief, clips, renders, licence log, delivery — alag-alag); test me do nakli client folders bana kar check ho ki ek ka data dusre me nahi gaya (khud check karke record).
- **(c) Kaun:** Muse (design + template). DPDP ki legal baat F-17 ki research me aayegi.
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** (design/template) — client aane se pehle taiyaar rahega.

---

## D. Business failures

### F-22 — System ban gaya, customer ek bhi nahi
- **(a) Solution:** **Technical solution nahi hai** — ye business ka sawaal hai, code ka nahi. Rasta sirf ek hai: (1) Pilot banao (founder ke clips par) → (2) founder pass kare → (3) wahi pilot sample ban kar pehle client ke paas jaye (client-contact founder-gated hai). Iske alawa koi shortcut nahi hai — aur research/documents banana iska ilaaj nahi hai (F-26).
- **(b) Benchmark:** Pilot reel founder-pass ho (verdict record me); uske baad pehle client ko sample jaane ki tareekh record ho. Revenue ka pehla number (₹) hi asal benchmark hai — usse pehle sab taiyaari hai, result nahi.
- **(c) Kaun:** Founder (clips + client haan) + Muse (pilot banana).
- **(d) Cost:** ₹0 (pilot). Client outreach founder ki haan se.
- **(e) Status:** **FOUNDER** (clips par atka — D-016).

### F-23 — Founder hi ekmatra bottleneck
- **(a) Solution:** **Koi solution nahi hai** — shoot founder hi karega, approval founder hi dega; ye uske business ka design hai. Mitigation: (1) Shoot ko **batch** karo — ek baar me 3–4 properties ke clips, taaki founder ka ek din kai hafton ka kaam de. (2) Shooting guide ko ek-page checklist bana do (phone par khule) taaki shoot me sochna na pade. (3) Muse apna hissa pehle se taiyaar rakhe (script, shot-list, brief format) taaki founder ka samay sirf shoot + verdict me lage.
- **(b) Benchmark:** Mitigation ka naap: ek shoot session me kitne usable clips aaye (ginti record ho); founder ka kul samay per reel naapa jaye aur kam hota jaye.
- **(c) Kaun:** Founder (shoot) + Muse (taiyaari).
- **(d) Cost:** ₹0.
- **(e) Status:** **PILOT** (mitigation).

### F-24 — Pilot pass ho bhi jaye to jayega kahan (distribution zero)
- **(a) Solution:** Muse abhi **setup checklist** bana de: agency Instagram account (naam, bio, profile photo — brand lock ke baad), WhatsApp Business (official route), Google Business Profile, ek simple lead form/CRM sheet. Account banana aur OTP dalna founder ke steps hain — Muse har step ko ek-line me taiyaar rakhe taaki founder ko sirf tap karna pade.
- **(b) Benchmark:** Checklist taiyaar ho (har step: kya karna hai, kahan tap karna hai); pilot pass hone ke din se 1 hafte ke andar teeno accounts live hon (founder ke steps ke baad).
- **(c) Kaun:** Muse (checklist) + Founder (account/OTP steps).
- **(d) Cost:** ₹0 (accounts muft hain).
- **(e) Status:** **ABHI** (checklist) + **FOUNDER** (accounts banana).

### F-25 — Pricing andhere me hai
- **(a) Solution:** Pilot par **cost-per-reel** naapo: render samay + Muse ka kaam samay + revision rounds + founder ka shoot samay. Market benchmarks pehle se file me hain (progress video ₹9,999/mo NCR — DEKHA; CGI packages ₹24k–₹5L — RESEARCHED). Naapi hui cost + market rate mila kar 2–3 pricing options banao; final price founder chune (F10 gate).
- **(b) Benchmark:** Pilot ki cost-per-reel ek number me naapi jaye (samay × andaaz rate — rate ANDAAZ label ke saath); pricing options founder ke saamne market saboot ke saath rakhe jayein. Bina naape price bolna = fail.
- **(c) Kaun:** Muse (naapna + options) + Founder (final price).
- **(d) Cost:** ₹0.
- **(e) Status:** **PILOT**.

### F-26 — Scope phailta ja raha hai, pilot peeche hai
- **(a) Solution:** **Scope freeze rule** lagao: pilot pass hone tak koi naya domain/service research nahi — jo hai (editing pilot) wahi pehle. Nayi baat aaye to "pilot ke baad" wali list me jaye, abhi kaam nahi. Ye rule founder ko approve karna hoga kyunki nayi research ke order founder se hi aate hain — Muse sirf yaad dilayega: "ye pilot ke baad wala hai."
- **(b) Benchmark:** Pilot pass hone tak nayi research files ki ginti = 0 (jo pehle se chal rahi hain wo band hon). Pilot ki tareekh hi benchmark hai.
- **(c) Kaun:** Founder (faisla) + Muse (yaad dilana + list rakhna).
- **(d) Cost:** ₹0.
- **(e) Status:** **FOUNDER**.

---

## E. Process failures

### F-27 — Rules itne zyada hain ki amal bojh ban jayega
- **(a) Solution:** Rules ko **2 tiers** me baanto: **Tier-1 (lazmi, kabhi skip nahi)** — sach/saboot, licence, watch-before-send, founder gates, critical-fail list (U33). **Tier-2 (kaam ke hisaab se)** — D-010 7-point check sirf naye/pehle-baar ke effect par; jo effect pehle pass ho chuka hai, us par sirf placement+direction check (2 point). Har reel par Tier-1 hamesha, Tier-2 samajh ke saath. Pilot par ek reel me laga kul samay + tokens naapo — wahi iska sach hoga.
- **(b) Benchmark:** Tier list file me darj ho; pilot reel ka kul samay (render + checks) naapa jaye; Tier-1 ka ek bhi point skip na ho (checklist saboot). Agar samay phir bhi zyada ho to Tier-2 aur chhota hoga — D-014 (jo rule kaam bigaade, wo rule reject) yahi lagega.
- **(c) Kaun:** Muse (tier banana) + Founder (tier list par haan — kyunki D-010 uska rule hai, use chhota karna uski haan bina nahi).
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** (tier draft) + **FOUNDER** (D-010 chhota karne ki haan).

### F-28 — Documentation purani padti ja rahi hai
- **(a) Solution:** (1) Abhi ke stale points sudharo: PROJECT_STATUS + BRAND_MOTION_SYSTEM me naam FINAL (D-018) karo; SKILL_REGISTRY ki "EMPTY" line hata kar asal haalat likho; BENCHMARKS header sudharo; D-007 ki status line. (2) **Ek-sach rule:** har baat ki ek hi asal file hogi; MASTER_FOLDER copies par "copy hai, asal file ye hai" pehle se likha hai — use pakka rakho aur copies ko sirf founder/ChatGPT ko dene ke liye rakho, kaam hamesha asal file se ho. (3) Har bade faisle (naya D-number) ke baad ek chhoti "stale check" — purani files me us baat ka zikr dhoondh kar sudharo.
- **(b) Benchmark:** Upar wale 4 stale points sudhre hue dikhein (grep se verify — "working name" wala purana daawa kahin bacha na ho); naye faisle ke 1 din ke andar stale check ka record ho.
- **(c) Kaun:** Muse.
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** — poora solution (sudharna) + aadat (stale check).

### F-29 — Two-version rule render samay doguna karti hai
- **(a) Solution:** Pilot par dono versions banao (rule hai), lekin **proxy renders** par (F-01) — founder proxy dekh kar ek chune, final render sirf chune hue ka ho. Pilot pass hone ke baad founder se poochho: "ab ek hi version chale?" — haan mile to two-version sirf naye style/client par lagega.
- **(b) Benchmark:** Pilot me final-quality render sirf 1 bane (proxy 2); kul samay naapa jaye. Founder ka faisla record ho.
- **(c) Kaun:** Muse (proxy tareeka) + Founder (pilot ke baad rule chhota karne ki haan).
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** (proxy tareeka) + **FOUNDER** (rule badalna).

### F-30 — Subagent report bina dekhe aage badhna
- **(a) Solution:** U20/U22 ko **checklist gate** banao: founder ko jaane wali har cheez ke saath (1) frames folder, (2) bhari hui QA checklist, (3) run-report (F-12) — teeno na hon to cheez founder ko jaye hi na. Ye teenon ka saboot file me rahe, taaki baad me bhi dikhe ki check hua tha.
- **(b) Benchmark:** Agli 3 founder-bound deliveries me teeno saboot maujood hon (audit me gina jaye); ek bhi bina saboot gayi to rule toota — register me darj hoga.
- **(c) Kaun:** Muse.
- **(d) Cost:** ₹0 (samay lagta hai).
- **(e) Status:** **ABHI** (mitigation sakht karna).
- **Sach:** Ye aadat ka sawaal hai, code ka nahi — checklist madad karegi, guarantee nahi (F-16 se judta hai).

---

## F. Platform failures

### F-31 — Instagram par hum hain hi nahi
- **(a) Solution:** F-24 ki checklist ke hisaab se agency Instagram account bane (brand lock ke baad — naam/logo/palette final hone par, taaki dobara na banana pade). Safe-zone numbers ko official Meta source se verify karo (abhi RESEARCHED estimate hain) aur file me source+date likho.
- **(b) Benchmark:** Account live ho (handle record me); safe-zone numbers official source se verified hon (link+date file me). Pilot reel post karne se pehle ye dono ho jayein.
- **(c) Kaun:** Founder (account banana — uska step) + Muse (checklist + safe-zone verify abhi kar sakta hai).
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** (safe-zone verify + checklist) + **FOUNDER** (account).

### F-32 — WhatsApp official route setup nahi hai
- **(a) Solution:** (1) Official **Meta WhatsApp Cloud API** ka rasta research karke ek-page plan banao: kya lagega (number, Meta Business account, verification), kitna samay, kya muft hai kya nahi (official pricing page se — ANDAAZ nahi, source ke saath). (2) Setup founder ke steps se hoga (number uska hai). Unofficial tools REJECT hi rahenge (U19).
- **(b) Benchmark:** Ek-page plan taiyaar ho (har baat official source + date ke saath); setup ke baad ek test message official route se jaye aur record ho.
- **(c) Kaun:** Muse (plan) + Founder (number/verification steps).
- **(d) Cost:** Plan ₹0. Cloud API ke charges Meta ke official rate se — paisa lage to founder gate.
- **(e) Status:** **ABHI** (plan) + **FOUNDER** (setup).

---

## G. GPU / CGI failures

### F-33 — Kaggle par client ka kaam = terms todna
- **(a) Solution:** Rule pehle se pakka hai (D-023: Kaggle sirf practice). Use aur sakht karo: Kaggle par jaane wali har file/test ka naam "PRACTICE" se shuru ho; client ka naam/data Kaggle par kabhi upload na ho — ye baat CGI workflow ki checklist me critical-fail (U33) me rakho.
- **(b) Benchmark:** Kaggle practice folder me sirf PRACTICE-labelled files hon (check karke record); client data wahan ek bhi na ho.
- **(c) Kaun:** Muse.
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** (rule sakht karna) — asal me solution pehle se maujood hai, ye use pakka karna hai.

### F-34 — Rented GPU = paisa + unproven skill
- **(a) Solution:** Client ko CGI ka vaada karne se **pehle** Kaggle par ek chhota practice project karo (ek kamra ya ek chhoti building ka 10–15s walkthrough) aur asal samay naapo: modeling kitna, render kitna. Wahi naapa samay rent ke kharche ka andaaz dega ($0.34–0.89/hr RESEARCHED rate × naape ghante). Bina is test ke CGI ki koi keemat/samaya client ko nahi bola jayega.
- **(b) Benchmark:** Practice project ka samay ghanton me naapa jaye aur file me darj ho; rent ka kharcha usi naape samay se nikle (ANDAAZ label ke saath). Test na ho to CGI service offer hi na ho — ye gate hai.
- **(c) Kaun:** Muse (practice project Kaggle par) + Founder (rent ki haan, baad me).
- **(d) Cost:** Practice ₹0 (Kaggle free, D-023). Rent = paisa, gated (ANDAAZ $1.5–13 per 30s walkthrough — RESEARCHED rates par).
- **(e) Status:** **ABHI** (practice project) + **FOUNDER** (rent).

### F-35 — Blender hi installed nahi hai
- **(a) Solution:** Blender free hai (GPL, 22,621★ verified — GITHUB_RESOURCES) — local VM par install karke ek chhota test render chalao (CPU par ek still frame) taaki pata chale machine par kya hota hai. Lekin kram sahi rakho: **pilot pehle** — Blender install pilot ke baad ya saath me, pilot ko rok kar nahi (F-26 scope freeze).
- **(b) Benchmark:** Blender install ho aur ek test still render nikle (samay naapa jaye); ya saaf record ho ki "pilot ke baad" — dono me se ek haalat file me likhi ho, beech ki dhundli haalat nahi.
- **(c) Kaun:** Muse.
- **(d) Cost:** ₹0.
- **(e) Status:** **ABHI** (install + test) — lekin pilot ke baad karna zyada samajhdari hai.

---

## 2. Jinka Solution NAHI Hai — saaf list

*Inka ilaaj nahi hai. Kuch me risk kam karne ka upaay (mitigation) hai, kuch me sirf risk accept karna hoga. Ye founder ke faisle hain — yahan sirf sach likha hai.*

| # | Failure | Kyun solution nahi | Mitigation (risk kam karna) |
|---|---|---|---|
| F-14 | Phone footage ki chhat | Physics hai — phone me drone/gimbal ka lens/motion nahi aayega. | Shooting guide + client ko pehle din sach bolna. Bade kaam par hired drone (paisa, gated). |
| F-16 | Watchdog alag banda nahi | Builder aur checker ek hi Muse/model hai — blind spots same rahenge. Alag insaan/team ₹0 me nahi hai. | U20 full-watch + checklist gate (F-30) + founder verdict. Guarantee nahi, sirf chance kam. |
| F-18 | Naam clearance waive | Founder ka apna faisla hai (D-018: "koi jaanch nahi karni"). Muse use nahi badlega. | Naam par kharcha ₹0 rakho; brand assets me naam editable rakho taaki rebrand sasta pade. |
| F-22 | Customer zero | Ye code ka sawaal hi nahi — pilot + pehla client chahiye. Bina pilot ke koi document customer nahi layega. | Sirf ek rasta: pilot → founder pass → pehla client (gated). |
| F-23 | Founder bottleneck | Shoot aur approval founder hi karega — ye business ka design hai, Muse uski jagah shoot nahi kar sakta. | Batch shooting + ek-page checklist + Muse ki taiyaari pehle se. |
| F-01 (hissa) | Render speed ki physics | 1.5 CPU, GPU nahi — ek hadd se tez render is machine par hoga hi nahi, chahe code kitna bhi achha ho. | Single-pass + proxy render (F-01 solution) samay kam karega; hadd rahegi. Tez chahiye to GPU rent (paisa, gated). |
| F-04 (hissa) | Poori-reel masking | 5.3s/frame × 900 frames (30s) = ghanton ka kaam CPU par — realistic nahi. | Sirf 2–3s hook segment masking (F-04 solution). Poori reel = GPU rent. |
| F-10 (hissa) | Ek hi machine | Dusri machine hai hi nahi; VM band = kaam band. ₹0 me dusri machine nahi milti. | Lockfile + rebuild script + Drive backup — machine wapas aaye to kaam jaldi khada ho jayega. |
| F-13 (hissa) | "AI nahi lagega" ki guarantee | Ye dekhne wale ki aankh ka faisla hai — koi test ise 100% prove nahi kar sakta. | Brand-bound design + founder verdict gate. Chance kam hoga, guarantee nahi. |
| F-19 (hissa) | Licence trap poori tarah khatm | Har naya asset/tool naya licence risk lata hai — duniya ke saare assets pehle se verify karna mumkin nahi. | Pre-cleared library + har naye asset par licence-first check (F-19 solution). Risk pakda jayega, gayab nahi hoga. |
| F-17 (hissa) | Pakki legal salaah | Muse vakil nahi hai. Official source padhna risk kam karega, lekin "ye kanooni taur par pakka hai" sirf vakil bol sakta hai. | Official-source research (F-17 solution) + bada client aane par vakil (paisa, gated). |

**Ginti ka saar:** 35 failures me se **24 ka full ya kaafi solution hai** (₹0 ya pilot par), **6 ka sirf mitigation hai** (F-13, F-15, F-19, F-27, F-30, F-34 — upar wale hisso ke saath ginne par), aur **5 ka koi solution nahi hai** (F-14, F-16, F-18, F-22, F-23) — unme se 3 founder ke faisle/design se jude hain (F-18 naam, F-22 customer, F-23 bottleneck) aur 2 hard limits hain (F-14 phone, F-16 ek hi model). Upar table me 4 "hissa" wale bhi hain jinka ek hissa fix hoga, ek hissa hamesha rahega (F-01, F-04, F-10, F-17).

---

## 3. Priority Order — pehle ye 5 (sabse zyada asar, sabse kam cost)

1. **F-02 — Hindi caption speech test** (₹0, abhi): Hamari pehchan hi captions hai aur wahi sabse kamzor kadi hai. Ye test pilot se pehle ho jaye to pilot ka sabse bada atkav pehle hi saaf ho jayega.
2. **F-08 + F-06 — Brand fonts + emphasis marking** (₹0, abhi): Font aur sahi emphasis word — ye do cheezein caption look ko "generic" se "brand" banati hain (F-13 ka risk bhi kam hoga). Dono aaj ho sakte hain.
3. **F-03 + F-12 — Lockfile + fallback report** (₹0, abhi): Chup-chaap quality girne ka rasta band hoga. Chhota kaam, bada bharosa — jo fail hoga wo dikhega.
4. **F-28 — Stale documentation sudharna** (₹0, abhi): Galat file padh kar galat faisla hone ka risk aaj hi khatm hota hai. Naam FINAL hai lekin files "working name" keh rahi hain — ye takraav abhi saaf ho.
5. **F-17 — RERA official-source research** (₹0, abhi): Ek galat ad claim ka asar Critical hai; official niyam padh lene se wo risk sabse saste me kam hota hai. Client aane se pehle ye ho jana chahiye.

*In 5 ke baad: F-11 (beat-sync code), F-09 (bitrate check), F-21 (client folder template), F-24/F-31 (setup checklists) — sab ₹0, sab abhi ho sakte hain.*

---

## 4. Jo Muse Abhi Khud Kar Sakta Hai (₹0, bina founder ke) — founder ki ek "haan" par kaam shuru

*Ye sirf list hai — kaam abhi shuru nahi kiya gaya hai. Founder haan bole to ye sab bina uske samay liye ho jayega.*

| # | Kaam | Failure | Samay (ANDAAZ) |
|---|---|---|---|
| 1 | Hindi speech test — faster-whisper par word-timing naapna (licence-clean sample se; founder ki recording mile to aur pakka) | F-02 | 1–2 ghante |
| 2 | OFL fonts (Anton + Montserrat ExtraBold) download + licence log + pipeline me lagana | F-08 | 30 min |
| 3 | Emphasis marking — script me mark kiya shabd hi bada ho (heuristic hata kar) | F-06 | 1 ghanta |
| 4 | requirements lockfile + version check (galat version = ruk kar error) | F-03 | 30 min |
| 5 | Run-report + QA me "PASS-WITH-FALLBACK" (fallback dikhe, chhupe nahi) | F-12 | 1 ghanta |
| 6 | qa_check.py me bitrate check jodna | F-09 | 30 min |
| 7 | Stale docs sudharna — naam FINAL har jagah, SKILL_REGISTRY asal haalat, BENCHMARKS header | F-28 | 30 min |
| 8 | Beat-sync code (librosa → cuts beat par) + synthetic test | F-11 | 2–3 ghante |
| 9 | Single-pass render + proxy render (speed) | F-01 | 2–3 ghante |
| 10 | Masking segment-only tareeka (2–3s hook) + frame-skip test | F-04 | 2 ghante |
| 11 | RERA official-source research — register ko verified rules me badalna | F-17 | 2–3 ghante |
| 12 | Client folder template + isolation test (2 nakli client) | F-21 | 1 ghanta |
| 13 | Pre-cleared asset library ki shuruaat (fonts/music/SFX/icons licence-log ke saath) | F-19 | 2 ghante |
| 14 | Instagram/WhatsApp/GBP setup checklists (founder ke steps ek-line me taiyaar) | F-24, F-31, F-32 | 1 ghanta |
| 15 | Safe-zone numbers official Meta source se verify karna | F-31 | 30 min |
| 16 | WhatsApp Cloud API ek-page plan (official sources se) | F-32 | 1 ghanta |
| 17 | Rules ko 2 tiers me baantne ka draft (founder ki haan ke liye taiyaar) | F-27 | 1 ghanta |
| 18 | Rebuild script + pipeline code/recipe ka Drive backup | F-10 | 1 ghanta |
| 19 | Kaggle practice project ka plan (10–15s walkthrough, samay naapna) — chalana founder ke Kaggle step ke baad | F-34 | 1 ghanta (plan) |
| 20 | Blender install + ek test still render (pilot ke baad karna behtar — F-26) | F-35 | 1 ghanta |

**Founder ke hisse ke kaam (is list me nahi hain, usi ke steps hain):** clips shoot karna (F-22/F-23), brand ke 7 faisle (palette/font lock/logo), Instagram/WhatsApp accounts banana (F-24/F-31/F-32), scope freeze par haan (F-26), D-010 ko tier me chhota karne ki haan (F-27), GPU rent ki haan (F-34, baad me).

---

## Aakhiri baat (brutal truth)

35 me se zyada tar failures ka ilaaj ₹0 me aur abhi hai — lekin wo sab **taiyaari** hai. Asal result sirf ek cheez se aayega: **pilot** (founder ke clips → ek reel → founder ka verdict). Upar wali list ke 20 kaam pilot ko majboot karenge, lekin pilot ki jagah nahi lenge. Aur 5 failures (F-14, F-16, F-18, F-22, F-23) ka koi ilaaj hai hi nahi — unke saath jeena seekhna hoga: phone ki chhat, ek hi checker, naam ka risk, customer ka intezaar, aur founder ka samay. Ye paanchon kagaz se nahi, kaam karke hi halke honge.

*Ye file founder ke faislon (D-018 naam, D-023 Kaggle) ko badalti nahi — sirf unke risk aur unse bachne ke tareeke likhti hai.*
