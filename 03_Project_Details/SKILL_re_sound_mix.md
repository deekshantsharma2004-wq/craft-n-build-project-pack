<!-- Original: /home/hatch/workspace/custom-skills/re_sound_mix/SKILL.md -->

# RE Sound Mix — music, beat, ducking, loudness (Real Media, Jaipur)

**Status: SYNTHETIC-PROVEN / REAL SPEECH UNTESTED** — loudness −14.0 LUFS synthetic par naapa gaya (2026-11-27, ebur128 verify); beat_sync error mean 19ms (synthetic click track). Ducking asal bolne par abhi kaan se verify nahi hua — pilot par hoga.

**Ye skill kab use karein:** Edit pipeline ke Step 7 par — jab video jud jaye aur awaaz (bolna + music + SFX) final karni ho.

Format: **Technical word** = simple matlab.

---

## 1. Licence niyam (sabse pehle — bina iske kuch nahi)

- **Licence Register Entry lazmi** — har music/SFX ka record: naam, source, licence, tareekh. **Bina entry = use nahi hoga** (C4 galti rok).
- **Trending Instagram audio / film gaane client kaam me MANA** — bina licence proof ke nahi chalenge, chahe kitne hi popular hon.
- Licence-clean sources (SKILLS_ASSETS §3, RESEARCHED):
  - **Music:** Pixabay Music (Content License — direct page blocked thi, download se pehle recheck), Mixkit Music (**online uses only**; CD/TV/radio/game MANA — SFX ka licence isse alag hai), YouTube Audio Library (YouTube ke bahar verify alag se).
  - **SFX:** Pixabay SFX, Mixkit SFX (Free License official text padha), Freesound **sirf CC0** (CC BY-NC = commercial MANA), ZapSplat free = credit lazmi.
- Har asset ka licence page download se pehle check — "free mili cheez = bechne ke kaam me free nahi hoti."

## 2. Beat sync (cut taal par)

- **Beat Sync** = cut music ki beat par girna — tez pacing ki jaan.
- **librosa** (ISC licence, 9,185★ verified) `beat_track` se **Beat Grid** banta hai = har beat ka time list me.
- Cuts beat grid ke sabse paas wale frame par rakho. Beat galat pakadna = cut hamesha late (B4 galti).
- **Tool (2026-11-27, F-11 fix):** `pipeline/beat_sync.py` — beats nikaalta hai aur cuts ko ±250ms ke andar wale beat par snap karta hai (voice-led: shabd pehle, beat dusra). Synthetic click track par test PASS: beat detection error mean 19ms (BENCHMARKS.md). Asal music par pilot me pakka hoga. Run_pipeline me abhi auto-juda nahi hai — alag se chalana padta hai.
- Music ghar ki keemat/mood se match kare (Aaun Day 11 seekh) — tez gaana shaant ghar par = ulta feel.

## 3. Ducking (bolte hi music dabna)

- **Ducking** = presenter bolna shuru kare to music apne aap neeche, rukte hi wapas upar.
- Tool: FFmpeg **`sidechaincompress`** (CONFIRMED present) — awaaz ko "sidechain" bana kar music dabana.
- Number: music awaaz se **15–20 dB neeche** (RESEARCHED practice, domain map §11). **dB** = awaaz ki tezzi ka naap.
- Galti: music awaaz ko kha jana (bolna samajh na aana) — ducking itna rakho ki har shabd saaf sune.

## 4. Loudness master (awaaz ka final level)

- **LUFS** = awaaz kitni tez sunai deti hai, iska naap. **dBTP** = sabse unchi choti (true peak) ka naap.
- Target: **≈ −14 LUFS, True Peak ≤ −1 dBTP** (common practice — platforms ne official number publish nahi kiya, RESEARCHED).
- **Naap pehle, set baad me:**
  1. `ebur128` se current loudness **naapo** (ye sirf naapta hai).
  2. `loudnorm` **two-pass** (pehle naap, phir usi hisaab se set) ya **ffmpeg-normalize** helper (MIT, 1,545★, verified 2026-11-27) se target par lao.
  3. Dobara `ebur128` se **verify** karo — loudnorm par andha bharosa nahi (B4: "loudness guess karna" galti hai).
- Zyada tez banana = platform khud neeche kar dega, quality ghategi.

## 5. Denoise + room tone (saaf awaaz)

- **Denoise** = pankha/goonj ki awaaz halki saaf karna. Tools: `highpass` (neeche ki bhari awaaz kaatna), `afftdn` / `arnndn` (shor saaf karna) — sab CONFIRMED present.
- Savdhaani: zyada denoise = awaaz robot jaisi. Halka rakho; goonj (**echo**) poori saaf nahi hoti — shoot wala niyam (pankha band) hi asal rok hai.
- **Room Tone** = kamre ki khaali awaaz (shoot me 5 sec record). Cut ke beech khamoshi ki jagah room tone bharo — khaali sannata ajeeb lagta hai.

## 6. SFX exact frame par

- **SFX** = whoosh/pop/click jaisi chhoti awaazein. Transition/text ko mehsoos karati hain.
- Tool: `adelay` (awaaz ko exact time par khiskana) + `amix` (awaazein milana) — SFX usi frame par gire jahan text/transition aata hai.
- Har jagah whoosh = shor. SFX sirf wahan jahan D-010 check pass ho (kyun/kis liye likha ho).

## 7. Benchmarks (naapne layak)

- Loudness: −14 LUFS ±1, peak ≤ −1 dBTP — `ebur128` se naapa hua (guess nahi).
- Ducking: music awaaz se 15–20 dB neeche; har shabd saaf sunai de.
- Beat sync: cuts beat grid par (naap kar, andaz se nahi).
- Har music/SFX ka licence register entry maujood; trending/film audio zero.
- SFX exact frame par; room tone cuts me bhara hua.

## 8. Possible mistakes (mistake register se)

- **B4** — beat/voice sync off; loudness guess karna. Rok: naapo (librosa, ebur128).
- **C4** — unlicensed music/font/footage commercial use. Rok: licence register, trending audio MANA.
- **A2** — "−14 LUFS hai" bolna bina naape. Rok: ebur128 output hi proof hai.
- **B1** — har jagah whoosh thok kar "premium" bolna. Rok: D-010 check har SFX par.
- Music ka mood ghar se ulta; denoise zyada karke robot awaaz — domain map §11 galti-list.

## 9. QA checks

1. `ebur128` se final loudness naapi? Number record me hai?
2. Poori reel suno — har shabd saaf hai? Music dabta hai bolne par?
3. Cuts beat par girte hain? SFX exact frame par hai?
4. Licence register me har track/SFX ki entry hai?
5. Room tone cuts me hai, sannata nahi?

## Sources
- SKILLS_ASSETS_SOURCING_PLAN.md §1 (#7, #8, #9, #10), §2.2 (is skill ka spec), §3 (music/SFX licence table).
- EDITING_DOMAIN_MAP.md §11 (Sound), §14 (benchmarks).
- GITHUB_RESEARCH_RE_EDITING.md Track 4 (librosa verified).
- DECISIONS.md D-010 (har effect/SFX par 7-point check).
- MISTAKE_AND_MISCONDUCT_REGISTER.md (B4, C4, A2, B1).

**Licence trap dobara:** Mixkit Music ka licence SFX se alag hai (online only). Freesound CC BY-NC = commercial MANA. ZapSplat free = credit lazmi. Bina licence page check kiye koi sound nahi.
