<!-- Original: /home/hatch/workspace/custom-skills/re_colour_look/SKILL.md -->

# RE Colour Look — correction se grade tak (Real Media, Jaipur)

**Status: RESEARCHED / UNTESTED** — FFmpeg filters machine par CONFIRMED present hain (2026-11-27), lekin preset values abhi test karke lock nahi hue. Sab values pilot me naap kar lock hongi.

**Ye skill kab use karein:** Edit pipeline ke Step 6 par — jab shots jud jayein aur rang ek jaisa + premium karna ho.

Format: **Technical word** = simple matlab.

---

## 1. Do alag kaam, order pakka hai

| Kaam | Simple matlab | Pehle/Baad me |
|---|---|---|
| **Colour Correction** | Tasveer ko "sahi" karna — brightness, safed rang, saare shots ek jaise | **PEHLE** |
| **Colour Grading** | Tasveer ko "feel" dena — garam, thanda, premium | **BAAD ME** |

Bina correction ke grade lagana = har shot alag rang, cut par jhatka (domain map §10, §14). Ye order kabhi ulta nahi hoga.

## 2. Correction — step by step

1. **Hero Clip chuno** = sabse achha/asal rang wala clip (jo sabse sahi ujla hai). Baaki saare clips ko usi se match karo (**Hero-Clip Matching Method**).
2. **White Balance** = safed ko safed rakhna. Deewar peeli/neeli dikhe to pehle ye theek karo. FFmpeg `colorbalance` se halka sudhaar.
3. **Exposure match** = har clip ki brightness hero clip jitni. FFmpeg `eq` (brightness/contrast/saturation) + `curves` (roshni ka curve).
4. **Jala hua hissa wapas nahi aata** — window safed jal gayi (**blown out**) to edit me wapas nahi aayegi; shoot wala niyam (re_shooting_guide) hi rok hai.

## 3. Segment looks (har hisse ka alag rang)

**Segment-Wise Look** = din/andar/raat ka alag rang, lekin correction ke baad match karke (DX7G style):

| Segment | Look | Savdhaani |
|---|---|---|
| **Din — Exterior** (bahar) | Tez, saaf — aasmaan neela, ghaas hari | Zyada **Saturation** (rang ki tezzi) = cartoon jaisa nakli |
| **Andar — Interior** | Saaf safed deewar, garam halka | **Skin Tone** (chehre ka asal rang) narangi/hara na ho jaye |
| **Raat — Night** | Gehra neela, shaant | Zyada andhera = detail gayab; chehra natural rakho |

Hisso ke beech jhatka na lage — isliye correction pehle sabko ek level par lata hai, grade phir feel deta hai.

## 4. Bachana hai (ye rang asal jaise hi rahenge)

- **Skin Tone** — presenter ka chehra natural. Grade se chehra peela/narangi = galti.
- **Sky** — aasmaan neela par asal jitna; zyada gehra = nakli.
- **Grass** — ghaas hari par asal jitni; neon hari = cartoon.
- RE me asal rang bachana hai — kisi brand palette par rang bandhna (purani dental skill wala tareeka) REJECT hai.

## 5. LUT niyam (ready rang-preset)

**LUT** = rang ka ready preset (.cube file), FFmpeg `lut3d` se lagta hai (CONFIRMED present).

- LUT **shuruaat hai, poora grade nahi** — ek camera ka LUT dusre par bina sudhaar = ganda rang. LUT ke baad `eq`/`curves` se halka sudhaar lazmi.
- **Sirf licence-verified LUT chalega:**
  - **IWLTBAP free LUTs** — unki Conditions of Use: personal **or commercial** allowed; resell/share/redistribute MANA. Terms page 2017 ka hai — download se pehle dobara check (RESEARCHED 2026-11-27).
  - **Clipabay 16 cinematic LUTs** — site CC0 claim karti hai; pack ke andar licence file download par verify hogi, na mile to use nahi (RESEARCHED).
  - **Lutify (CC BY-SA)** — commercial OK lekin attribution + ShareAlike jhanjhat — **STUDY-ONLY**, pehle CC0/IWLTBAP.
  - **freepresets.io free = REJECT** — unke License Terms (updated 2026-06-15): free = **personal, non-commercial only**. Client kaam me chalana = licence todna (C4 galti).
- Har LUT ka licence log entry (naam, source, licence, tareekh) — bina entry use nahi.

## 6. FFmpeg tools (sab machine par CONFIRMED 2026-11-27)

- `eq` — brightness / contrast / saturation / gamma.
- `curves` — roshni ke curve se halka sudhaar.
- `colorbalance` — garam/thanda santulan (white balance fix).
- `lut3d` — .cube LUT lagana.
- Preset values = BUILD-OWN — pilot me test karke lock hongi, abhi koi number "proven" nahi hai.

## 7. Benchmarks (naapne layak)

- Saare shots correction ke baad hero clip se match (cut par rang ka jhatka nahi).
- Chehra natural (peela/narangi/hara nahi); aasmaan/ghaas asal jaisi.
- Segment looks (din tez / andar saaf safed / raat gehra neela) hisso ke beech bina jhatke.
- Har LUT licence log me hai; freepresets free kabhi nahi.
- Jala hua (blown out) hissa grade se "fix" bolna nahi — sach record karo.

## 8. Possible mistakes (mistake register se)

- **B1** — generic LUT thok kar "premium" bolna. Rok: correction pehle, hero-clip matching, halka grade.
- **C4** — unlicensed LUT commercial use (freepresets trap). Rok: sirf IWLTBAP/CC0, licence log.
- **A2** — preset ko "tested" bolna jab test hua hi nahi. Rok: values pilot-lock ke baad hi "locked" kahenge.
- Bina correction grade; zyada saturation se cartoon rang; chehra peela — domain map §10/§14 galti-list.

## 9. QA checks

1. Har cut par rang milta hai? (poori reel dekho, frames nahi — B2)
2. Chehra natural hai har segment me?
3. Aasmaan/ghaas asal jaisi, cartoon nahi?
4. LUT licence log entry hai? Source verified hai?
5. Koi hissa jala hua hai to record me likha hai (chhupaya nahi — A5)?

## Sources
- SKILLS_ASSETS_SOURCING_PLAN.md §1 (#11, #12), §2.2 (is skill ka spec), §3 (LUT licence table, verified 2026-11-27).
- EDITING_DOMAIN_MAP.md §10 (Colour), §14 (benchmarks).
- DECISIONS.md D-015 (3D/2.5D brand-bound — colour system bhi brand ke saath bandha rahega, generic preset REJECT).
- MISTAKE_AND_MISCONDUCT_REGISTER.md (B1, C4, A2, A5).

**Licence trap dobara:** "Free" naam par dhokha — freepresets free = personal only, client kaam = REJECT. Har asset ka licence page download se pehle check (C4).
