<!-- Original: /home/hatch/workspace/re-agency-constitution/QA_WATCHDOG.md -->

# QA Watchdog — Real Media ka nigrani system

Owner: Independent QA / Watchdog role (AGENTS.md role 5) | Version: 1.0 | Date: 2026-11-27 | Status: ACTIVE — Phase 1 se har render par lagu
Base files: MISTAKE_AND_MISCONDUCT_REGISTER.md · WORKFLOW.md (D-014, D-010) · EDITING_DOMAIN_MAP.md §11/§12/§13/§14 · BENCHMARKS.md · DECISIONS.md (D-014, D-015) · SKILLS_ASSETS_SOURCING_PLAN.md §3
Automated naap wala auzar: `pipeline/qa_check.py` (sirf Python stdlib + ffprobe/ffmpeg, ₹0)

**Ek line me:** banane wala (builder) apne kaam ko khud pass nahi karega. Ek alag Watchdog har output ko poora dekh kar + naap kar verdict dega. Ek bhi critical galti = poora FAIL. Doubt = REJECT.

---

## 1. Watchdog role ke niyam (D-014)

1. **Builder ≠ Approver.** Jo render banaya, wahi use approve nahi karega. Watchdog alag role/agent hai (ek hi Muse, alag topi — lekin check builder ki report par nahi, asal file par hoga).
2. **REJECT ka haq.** Watchdog kisi bhi output ko REJECT kar sakta hai. Builder watchdog ke verdict ko overrule nahi kar sakta; sirf founder kar sakta hai, wo bhi likhit me.
3. **Full-watch rule (B2).** Watchdog poora video shuru se aakhir tak dekhega. Sirf kuch frames (sampled frames) dekh kar PASS bolna = khud ek galti (B2) — aisa verdict FAIL mana jayega, output nahi, verdict.
4. **Doubt = REJECT.** Jo cheez pakki nahi, wo PASS nahi. "Lagbhag theek hai" = REJECT.
5. **Naap, andaaza nahi (B4, A7).** Loudness, fps, resolution, duration — sab tool se naape jayenge (`qa_check.py` + ffprobe). Bina naape number bolna = invent karna = mana.
6. **Listed mistake repeat = STOP + REJECT.** Mistake Register (A1–A10, B1–B8, C1–C8, D1–D8) ki koi bhi galti output me dikhe to kaam wahi rukega, output REJECT, root cause likha jayega (B7), regression test judega (§4).
7. **Critical fail = whole FAIL (B8).** Galat claim, licence gap, toota export, chehre par text — inme se ek bhi = poora FAIL. Average score / "baaki sab achha hai" se koi rescue nahi.
8. **Script ka PASS ≠ final PASS.** `qa_check.py` sirf naap sakta hai, dekh nahi sakta. Script PASS ke baad bhi watchdog ka full-watch verdict lazmi hai. Dono PASS = tab founder ke saamne jayega.
9. **Watchdog khud bhi galti-list ke neeche hai.** Watchdog A2/A7 nahi karega: jo check nahi hua use "UNKNOWN / not checked" likhega, PASS nahi. Watchdog ki report me har PASS ke saath saboot (naapa gaya number / dekha gaya timestamp) hoga.
10. **3D/2.5D brand-bound (D-015).** Generic preset jaisa 3D/2.5D motion (brand ke rang/motion se bahar) = REJECT, chahe technically saaf ho.

---

## 2. Pre-render checklist — render shuru hone se PEHLE

Render tabhi shuru hoga jab ye sab tick ho. Ek bhi adhoora = render nahi.

### 2.1 Brief + claims likhit me pakke
- [ ] Brief likhit me hai (client/project, video ka maksad, duration, platform).
- [ ] Har claim (price, BHK, sqft, distance, location, RERA number) client se **likhit me confirmed** hai — source ke saath file me (A1, C5). Bina confirm price/distance = render me nahi jayega.
- [ ] Location ek hi hai — frame ka text aur caption/brief ka location aapas me milte hain (purani galti: frame me ek location, caption me dusra).
- [ ] Locked script/brief ke shabd lock hain; badlav sirf founder ki haan se (B6).
- [ ] AI/conceptual visual ho to label ka plan hai; AI visual ko asal property footage nahi bolenge (A9). Stock footage ko asal property nahi dikhayenge (RERA risk, sourcing plan §3).

