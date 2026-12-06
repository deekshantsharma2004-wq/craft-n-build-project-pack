<!-- Original: /home/hatch/workspace/custom-skills/re_caption_style/SKILL.md -->

# RE Caption Style — bubble / kinetic / pill captions (Real Media, Jaipur)

**Status: SYNTHETIC-PROVEN / REAL SPEECH UNTESTED** — caption render (ASS burn-in, Anton/Montserrat fonts) synthetic footage par chal chuka hai (2026-11-27). Hindi asal speech par faster-whisper ka benchmark FAIL aaya tha (critical words galat) — pilot par script-based captions chalenge, asal human speech ka test pilot par hoga.

**Ye skill kab use karein:** Jab presenter bol raha ho ya price/feature zor se bolna ho — har RE reel me captions honge (zyada log bina awaaz dekhte hain). Pipeline ka Step 4 yahi hai (re_edit_pipeline).

Format: **Technical word** = simple matlab.

---

## 1. Teen style — kaun sa kab

| Style | Simple matlab | RE me kab |
|---|---|---|
| **Bubble Captions** | Bade gol mote akshar (Sumit style) | Zor wale shabd — price, BHK, location |
| **Kinetic Type** | Shabd awaaz/beat ke saath pop hote hain | Hook words, features ki list |
| **Pill Highlight** | Shabd ke peeche chhota rang wala dabba | Shaant, saaf look — presenter ki normal baat |

Teeno ek reel me mix ho sakte hain, lekin **ek font, ek rang-system** poori reel me (domain map §14: "Ek font, ek rang-system, ek icon style").

## 2. Sumit placement discipline (sabse zaruri niyam)

Sumit reel audit (R-1) se seekha — **placement discipline** = text ki jagah ka anushasan:

- **Ek jagah, centre** — captions hamesha screen ke ek hi hisse me (neeche-centre, safe zone ke andar). Jagah badalna = galti (domain map §14: "Ek caption jagah").
- **Chhota safed → bada rang wala** — pehle chhota safed shabd (normal baat), phir **Emphasis Word** (zor wala shabd) bada + rang me. Yahi **hierarchy** hai = kya bada, kya chhota.
- **Har shabd bada = koi shabd bada nahi** — hierarchy khatm ho jati hai. Zor wala shabd ek baar me ek hi.
- Text chehre par kabhi nahi (B3 galti). Chehra upar, text neeche-centre.

## 3. Safe zones (surakshit hissa)

**Safe Zone** = screen ka wo hissa jahan platform ke button/caption nahi aate. Text hamesha yahi rahe.

- Upar ~14% khaali, neeche ~20–35% khaali, kinare ~6% khaali.
- **Ye RESEARCHED estimate hai, platform ka official number nahi** (domain map §12) — delivery se pehle live check hoga.
- Neeche text = platform ke caption/button ke neeche dab jayega. Lower third bhi isi niyam me aata hai.

## 4. Timing pipeline (shabd kab dikhe)

1. **Final audio pehle** — captions hamesha lock hue (final) audio par bante hain, script par nahi. Boli aur script me farq hota hai; caption boli ko follow karega.
2. **faster-whisper** (MIT, 27,041★ verified) `word_timestamps=True` se shabd + time. CPU int8.
3. **Hindi/Hinglish savdhaani (sabse zaruri):** Hindi/Hinglish word-timing is setup par **UNPROVEN** hai (GITHUB file: "Hindi/Hinglish accuracy on Jaipur property videos is UNPROVEN until pilot test"). **WhisperX** ki Hindi alignment bhi UNVERIFIED hai.
   - Pehli baar lagao to **10–15 shabd haath se jaancho** — har shabd apni awaaz ke saath hai?
   - Timing fisalti hai to **Phrase-Level fallback** = 2–4 shabd ke tukde ek saath dikhao. Jhootha "word-perfect" dawa mat karo (A2 galti).
