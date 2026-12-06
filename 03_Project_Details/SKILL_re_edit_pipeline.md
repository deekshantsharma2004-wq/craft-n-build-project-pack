<!-- Original: /home/hatch/workspace/custom-skills/re_edit_pipeline/SKILL.md -->

# RE Edit Pipeline — raw clips se final reel tak (Real Media, Jaipur)

**Status: SYNTHETIC-PROVEN / REAL FOOTAGE UNTESTED** — pipeline is machine par synthetic footage par end-to-end chal chuka hai (2026-11-27; dobara audit run 2026-11-27: 140s, −14.0 LUFS naapa gaya, qa_check specs PASS). Asal property footage par abhi test nahi hua — pehla pilot wahi hoga, phir hi production.

**Ye skill kab use karein:** Jab raw property clips aa jayein aur final reel (1080×1920) banani ho. Ye master flow hai — caption, colour, sound ki gehri detail unki apni skills me hai (re_caption_style, re_colour_look, re_sound_mix).

Format: **Technical word** = simple matlab.

**Stack sach:** CPU-only Linux VM, GPU nahi, FFmpeg 8.1.2 pehle se hai. ₹0 only — sab free/open-source (licence neeche har step par).

---

## Pipeline (kram yahi hai — order badalna = galti)

### Step 0 — Ingest (clips ko system me lena)
- **Ingest** = clips ko kaam wali jagah par copy karna + record banana.
- **Original kabhi overwrite nahi** — raw file hamesha alag folder me, kaam hamesha copy par. (WORKFLOW.md pilot workflow)
- Har clip ka record: naam, lambai (**duration**), quality (**resolution** = pixel), shoot date, rights (kisne shoot kiya).
- Check: `ffprobe -hide_banner <file>` — lambai, resolution, fps, audio hai ya nahi.

### Step 1 — Scene detection (shot kahan badla)
- **PySceneDetect** = video me shot badalne ki jagah dhoondhne wala tool. BSD-3 licence, commercial OK (5,664★, verified 2026-11-26/27).
- Kaam: lambe walkthrough ko alag-alag shots me todna, taaki edit ke tukde mil jayein.
- Direction: `scenedetect -i <clip> detect-content list-scenes` (exact command pilot me lock hoga — UNTESTED).

### Step 2 — Silence trim (khaali hissa kaatna)
- **auto-editor** = chuppi/dead-air apne aap kaatne wala tool. Unlicense (public domain), commercial OK (6,164★, verified).
- Kaam: presenter ki baat ke beech ke khaali gap, shot ke aage-peeche ka ruka hissa trim karna.
- Savdhaani: zyada kaatne se baat kat jati hai — threshold pilot me test hoga. auto-editor sirf *dhoondhta* hai, faisla Muse ka hai.

### Step 3 — Beat grid (music ki taal ka naksha)
- **librosa** = music ki beat naapne wali library. ISC licence, commercial OK (9,185★, verified).
- **Beat Grid** = har beat ka time (second me) list me. Cuts inhi beats par girenge.
- Detail re_sound_mix me hai. Bina beat grid ke cut = andaz se cut (B4 galti).

### Step 4 — Captions (shabd + timing)
- **faster-whisper** = awaaz se shabd aur unka time nikalne wala tool. MIT licence (27,041★, verified). `word_timestamps=True` built-in.
- Backup: **whisper.cpp** (MIT, CPU-first, word timing "experimental"). **WhisperX** (BSD-2) sirf zarurat par — bhaari hai, Hindi alignment UNVERIFIED.
- Style + render: **FFmpeg `ass`/`subtitles` (libass)** — machine par CONFIRMED present 2026-11-27.
- Poori detail re_caption_style me hai.

### Step 5 — Motion layer (hilte hue design)
- **Remotion** = code se video banane wala tool (kinetic type, price cards, lower thirds). **LICENCE TRAP: NOT open-source — free sirf ≤3 people tak, 4+ par paid Company Licence.** Solo founder = free-eligible; team badi hui to paid (headcount ginne ka tareeka UNVERIFIED — licence text re-check lazmi).
- **Motion Canvas** (MIT, 20,277★, verified 2026-11-27) = free alternative, koi headcount limit nahi — pilot me benchmark hoga.
- **2.5D** = 2D layers ko gehraai dekar 3D jaisa feel (tilt, parallax). Asal **True 3D** (Blender/WebGL) CPU par nahi hoga — REJECT pilot me.
- **D-015: 3D/2.5D motion hamesha brand-bound** — brand ke rang/motion me hi hoga; generic preset = REJECT.
- **Masking / Text Behind Subject** ke liye **rembg** (code MIT) — **LICENCE TRAP: default BRIA model commercial = PAID (REJECT).** Sirf **u2net family** (Apache-2.0 weights) client kaam ke liye allowed hai (BENCHMARKS fresh check 2026-11-27). isnet/birefnet (DIS5K terms) = sirf internal study, client work me MANA. bria-rmbg = REJECT. CPU par slow — sirf chhote hisse (hook 0–15s).

