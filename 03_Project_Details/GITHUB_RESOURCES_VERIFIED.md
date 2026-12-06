<!-- Original: /home/hatch/workspace/re-agency-constitution/GITHUB_RESOURCES_VERIFIED.md -->

# GitHub Resources — Verified (Real Media, Jaipur RE Video Agency)

**Banaya gaya:** 2026-11-27 · **Verification rule:** har repo ki REAL GitHub page khol kar stars + licence + activity wahan se padha gaya. Jo page khul kar verify nahi hua, wo is list me nahi hai — wo neeche "UNVERIFIED" section me hai.

**Base list (dobara nahi dohrana):** `GITHUB_RESEARCH_RE_EDITING.md` me pehle se verified KEEP — auto-editor, PySceneDetect, faster-whisper, whisper.cpp, WhisperX, librosa, rembg (conditional), Remotion (conditional). Ye file uske UPAR ke naye resources hain.

**Label matlab:**
- **KEEP** = hum use karenge (₹0/free, licence saaf)
- **STUDY-ONLY** = seekhne/samajhne ke liye, abhi production me nahi
- **REJECT** = nahi lenge, wajah ke saath

**Honest note on "last activity":** GitHub page crawl me commit-count aur releases dikhe, lekin har repo ki last-commit DATE nahi padh paya. Jahan date asal me padhi gayi, wahan date likhi hai; baaki jagah commits/releases ko activity ka saboot mana hai. Secondary source (dusri website) se aayi baat par "secondary" likha hai.

---

## 1. Video Editing Automation (scene detection, silence cutting, captions, beat sync)

### MoviePy — KEEP
- **Link:** https://github.com/Zulko/moviepy
- **Stars:** 15,221 · **Licence:** MIT · **Activity:** 1,532 commits, 20 releases, v2.0 current
- **Kya hai:** **MoviePy** (Python se video cut/join/text overlay karne ki library)
- **Humare kaam:** pipeline me chhote programmatic edits (trim, composite, text) jahan FFmpeg command lamba ho jata hai. Dhyaan: FFmpeg direct se slow hai — bade renders FFmpeg hi karega, MoviePy sirf convenience layer.

### pysubs2 — KEEP
- **Link:** https://github.com/tkarabela/pysubs2
- **Stars:** 455 · **Licence:** MIT · **Activity:** 276 commits, PyPI 1.9.1 (Oct 2026) — active
- **Kya hai:** **Subtitle library** (ASS/SRT/WebVTT file banana-badalna; Whisper captions support)
- **Humare kaam:** faster-whisper ke word-timings se **ASS caption file** (animated caption format) banana, phir FFmpeg libass se burn-in. Pipeline v2 ka caption hissa yahi karega.

### ffmpeg-python — KEEP
- **Link:** https://github.com/kkroening/ffmpeg-python
- **Stars:** 11,023 · **Licence:** Apache-2.0 · **Activity:** 458 commits, PyPI 0.1.15
- **Kya hai:** **FFmpeg ka Python wrapper** (complex filter graphs — matlab ek saath kai filters ki chain — Python code me likhne ke liye)
- **Humare kaam:** pipeline ke mushkil filter graphs (overlay, trim+concat, grade chain) ko padhne-layak Python me likhna. Ye sirf command banata hai, asal kaam FFmpeg hi karta hai — isliye speed loss nahi.

### yt-dlp — KEEP (already in use, ab formally verified)
- **Link:** https://github.com/yt-dlp/yt-dlp
- **Stars:** 211,077 · **Licence:** Unlicense (PyInstaller binaries GPLv3+ hote hain — hum pip wala version use karte hain, wo Unlicense hai) · **Activity:** 24,070 commits, 139 releases, nightly builds roz
- **Humare kaam:** reference videos download karna (20 videos isi se aaye the). Sirf research/reference ke liye — kisi ka content apna bol kar kabhi nahi.