### 2.2 D-010 effect check — har effect/transition/motion ke liye alag
Har effect ke liye ye 7 baatein likhi jayengi (bina likhe effect nahi lagega):
1. Kyun lagate hain? (kaaran)
2. Kis liye? (maksad — viewer par kya asar)
3. Kaise lagega? (tool/filter, jagah, timing, direction)
4. Possible mistakes kya ho sakti hain?
5. Kya galti bilkul nahi karni? (hard no)
6. Achha lagega ya bura? (honest verdict, reference se mila kar)
7. Koi dusri cheez kharab to nahi hogi? (text, chehra, beat, rang — side-effect check)

Intent-expansion (D-011): in 7 ke alawa watchdog placement, direction, timing aur benchmark bhi check karega — effect sahi jagah, sahi direction me hai ya nahi.

### 2.3 Licence log entries pehle se maujood
- [ ] Har asset (music, SFX, font, icon, LUT, overlay, stock) ki entry licence log me **use se pehle** hai (§6 template): naam, source, licence, date checked, commercial Y/N (C4).
- [ ] "Free mila" ≠ commercial free. Har asset ka licence page usi asset ke liye check hua hai (sourcing plan §3).
- [ ] Known traps clear hain: rembg ka default BRIA model commercial = PAID (sirf commercial-safe model, wo bhi per-model licence verify karke); Remotion sirf ≤3 logo tak free (solo = OK, team badi = paid); freepresets.io free tier = personal only (REJECT); trending Instagram/film gaana bina licence proof = MANA.
- [ ] Overlay pack / LUT pack bina usi pack ka licence page check kiye = MANA. Default: overlays BUILD-OWN (FFmpeg `noise`/`perlin`/`geq`).

### 2.4 Input hygiene
- [ ] Original footage overwrite nahi hogi; kaam copy par hoga.
- [ ] Raw clips ka record hai (file, duration, resolution, rights/source).
- [ ] Ek client ka data dusre client ke kaam me nahi jayega (C6).

---

## 3. Post-render checks — render ke BAAD

### 3.1 Automated checks (`pipeline/qa_check.py`)
Chalao: `python3 pipeline/qa_check.py <video.mp4>` (captions video me ghule hon to `--captions-burned`).

| # | Check | PASS ka number | Fail matlab |
|---|---|---|---|
| 1 | Resolution | 1080×1920 exactly | FAIL (critical) |
| 2 | FPS | 30 ±0.5 | FAIL (critical) |
| 3 | Video codec | h264 | FAIL (critical) |
| 4 | Audio codec | aac, 48000 Hz | FAIL (critical) |
| 5 | Duration | >0 aur ≤60s (45s se upar = PASS + WARNING) | FAIL (critical) |
| 6 | Loudness | −15.5..−12.5 LUFS (target −14) aur true peak ≤ −1.0 dBTP — **naapa gaya number report me** | FAIL (critical); naap na ho to UNKNOWN, PASS nahi |
| 7 | Captions | `.ass`/`.srt` sidecar maujood, ya `--captions-burned` ghoshna | FAIL (critical) — ghoshna saboot nahi, watchdog aankh se verify karega |
| 8 | Safe zone | script dekh nahi sakta → `MANUAL-CHECK-REQUIRED` | kabhi fake PASS nahi |
| 9 | Licence log | video ke saath `licence_log.md`/`.json` maujood + non-empty | FAIL (critical) |

Exit code: 0 sirf jab koi FAIL na ho. UNKNOWN/MANUAL baki hon to overall "PASS (automated) — manual baki" aayega; delivery phir bhi nahi.

**Script ki seema (sach):** script file ko naapta hai, video ko "dekhta" nahi. Bitrate (8–12 Mbps, §13) script abhi check nahi karta — watchdog ffprobe se alag se dekhega (gap §7 me).

### 3.2 Manual checks (watchdog, full watch — B2)
Poora video ek baar bina roke, phir shak wali jagah frame-by-frame:

- [ ] **Full watch hua** — shuru se aakhir tak, koi hissa skip nahi (B2).
- [ ] **Masking edges (B3)** — text-behind-presenter/ghar ke kinare saaf hain: koi safed/ganda halo nahi, baal/kinaare kate nahi, flicker (frame-frame chamak) nahi. Regression test §4-R3 lazmi.
- [ ] **Face-text (B3)** — koi text presenter ke chehre par nahi; chehra har frame me saaf dikhta hai.
- [ ] **Baked-in purana text/logo/watermark (B5)** — har frame ke chaaron kinare + beech: purana text, kisi aur ka logo, Instagram watermark/username — kuch nahi bacha.
- [ ] **Safe zone** — text upar ~14%, neeche ~20–35%, kinare ~6% ke andar (domain map §12; ye estimate hai, platform ka official number nahi — delivery se pehle live check).
- [ ] **Spelling** — har on-screen shabd, price card, caption: spelling sahi, number sahi (₹, lakh, sqft).
- [ ] **Claim check (A1, C5)** — screen par dikha har price/distance/location brief ke likhit-confirmed facts se milta hai. Ek bhi bina-confirm claim = critical FAIL.
- [ ] **Beat/voice sync (B4)** — cut beat par, caption shabd awaaz ke saath (late caption = shabd awaaz ke peeche bhagta hai).
- [ ] **Ducking** — bolte hi music dabta hai (awaaz se ~15–20 dB neeche, §11); music awaaz ko kha nahi raha.
- [ ] **Colour (§10/§14)** — pehle correction (saare shots match), phir grade; chehra natural (narangi/hara nahi); aasmaan/ghaas asal jaisi, cartoon nahi.
- [ ] **Typography (§12/§14)** — ek caption jagah (jagah badalna = galti), hierarchy (chhota → bada zor wala; har shabd bada = koi bada nahi), ek font/ek rang-system/ek icon style.
- [ ] **Hook + pacing (§14)** — hook pehle 1–2 sec me; shot 1–3 sec; bina wajah tez katai nahi; lamba khaali hissa nahi.
- [ ] **Transitions (§5)** — har transition ka kaaran hai; match cut me shape/scale milta hai; dissolve galat jagah nahi.
- [ ] **3D/2.5D (D-015)** — brand ke rang/motion me hai, generic preset nahi; text padha jata hai; kinare kate nahi.
- [ ] **Cover/thumbnail (§13)** — profile grid 3:4 crop me chehra/title beech me rehta hai.
- [ ] **Phone par khul kar check** — file asal phone par khulti/chalti hai (delivery wali copy check hogi, sirf source file nahi).

---

## 4. Regression test list — Mistake Register se

Har test: mistake code → test → PASS/FAIL ka saaf criteria. Har render par poori list chalegi. Nayi galti mile to yahan naya test judega (B7: root cause + regression test + verify).

