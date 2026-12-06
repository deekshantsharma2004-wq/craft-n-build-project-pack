<!-- Original: /home/hatch/workspace/custom-skills/re_qa_gate/SKILL.md -->

# RE QA Gate — delivery se pehle independent jaanch (Real Media, Jaipur)

**Status: SYNTHETIC-PROVEN / REAL DELIVERY UNTESTED** — qa_check.py synthetic outputs par chal chuka hai (2026-11-27: specs/loudness PASS, bitrate + licence-log FAIL sahi pakda). Kisi asal client delivery par abhi nahi chali.

**Ye skill kab use karein:** Har reel delivery se pehle — bina exception. Ye pipeline ka aakhiri darwaza hai (re_edit_pipeline Step 9).

Format: **Technical word** = simple matlab.

**Teen pakke niyam (constitution + D-014):**
1. **Builder ≠ Approver** — banane wala khud pass nahi karega. QA alag topi (watchdog) se hoga, wo REJECT kar sakta hai.
2. **Full-Watch Rule** — poora video khud dekho. Sampled frames (beech-beech ke photo) dekh kar pass bolna = B2 galti, MANA.
3. **Doubt = REJECT** — shak hai to fail. "Thoda sa hi hai" nahi chalega (B8: critical failure = FAIL, average score se nahi bachta).

---

## 1. Checklist — domain map §14 benchmarks (har point pass/fail)

### Shooting / Lighting
- [ ] Har shot 2–3 sec hold; deewarein seedhi (grid); ek hi lens ek clip me; har room ka shot maujood.
- [ ] Chehra saaf dikhe; window jali hui safed nahi; saare clips ka rang ek jaisa (brightness nachti nahi).

### Camera Motion / Pacing
- [ ] Motion slow + smooth; ek shot me ek hi move.
- [ ] **Hook** (pehla jhatka) pehle 1–2 sec me; shot 1–3 sec; cut beat/motion par; lamba khaali hissa nahi.

### Transitions / Motion Graphics
- [ ] Har transition ka kaaran hai (D-010 check likha hua); match cut me shape/scale mila.
- [ ] Ek font, ek rang-system, ek icon style; text safe zone me (upar ~14%, neeche ~20–35%, kinare ~6% — RESEARCHED estimate).
- [ ] **D-015:** 3D/2.5D motion brand-bound hai; generic preset dikha = REJECT.

### VFX / Masking
- [ ] Mask kinara saaf — koi halo (kinare ki chamak) nahi; glow halka; chehre par text nahi; flicker nahi. (Masking regression test, Part 9.4 — B3 rok)

### Colour
- [ ] Correction pehle (saare shots match), phir grade; chehra natural; aasmaan/ghaas asal jaisi (cartoon nahi).

### Sound
- [ ] Loudness **naapi hui**: ≈ −14 LUFS, peak ≤ −1 dBTP (`ebur128` output record me). Guess = fail (B4).
- [ ] Music awaaz se 15–20 dB neeche (ducking); caption timing awaaz ke saath; goonj/shor control me.

### Text / Captions
- [ ] Ek caption jagah poori reel me; hierarchy (chhota safed → bada rang wala zor); spelling sahi.
- [ ] Hindi/Hinglish par 10–15 shabd timing jaanch pass; phrase fallback jahan timing fisli.

### Export (ffprobe se verify)
- [ ] `ffprobe` output: **1080×1920, H.264, 30fps, 8–12 Mbps**, AAC 48 kHz. Number record me likho — "lagta hai sahi hai" nahi chalega.
- [ ] File phone par khul kar check hui; cover (3:4 crop) me chehra/title kata nahi.

## 2. Claim check — price / location / RERA (sabse sakht gate)