### sherpa-onnx — KEEP
- **Link:** https://github.com/k2-fsa/sherpa-onnx
- **Stars:** 16,274 · **Licence:** Apache-2.0 · **Activity:** 2,275 commits, 199 releases — bahut active
- **Kya hai:** **Offline speech toolkit** (ASR = speech-to-text, TTS = text-to-speech, VAD = awaaz kahan hai ye pehchanna, forced alignment = transcript ke har shabd ka exact time nikalna) — sab CPU par, bina internet
- **Humare kaam:** faster-whisper ka backup/partner — khaas taur par **forced alignment** (caption word-timing pakka karne ke liye) aur VAD (silence pehchanna). Model zoo bada hai; har model ki apni licence alag se check karni hogi use se pehle.

### Vosk — KEEP (fast fallback)
- **Link:** https://github.com/alphacep/vosk-api
- **Stars:** 15,296 · **Licence:** Apache-2.0 · **Activity:** 537 commits, 20 releases
- **Kya hai:** **Offline ASR** (20+ languages incl. Hindi + Indian English; model sirf ~50MB; word timings deta hai)
- **Humare kaam:** tez draft transcription jahan Whisper slow pade. Sach: accuracy Whisper-class se neeche hai — final captions ke liye faster-whisper hi rahega, Vosk sirf speed fallback.

---

## 2. Motion Graphics / Programmatic Video (Remotion alternatives)

### Revideo — STUDY-ONLY
- **Link:** https://github.com/midrender/revideo
- **Stars:** 4,247 · **Licence:** MIT · **Activity:** 1,143 commits, 57 tags
- **Kya hai:** **Programmatic video engine** (TypeScript me scene likho, headless render se video banta hai — Remotion jaisa, lekin MIT licence, Remotion wali ≤3-people wali shart nahi)
- **Humare kaam:** Remotion ka free-licence alternative agar kabhi code-based motion graphics chahiye. Abhi STUDY-ONLY kyunki (a) humari pipeline FFmpeg-based hai, (b) isme PostHog telemetry hai (env var se band hoti hai — `DISABLE_TELEMETRY=true`), (c) maintenance speed secondary sources me slow batayi gayi hai (team ab commercial Midrender par hai — secondary, page se confirm nahi).

### Manim Community — STUDY-ONLY
- **Link:** https://github.com/ManimCommunity/manim
- **Stars:** 42,971 · **Licence:** MIT (double-licensed) · **Activity:** 6,402 commits, 37 releases
- **Kya hai:** **Programmatic animation engine** (3Blue1Brown wala; math/educational animation ke liye bana)
- **Humare kaam:** sirf technique seekhne ke liye. RE reels ke liye seedha fit nahi (math-animation focused, cairo/pango dependencies bhaari hain).

---

## 3. AI Voice / TTS (free routes)

### Kokoro — KEEP ⭐ (sabse saaf Hindi route)
- **Link:** https://github.com/hexgrad/kokoro
- **Stars:** 10,405 · **Licence:** Apache-2.0 (code + weights dono) · **Activity:** 71 commits, created 2025-01-10
- **Kya hai:** **82M-param TTS model** (chhota neural voice model, CPU par chal sakta hai). **Hindi supported hai** (lang_code 'h')
- **Humare kaam:** Hindi/Hinglish narration ke liye ekmatra saaf-licence free route jo mila. Dhyaan: ise **espeak-ng** (GPLv3) phonemizer ke roop me chahiye — internal tool ke roop me chalana theek hai, lekin espeak-ng ko kisi band product me pack nahi karna. Voice quality real Hindi clip par test karni baki hai (UNTESTED).

### espeak-ng — KEEP-as-dependency (sirf andar ka auzaar)
- **Link:** https://github.com/espeak-ng/espeak-ng
- **Stars:** 7,061 · **Licence:** GPL-3.0 · **Activity:** 6,536 commits, 6 releases
- **Kya hai:** **Formant TTS** (purani technique, robotic awaaz, 100+ languages) + **phonemizer** (text ko awaaz ke tukdon me todne wala)
- **Humare kaam:** sirf Kokoro ke andar phonemizer ke roop me. Iski apni awaaz robotic hai — client narration ke liye kabhi nahi. GPL hai isliye sirf internal use, distribute nahi.