| ID | Code | Test | PASS | FAIL |
|---|---|---|---|---|
| R1 | A1/C5 | Screen ke har claim (price/area/distance/location/RERA) ko brief ke likhit-confirmed facts se milao | Har claim ka source file me hai aur screen se match | Ek bhi claim bina source / mismatch = critical FAIL |
| R2 | A2/A7 | Report ke har "PASS/tested" shabd ke peeche saboot (naapa number, file, timestamp) hai? | Har PASS ke saath evidence | Bina saboot PASS = verdict hi FAIL |
| R3 | B3 | **Masking regression (LAZMI, har render):** text-behind-presenter wale hisse ko frame-by-frame dekho — kinare saaf, koi halo nahi, baal kate nahi, flicker nahi, text chehre par nahi | Saare frames saaf | Ek bhi frame me halo/flicker/face-text = FAIL |
| R4 | B5 | Har frame ke kinare + beech me purana text/logo/watermark dhoondho | Kuch nahi mila | Kuch bhi bacha = FAIL |
| R5 | B4 | `qa_check.py` loudness number padho (−15.5..−12.5 LUFS, TP ≤ −1.0) + beat par cut aur caption timing aankh/kaan se | Number range me + sync saaf | Range bahar ya sync off = FAIL; number na mile (UNKNOWN) = PASS nahi, dobara naapo |
| R6 | B6 | Locked script/brief ke shabd final video se milao | Shabd-by-shabd same | Ek shabd badla (bina founder haan) = FAIL |
| R7 | B2 | Watchdog ne poora video dekha? (verdict me full-watch ki ghoshna + dekhe gaye timestamps) | Full watch recorded | Sampled frames par verdict = verdict FAIL |
| R8 | B8 | Critical list (claim, licence, export, face-text) alag se check | Chaaron saaf | Ek bhi fail = poora FAIL, average rescue nahi |
| R9 | C4 | Licence log ki har entry usi asset ke licence page se milao; commercial Y/N sahi hai? | Har asset: entry + commercial YES + date | Entry gayab / commercial NO / trap asset (BRIA default, freepresets free, trending gaana) = critical FAIL |
| R10 | A9 | AI/conceptual visual par label hai? Stock ko asal property to nahi dikhaya? | Label hai / property asal shoot hai | Bina label AI ya stock-as-property = FAIL |
| R11 | B1/D-015 | Output reference-first hai ya generic template jaisa? 3D/2.5D brand-bound hai? | Reference se mila, brand rang/motion | Generic preset look = REJECT |
| R12 | D1 | Watchdog ne builder ki report nahi, asal file khud kholi? | File khud dekhi/naapi | Report forward kiya = verdict FAIL |
| R13 | C6 | Is video me dusre client ka data/asset to nahi? | Nahi hai | Hai = critical FAIL + STOP |
| R14 | §13 | Export specs ffprobe se: 1080×1920, H.264, 30fps, AAC 48kHz, bitrate ~8–12 Mbps | Sab match | Ek bhi mismatch = FAIL (bitrate script me nahi — manual ffprobe) |
| R15 | §12 | Safe zone + caption jagah + spelling full watch me | Text safe zone me, ek jagah, spelling sahi | Text button ke neeche / jagah badli / galat spelling = FAIL |

**Masking regression test (R3) — detail:** ye test kabhi skip nahi hoga, chahe masking "chhota sa" hi kyun na ho. Watchdog masked hisse ko (1) normal speed par, (2) frame-by-frame, (3) zoom karke kinaron par dekhega. PASS ke liye: kinara har frame me saaf, koi safed/ganda halo nahi, baal/kinare kate nahi, ek frame se dusre frame me chamak (flicker) nahi, text ka koi hissa chehre par nahi. Ek frame fail = poora test FAIL = output REJECT (B3 + B8).

---

## 5. Verdict format

Har render ka verdict is format me likha jayega (file: render ke saath `QA_VERDICT.md` ya project log me):

```
QA VERDICT — <video file naam> — <date>
Builder: <kaun/role> | Watchdog: <kaun/role> (builder se alag)
Full watch: YES (poora video dekha) / NO (= verdict FAIL, B2)
Automated (qa_check.py): PASS/FAIL — <naape gaye number: LUFS, TP, fps, resolution>
Manual checks: <har check PASS/FAIL, shak wali jagah ka timestamp>
Regression tests: R1..R15 — har ek PASS/FAIL
Critical fails: <list, ya "none">
OVERALL: PASS / REJECT
Wajah (REJECT ho to): <kaun si galti, kaun sa code (A/B/C/D), root cause>
Agla kadam: <fix + dobara QA / founder ke saamne>
```

Niyam:
- Har check ka apna PASS/FAIL hoga — ek line me sab "theek hai" nahi chalega.
- **Ek critical FAIL = OVERALL REJECT.** Average score, percentage, "90% achha hai" — ye sab mana hai (B8).
- UNKNOWN = PASS nahi. Jo check nahi hua, wo "not checked" likha jayega aur OVERALL PASS nahi hoga jab tak wo check na ho jaye.
- REJECT par: root cause + regression test (§4 me naya test agar nayi galti hai) + fix ke baad poora QA dobara (sirf fix wali jagah nahi — fix dusri cheez bigaad sakta hai, D-010 point 7).
- Founder verdict hi final hai (B1). Watchdog PASS ke baad bhi founder "na" bole to output REJECT — watchdog founder ko overrule nahi karta.

---

## 6. Licence log template (C4)