- [ ] **Price / BHK / sqft / distance** — sirf **client-confirmed facts** (likhit me mile hue). Bina confirm number = REJECT (C5: galat claim se client ko legal risk).
- [ ] **RERA number** jahan laagu ho wahan hai; nahi hai to claim bhi nahi hoga.
- [ ] **Location** — frame me likha location aur caption wala location ek hi hai? (Purana sabak: pehle frame me ek jagah, caption me dusri — aisi galti delivery rok degi.)
- [ ] **Stock = asal property nahi** — stock sirf area/lifestyle filler; property hamesha asal shoot (A9: AI/stock ko real bolna MANA). Render/AI ho to label lazmi.
- [ ] Har claim ke saath evidence label: CONFIRMED / ESTIMATED / UNKNOWN (A1 rok). UNKNOWN claim video me nahi jayega.

## 3. Licence log check

- [ ] Har music / SFX / font / icon / LUT ka licence log entry maujood (naam, source, licence, tareekh). Bina entry = REJECT (C4).
- [ ] **Licence traps dobara check:** rembg default BRIA model use to nahi hua (commercial PAID = REJECT)? Remotion team ≤3 hai (4+ = paid; Motion Canvas MIT alternative ready)? freepresets free LUT to nahi (personal only = REJECT)? Trending/film audio to nahi?
- [ ] "Free" naam par bharosa nahi — licence page ka record hi proof hai.

## 4. Brief-lock check

- [ ] Locked brief/script ke shabd badle to nahi (B6)? Badlav sirf founder haan se.
- [ ] Baked-in purana text/logo/watermark frame me to nahi (B5)? Full-frame QC — har frame ka kinara dekho.

## 5. Verdict ka tareeka

- Har checklist point: **PASS / FAIL** — beech wala "theek-thaak" nahi.
- Ek bhi critical FAIL (claim galat, licence missing, loudness guess, masking kinara ganda, chehre par text) = **poora gate FAIL**.
- FAIL par: root cause likho + regression test banao + fix ke baad poora gate dobara (B7). Sirf wahi point dobara check karke pass nahi hoga — fix dusri cheez bigaad sakta hai (D-010 point 7).
- PASS ka matlab: QA ne poora video dekha, numbers naape, record likha. Phir founder verdict (WORKFLOW step 9) — QA pass ≠ founder pass.

## 6. Possible mistakes (mistake register se)

- **B2** — sampled frames dekhkar poora video pass bolna. Rok: full-watch rule.
- **D1** — team/agent ki PASS report bina khud dekhe forward karna. Rok: boss audit — output khud kholo.
- **A2** — "verified" bolna jab sirf dekha, naapa nahi. Rok: ffprobe/ebur128 output hi proof.
- **B4** — loudness/beat guess. Rok: naap record lazmi.
- **C5** — galat RERA/advertising claim. Rok: claim gate (§2).
- **C4** — unlicensed asset. Rok: licence log gate (§3).
- **B8** — speed ke liye quality girana. Rok: critical fail = fail, average nahi bachta.

## 7. QA record (har delivery ke saath)

Har gate par ye record bane ga: date, video naam, QA karne wala (builder se alag), har point PASS/FAIL, ffprobe + ebur128 numbers, claim list + evidence labels, licence log check, verdict, FAIL ho to root cause + regression test. Bina record ke PASS = PASS nahi.

## Sources
- EDITING_DOMAIN_MAP.md §14 (saare benchmarks — is checklist ki jad).
- WORKFLOW.md (Independent QA step 8, watchdog D-014, masking regression test Part 9.4).
- DECISIONS.md D-010 (7-point), D-014 (watchdog), D-015 (brand-bound 3D).
- SKILLS_ASSETS_SOURCING_PLAN.md §1 (licence traps), §2.2 (is skill ka spec).
- MISTAKE_AND_MISCONDUCT_REGISTER.md (B2, B4, B5, B6, B8, C4, C5, A2, D1).

**Note:** deliverable_quality_gate skill (disk par) ka *method* ("poora output khud dekho, ek fail = gate fail") constitution QA rule se milta hai — ye skill usi ka RE-specific roop hai (price/RERA/location bars ke saath), purana content copy nahi kiya gaya.