### Chatterbox (Resemble AI) — STUDY-ONLY ⚠️ retired
- **Link:** https://github.com/resemble-ai/chatterbox
- **Stars:** 28,147 · **Licence:** MIT · **Activity:** 43 commits, 1 release, created 2025-04-23
- **Kya hai:** **Voice-cloning TTS** (23+ languages incl. Hindi + dedicated Hindi finetune; Nano model CPU par 3x realtime — README ka daawa)
- **Kyun STUDY-ONLY:** (1) Repo ke README me khud likha hai — **"As of August 2026, Chatterbox is retired research and is no longer maintained"** (koi update/support nahi milega). (2) Har output me **PerTh watermark** (chhupa hua nishan) ghusa hota hai. (3) Bade models humari 1.5-CPU machine par bahut slow honge. Licence saaf hai (MIT) isliye seekhne/test ke liye rakha hai, production route nahi.

### Coqui TTS fork (idiap/coqui-ai-TTS) — code STUDY-ONLY, XTTS weights REJECT ⚠️ licence trap
- **Link:** https://github.com/idiap/coqui-ai-TTS
- **Stars:** 2,356 · **Licence (code):** MPL-2.0 · **Activity:** 5,438 commits, 22 releases (original coqui-ai/TTS unmaintained hai, ye uska maintained fork hai)
- **⚠️ LICENCE TRAP:** Iska mashhoor model **XTTS-v2** (voice cloning, Hindi incl.) ke **weights Coqui Public Model License 1.0.0** par hain — **sirf non-commercial use, aur generated audio (output) par bhi yahi pabandi hai** (asal LICENSE.txt ka text padh kar verify kiya: "This license allows only non-commercial use of a machine learning model and its outputs"). Coqui company band ho chuki hai, commercial licence khareedne ka raasta bhi nahi. **Client ke kaam me XTTS kabhi nahi.**

### Piper — STUDY-ONLY ⚠️ archived + licence badla
- **Link:** https://github.com/rhasspy/piper
- **Stars:** 11,335 · **Licence:** MIT · **Status: ARCHIVED** — development `OHF-Voice/piper1-gpl` par chala gaya hai (GPL licence wala successor)
- **Kya hai:** tez local neural TTS (Home Assistant/Nabu Casa ecosystem)
- **Kyun nahi:** Hindi voice nahi hai; har voice model ki licence alag hai (kuch voices restrictive hain — README warning); naya version GPL hai. Humare Hindi kaam ke liye fit nahi.

### edge-tts — REJECT ⚠️ licence trap
- **Link:** https://github.com/rany2/edge-tts
- **Stars:** 12,657 · **Licence:** GitHub par "Other (NOASSERTION)", repo me gpl-3.0.txt
- **Kyun REJECT:** Ye Microsoft Edge ke **online TTS service ka unofficial client** hai — matlab Microsoft ki service ko bina ijazat program se bulana. Output audio par Microsoft ki koi commercial licence nahi hai, aur service kabhi bhi band/block ho sakti hai. Client kaam ke liye asurakshit — nahi lenge.

### Bark (Suno) — STUDY-ONLY ⚠️ licence me gadbad
- **Link:** https://github.com/suno-ai/bark
- **Stars:** UNVERIFIED (repo page khul kar nahi padha; sirf search snippets mile) · **Licence:** repo README MIT kehta hai, LEKIN Hugging Face model card par `cc-by-nc-4.0` (non-commercial) tag hai — **dono me takraav hai, bina suljhaye use nahi karna**
- **Kya hai:** **Generative text-to-audio** (sirf TTS nahi — hasna, music, sound effects bhi; Hindi 13 languages me listed)
- **Kyun STUDY-ONLY:** licence takraav + code 2023 se update nahi (secondary) + output prompt se bhatak sakta hai (README khud kehta hai) + GPU-bhaari. Coqui fork ke andar bhi Bark implementation hai.