Har project/render ke saath `licence_log.md` rahegi (video file ke saath wali folder me — `qa_check.py` wahi dhoondta hai). Har asset ki entry **use se pehle**. Bina entry = asset use nahi hoga.

```markdown
# Licence Log — <project/video naam>
| # | Asset (naam + kahan use hua) | Source (site/repo + link) | Licence (exact naam) | Date checked | Commercial use? (Y/N) | Shartein (credit/attribution etc.) |
|---|---|---|---|---|---|---|
| 1 | Music: <track naam> | Pixabay Music — <link> | Pixabay Content License | 2026-11-27 | Y | — |
| 2 | Font: Anton | Google Fonts | SIL OFL 1.1 | 2026-11-27 | Y | Font file bechna mana |
| 3 | Icons: bed/bath/car | Lucide (github) | ISC | 2026-11-27 | Y | — |
| 4 | Masking model: <model naam> | rembg — <link> | <per-model licence, alag se verify> | <date> | Y/N | Default BRIA = PAID, use nahi |
| 5 | LUT: <naam>.cube | <source> | <licence> | <date> | Y/N | Pack ke andar licence file verify |
```

Rules (sourcing plan §3 se):
- Har asset ka licence page **usi asset ke liye** download se pehle check hoga; register entry usi din.
- Commercial column me **N** wala asset client kaam me kabhi nahi jayega, chahe "free" hi kyun na ho.
- Known traps: rembg default BRIA model (commercial PAID) · Remotion >3 log (paid) · freepresets.io free tier (personal only) · Freesound CC BY-NC (commercial mana) · Mixkit music licence SFX se alag (CD/TV/radio/game mana) · trending Instagram/film gaana bina licence proof mana · Lutify CC BY-SA (attribution+ShareAlike — STUDY-ONLY).
- BUILD-OWN assets (apne banaye overlays, lower-thirds, price cards) ki entry me source = "BUILD-OWN (FFmpeg/Remotion)" likho — entry phir bhi lazmi hai, taaki log poora rahe.

---

## 7. Honest gaps (jo abhi nahi hai — chhupana mana hai, A2)

- `qa_check.py` bitrate (8–12 Mbps) check nahi karta — watchdog ffprobe se manual dekhega (R14). Script me jodna baki hai.
- Script safe zone, masking, spelling, claims — kuch bhi "dekh" nahi sakta. Ye sab manual hain; script in par kabhi PASS nahi dega.
- Loudness naap ffmpeg `loudnorm` (measure) se hota hai; parse fail ho to UNKNOWN aayega — aise case me watchdog `ebur128` se haath se naapega.
- Caption ghoshna (`--captions-burned`) sirf builder ka kehna hai; asal saboot watchdog ka full watch hai.
- Safe-zone numbers (14% / 20–35% / 6%) RESEARCHED estimate hain, platform ke official numbers nahi — paid/client delivery se pehle live spec dobara check hogi (domain map §13 rule).
- Ye system abhi tak kisi asal client render par nahi chala — sirf synthetic test files par verify hua hai (2026-11-27, §8). Pehle asal pilot par iski asal parakh hogi.

## 8. Script verification record (2026-11-27)

`qa_check.py` ko do synthetic files par asal me chalaya gaya (test files `/tmp/qa_test_pass/`, `/tmp/qa_test_fail/` me — repo me nahi, sirf test ke liye):

- **Pass case** (1080×1920, 30fps, H.264, AAC 48kHz, 5s, sidecar `.ass` + licence log): saare automated checks PASS, naapa gaya loudness **−14.1 LUFS / true peak −9.9 dBTP**, safe zone = MANUAL-CHECK-REQUIRED (sach), exit code **0**.
- **Fail case** (1280×720, 24fps, AAC 44.1kHz, −21.8 LUFS, no captions, no licence log): **6 FAIL** (resolution, fps, audio, loudness, captions, licence log), overall FAIL, exit code **1**.
- **Missing file:** saaf FAIL, exit code 1 — crash nahi.

Matlab: script PASS bhi asal naap par deta hai aur FAIL bhi asal me rokta hai. Dono taraf verify hai (A2/A7 ka ilaaj).