### Step 6 — Colour (rang)
- Order pakka: **Correction pehle** (saare shots ek jaise sahi karna), **Grade baad me** (feel dena). Ulta order = har shot alag rang.
- Tools: FFmpeg `eq` / `curves` / `colorbalance` / `lut3d` — sab CONFIRMED present 2026-11-27.
- Detail re_colour_look me hai.

### Step 7 — Sound (awaaz)
- **Ducking** = bolte hi music apne aap dab jana. FFmpeg `sidechaincompress` — music awaaz se 15–20 dB neeche (RESEARCHED).
- **Loudness** = awaaz kitni tez hai iska naap. Target ≈ **−14 LUFS**, **True Peak ≤ −1 dBTP**. Naap `ebur128` se verify, `loudnorm` two-pass se set karo — loudnorm par andha bharosa nahi.
- Denoise: `highpass` / `afftdn`. Detail re_sound_mix me hai.

### Step 8 — Export (final file)
- **1080×1920, H.264, 30fps, 8–12 Mbps**, audio AAC 48 kHz stereo 128–320 kbps (RESEARCHED specs, domain map §13).
- Ek master file Reels + Shorts dono par chalti hai.
- **Cover/Thumbnail:** profile grid 3:4 crop karta hai — chehra/title beech me rakho. FFmpeg `thumbnail` filter + Pillow (dono present, CONFIRMED).
- Platform specs badalte rehte hain — client delivery se pehle live spec dobara check.

### Step 9 — QA (jaanch)
- re_qa_gate skill chalegi — builder khud approve nahi karega (D-014 watchdog).

## Har effect par D-010 7-point check (lazmi, bina iske effect nahi lagega)
Har effect/transition/motion se pehle likho: (1) kyun lagate hain, (2) kis liye, (3) kaise lagega, (4) possible mistakes, (5) kya galti bilkul nahi karni, (6) achha lagega ya bura, (7) dusri cheez kharab to nahi hogi. (DECISIONS.md D-010, WORKFLOW.md)

## Benchmarks (naapne layak)
- Hook pehle 1–2 sec me; shot 1–3 sec; cut beat/motion par (domain map §14).
- Reel lambai 15–45 sec (RESEARCHED practice).
- Export: 1080×1920 / H.264 / 30fps / 8–12 Mbps — `ffprobe` se verify.
- Loudness: −14 LUFS ±1, peak ≤ −1 dBTP — `ebur128` se naapa hua.
- Original file kabhi overwrite nahi — checksum/record se proof.

## Possible mistakes (mistake register se)
- **B4** — beat/voice sync off, loudness guess karna. Rok: har cheez naapo.
- **B3** — text chehre par / galat masking edge / flicker. Rok: masking regression test har render par (WORKFLOW Part 9.4).
- **B5** — purana text/logo/watermark frame me reh jana. Rok: full-frame QC.
- **B6** — locked brief/script ke shabd badal dena. Rok: locked = lock.
- **B1** — generic/template output ko premium bolna. Rok: D-015 brand-bound motion.
- **C4** — unlicensed music/font/footage. Rok: licence log per asset.
- **D3** — untested tool production me ghusana. Rok: sandbox → benchmark → validate → approval → integrate.
- **A2** — "tested" bolna jab sirf research hua. Rok: is skill ka status RESEARCHED/UNTESTED hi rahega jab tak pilot pass na ho.

## QA checks (is skill ke)
1. Har step ka output khula dekha? (scene list, beat grid, caption timing sample)
2. D-010 check har effect ke liye likha hua hai?
3. Export specs ffprobe se mile? Loudness ebur128 se naapi?
4. Originals untouched hain?
5. Phir re_qa_gate (independent) chalega — yahan pass matlab wahan pass nahi.

## Sources
- SKILLS_ASSETS_SOURCING_PLAN.md §1 (job table, verified tools/licences 2026-11-27), §2.2 (is skill ka spec).
- GITHUB_RESEARCH_RE_EDITING.md (repo pages verified 2026-11-26/27: stars/licence/activity).
- EDITING_DOMAIN_MAP.md §13 (export), §14 (benchmarks).
- DECISIONS.md D-010 (effect rule), D-015 (brand-bound 3D), D-017 (GO scope).
- WORKFLOW.md (pilot workflow, watchdog D-014).
- MISTAKE_AND_MISCONDUCT_REGISTER.md (B1–B8, C4, D3, A2).

**Licence traps dobara:** rembg default BRIA model = PAID, REJECT. Remotion free sirf ≤3 people; Motion Canvas (MIT) alternative. TourVision REJECT (paid APIs + AI video). Koi paid cheez bina founder haan ke nahi (C1).