---

## 4. Background Removal / Masking

### backgroundremover — KEEP (rembg ka video-native alternative)
- **Link:** https://github.com/nadermx/backgroundremover
- **Stars:** 8,198 · **Licence:** MIT · **Activity:** 190 commits, 28 releases
- **Kya hai:** **Video background removal CLI** (transparent .mov output, poora folder batch, matte key) — models wahi u2net family (Apache-2.0) jo rembg use karta hai
- **Humare kaam:** masking wale hook segments (text-behind-head jaisi technique) ke liye rembg se zyada video-friendly route. PyTorch chahiye — CPU par slow rahega, isliye sirf chhote segments par (pipeline v2).

### MODNet — STUDY-ONLY (stale)
- **Link:** https://github.com/ZHKKKe/MODNet
- **Stars:** 4,390 · **Licence:** Apache-2.0 · **Activity:** last push 2024-05-06 (GitHub API se padha) — ~2.5 saal se stale, 71 open issues
- **Kya hai:** **Portrait matting** (insaan ko background se saaf kaatna; halka model 6.5M params, ONNX possible)
- **Kyun STUDY-ONLY:** licence saaf hai lekin project thanda pada hai. rembg/backgroundremover hi primary rahenge.

---

## 5. Colour Grading (LUTs / tools)

### lutgen-rs — STUDY-ONLY
- **Link:** https://github.com/ozwaldorf/lutgen-rs
- **Stars:** 610 · **Licence:** MIT · **Activity:** 443 commits, 37 releases
- **Kya hai:** **Hald CLUT generator** (colour palette se ek lookup-table image banana, jise FFmpeg ka `haldclut` filter video par lagata hai)
- **Humare kaam:** abhi humari grade presets FFmpeg filters (eq/curves/colorbalance) se banti hain — wahi primary rahegi. lutgen tab kaam aayega jab brand palette se ek fixed "look" ko CLUT bana kar har reel par ek jaisa lagana ho. Desktop-theming se aaya tool hai, isliye STUDY-ONLY.

**Note:** FFmpeg ke apne `lut3d` (.cube file) aur `haldclut` filters pehle se humare paas hain — koi alag tool nahi chahiye. Free .cube LUT packs internet par milte hain lekin har pack ki licence alag se verify kiye bina list me nahi dala gaya (UNVERIFIED section dekho).

---

## 6. Asset Sources (fonts / icons / SFX / music)

### google/fonts — KEEP
- **Link:** https://github.com/google/fonts
- **Stars:** 20,814 · **Licence:** zyadatar fonts **SIL Open Font License 1.1 (OFL)**, kuch Apache 2.0, Ubuntu fonts UFL · **Activity:** 15,647 commits — bahut active
- **Kya hai:** Google Fonts ki saari font files ka official repo. Har font family ke folder me uski apni licence file hoti hai
- **Humare kaam:** brand fonts (Anton, Montserrat ExtraBold jaise proposed fonts) yahin se lene ka saaf raasta. **Rule:** jo font use karo, uske folder ki licence file padh kar confirm karo — OFL fonts commercial use me free hain, lekin kuch me Reserved Font Name hota hai (font badlo to naam badalna padta hai).

### Iconify — KEEP
- **Link:** https://github.com/iconify/iconify
- **Stars:** 6,419 · **Licence:** MIT (framework) · **Activity:** 1,560 commits
- **Kya hai:** **Universal icon framework** (200+ icon sets, ~300,000 icons — Font Awesome, Material, Feather wagera ek hi jagah se SVG me milte hain)
- **Humare kaam:** reels/posters ke liye icons (location pin, phone, area/size icons). **Rule:** framework MIT hai lekin **har icon set ki licence alag hai** — jo set use karo uski licence pehle dekho (kuch CC-BY hain jinme credit dena padta hai).