4. **Ek samay me 2–4 shabd se zyada nahi** — zyada shabd = padha nahi jata.
5. **Render:** ASS file banao, FFmpeg `ass`/`subtitles` (**libass** = subtitle dikhane wala engine, machine par CONFIRMED) se burn-in karo. **Burn-In** = text video ke andar pakka chipka dena (platform captions par bharosa nahi). Sidecar .srt sirf record ke liye.
6. **Fonts:** Google Fonts (Anton, Archivo Black, Montserrat, Bebas Neue, Oswald, Poppins) — SIL OFL 1.1, commercial OK, font file bechna mana (SKILLS_ASSETS §3). Devanagari ke liye Noto Sans Devanagari — is machine par render test pilot me hoga (UNTESTED yahan).

## 5. Spelling QA (vartani jaanch)

- Auto-caption ko bina dekhe ship karna MANA. Ek galat shabd (price ka number, jagah ka naam, "BHK") = poori reel ki vishwasniyata gayi.
- Price/BHK/sqft wale shabd **sirf client-confirmed facts** se (C5/RERA gate) — caption me bhi wahi number jo confirm hai.
- Roman Hinglish aur Devanagari alag kaam hain — caption kis script me hoga, ye brief me pehle lock karo; beech me badalna nahi.

## 6. Benchmarks (naapne layak)

- Caption jagah poori reel me ek hi; safe zone ke andar (upar ~14%, neeche ~20–35%, kinare ~6% — estimate).
- Emphasis word ek baar me ek; normal shabd chhota safed.
- Ek samay me ≤4 shabd screen par.
- 10–15 shabd haath se timing-jaanch pass (Hindi/Hinglish par lazmi).
- Spelling: price/location/BHK shabd client-confirmed list se mile hue.

## 7. Possible mistakes (mistake register se)

- **B3** — text presenter ke face par / galat masking edge. Rok: placement discipline + regression test.
- **B4** — caption timing awaaz ke peeche bhagna. Rok: 10–15 shabd jaanch, phrase fallback.
- **B6** — locked script ke shabd caption me badal dena. Rok: caption boli likhta hai, fact nahi badalta.
- **A2** — "word-perfect" bolna jab timing fisal rahi ho. Rok: phrase-level rakho, sach bolo.
- **C4** — bina licence font. Rok: sirf OFL/Google Fonts, licence log entry.
- **C5** — caption me galat price/distance claim. Rok: sirf client-confirmed facts.

## 8. QA checks

1. Poori reel captions ke saath dekho (sampled frames nahi — B2 galti).
2. Har caption apne shabd ke saath sync hai? 10–15 shabd jaanche?
3. Text safe zone me hai, chehre par nahi?
4. Spelling sahi hai — khaaskar price, location, BHK?
5. Devanagari/Roman jo lock hua wahi hai, shaping sahi render hua?

## Sources
- SKILLS_ASSETS_SOURCING_PLAN.md §1 (#3, #3b, #3c, #4), §2.2 (is skill ka spec), §3 (fonts licence).
- EDITING_DOMAIN_MAP.md §12 (Text/Captions, safe zones), §14 (benchmarks).
- GITHUB_RESEARCH_RE_EDITING.md Track 2 (faster-whisper/whisper.cpp/WhisperX verified; Hindi UNPROVEN).
- SUMIT_REEL_AUDIT.md via REFERENCE_REGISTER.md (placement discipline, R-1 AUDITED).
- MISTAKE_AND_MISCONDUCT_REGISTER.md (B3, B4, B6, A2, C4, C5).

**Note:** Purani caption_pipeline skill (Tooth Tales) ka *tareeka* (final-audio-first, 10–15 shabd jaanch, phrase fallback) yahan RE ke hisaab se dobara likha hai — uska dental brand content (palette/fonts) copy nahi kiya (founder rule: copy = REJECT).