**SFX/music note:** GitHub par koi ek bada verified free SFX/music repo nahi mila jo licence ke saath saaf ho. Music/SFX ke liye humara maujooda raasta (licence-checked free sources, `SKILLS_ASSETS_SOURCING_PLAN.md` me) hi chalega — bina verify kiye koi naya source list me nahi dala.

---

## 7. Workflow / CRM / Lead Tools (small agency, open-source)

### n8n — KEEP-conditional ⚠️ (sirf internal automation, bechna/host karna mana)
- **Link:** https://github.com/n8n-io/n8n
- **Stars:** 211,432 · **Licence:** **Sustainable Use License** (fair-code — ye asal open-source NAHI hai) · **Activity:** 27,782 commits, 912 releases — bahut active
- **Kya hai:** **Workflow automation** (bina code ke apps ko jodna — form aaya → sheet me gaya → WhatsApp gaya, aisi chain banana)
- **⚠️ LICENCE SHART:** Apne business ke andar use karna theek hai, lekin ise clients ko **hosted service ki tarah bechna/competing service banana mana hai**; `.ee` files Enterprise Licence par hain. Humare liye: sirf apni internal automation (lead follow-up chain wagera) — client ko "n8n service" kabhi nahi bechni.

### Twenty CRM — STUDY-ONLY ⚠️ licence UNVERIFIED
- **Link:** https://github.com/twentyhq/twenty
- **Stars:** 61,532 · **Licence:** GitHub page par "Other (NOASSERTION)" — asal LICENSE file khul kar verify NAHI ho payi (page error aaya, dobara try nahi kiya). Secondary sources kehte hain AGPL-3.0 + kuch Enterprise-licensed files — **ye baat page se verify nahi hui**
- **Activity:** 19,404 commits, 161 releases — bahut active
- **Kya hai:** **Open-source CRM** (Salesforce jaisa customer/lead management; self-host free via Docker)
- **Kyun STUDY-ONLY:** (1) licence verify nahi hui, (2) bhaari stack hai (NestJS + PostgreSQL + Redis + React) — humari chhoti machine aur abhi ke stage ke liye zyada hai. Lead system ki zarurat padne par pehle licence file padhni hogi.

### Chatwoot — STUDY-ONLY
- **Link:** https://github.com/chatwoot/chatwoot
- **Stars:** 40,583 · **Licence:** GitHub par "Other (NOASSERTION)"; README MIT kehta hai, `enterprise/` folder alag licence par hai (secondary) · **Activity:** 7,223 commits, 155 releases
- **Kya hai:** **Omnichannel inbox** (WhatsApp/Instagram/email sab chats ek jagah)
- **Kyun STUDY-ONLY:** bhaari Rails + Postgres + Redis stack; abhi humare paas itne leads hi nahi ki inbox tool chahiye. Baad me jab lead volume bade, tab sochenge — pehle licence pakki karke.

### Evolution API — REJECT (unofficial WhatsApp route)
- **Link:** https://github.com/evolution-foundation/evolution-api
- **Stars:** 10,212 · **Licence:** GitHub par "Other (NOASSERTION)"; README Apache 2.0 + extra brand-protection shartein kehta hai · **Activity:** 2,635 commits, 55 releases
- **Kyun REJECT:** Iska main raasta **Baileys** hai — WhatsApp Web ka **unofficial** protocol (bina Meta ki ijazat ke program se WhatsApp chalana). Isse **number ban hone ka risk** hai aur ye humare "official route only" niyam ke khilaf hai. Ye official Cloud API bhi support karta hai, lekin tab ye beech ki faltu parat hai — official route chahiye to Meta Cloud API seedha use hoga.

### WAHA — REJECT (unofficial WhatsApp route)
- **Link:** https://github.com/devlikeapro/waha
- **Stars:** 7,943 · **Licence:** Apache-2.0 · **Activity:** 2,464 commits, 196 releases
- **Kyun REJECT:** Ye bhi WhatsApp Web par chalne wala **unofficial** REST API hai (QR scan karke number jodta hai). Licence saaf hai lekin raasta unofficial hai — ban risk + official-route niyam. Nahi lenge.

---

## 8. Agent / Team Frameworks

### LangGraph — STUDY-ONLY
- **Link:** https://github.com/langchain-ai/langgraph
- **Stars:** 45,500 · **Licence:** MIT · **Activity:** 7,330 commits, 609 releases
- **Kya hai:** **Stateful agent orchestration** (AI agents ko steps me chalana, beech me rukna/resume karna — badi companies use karti hain, README ke mutabik Klarna/Replit/Elastic)
- **Kyun STUDY-ONLY:** humara system Muse-based hai (orchestration pehle se hai). Ye tab kaam aayega jab kabhi apna alag agent product banana ho — abhi nahi.

### CrewAI — STUDY-ONLY
- **Link:** https://github.com/crewAIInc/crewAI
- **Stars:** 61,318 · **Licence:** MIT · **Activity:** 3,290 commits, 259 releases
- **Kya hai:** **Multi-agent framework** (role-based agent teams — "Crews" aur event-driven "Flows")
- **Kyun STUDY-ONLY:** wahi wajah — Muse system me agent teams pehle se banti hain. Seekhne ke liye theek hai, apnane ki zarurat nahi.

---

## UNVERIFIED (page khul kar verify nahi hua — list me nahi, sirf record ke liye)

- **Twenty CRM ka asal licence** — LICENSE file kholne par page error (503) aaya; dobara try nahi kiya. AGPL-3.0 + Enterprise files wali baat secondary sources se hai.
- **Bark (suno-ai/bark) ke stars** — repo page khul kar nahi padha gaya; sirf search snippets mile (ek Instagram post 39,000+ stars kehta hai — secondary, bharosa nahi).
- **Free .cube LUT packs** (internet par kai packs hain) — kisi ek pack ki licence asal page par verify nahi ki gayi, isliye koi pack list me nahi dala.
- **Revideo ki maintenance speed** — "slow ho gayi hai" wali baat secondary source se hai; repo page par commits dikhe lekin last-commit date nahi padh paya.
- **Chatterbox Nano ka "CPU par 3x realtime"** — ye README ka daawa hai, humari machine par test nahi hua.

---

## Summary (ek nazar me)

**Naye KEEP (10):** MoviePy, pysubs2, ffmpeg-python, yt-dlp, sherpa-onnx, Vosk, Kokoro, backgroundremover, google/fonts, Iconify
**Conditional (2):** espeak-ng (sirf Kokoro ke andar ka auzaar), n8n (sirf internal automation)
**STUDY-ONLY (12):** Revideo, Manim, Chatterbox, Coqui code, Piper, Bark, MODNet, lutgen-rs, Twenty, Chatwoot, LangGraph, CrewAI
**REJECT (4):** edge-tts, XTTS-v2 weights, Evolution API, WAHA

**Licence traps jo mile:**
1. **edge-tts** — Microsoft ki service ka unofficial client; output par koi commercial licence nahi.
2. **XTTS-v2 weights** — Coqui Public Model License: non-commercial only, output bhi bandha hua; company band, licence khareedna bhi mumkin nahi.
3. **n8n** — Sustainable Use License (open-source nahi): andar use theek, bechna/host karna mana.
4. **Piper** — purana repo archived; naya version GPL; har voice ki licence alag.
5. **Bark** — repo MIT kehta hai, model card non-commercial kehta hai — takraav suljhe bina use nahi.
6. **Chatterbox** — MIT hai lekin retired (Aug 2026) + har output me watermark.

**₹0 rule check:** upar ke saare KEEP free hain; koi paid-only tool list me nahi dala gaya.
