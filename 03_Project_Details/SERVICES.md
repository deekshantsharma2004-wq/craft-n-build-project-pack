<!-- Original: /home/hatch/workspace/re-agency-constitution/brand_kit/SERVICES.md -->

# Services — Craft N Build

**Date:** 2026-11-30 | **Status labels:** READY = knowledge/system taiyaar hai · PIPELINE-READY = machine par chal kar prove hua hai (synthetic footage par), asal client footage par pilot baki hai · PLANNED = research/plan taiyaar hai, banana/setup baki hai.
**Pricing is file me NAHI hai** — pricing + payment terms founder ka faisla hai (Rule Book F10 gate). Koi rakam invent nahi ki gayi.

---

## 1. Property Reel Editing — PIPELINE-READY

- **Kya hai:** Raw property clips ko final reel (1080×1920) me badalna — scene cut, silence trim, beat-sync cuts, captions, colour, sound mix, export, QA. Poora flow: ingest → scenes → autocut → captions → grade → soundmix → export → QA.
- **Status:** Pipeline v1 synthetic footage par end-to-end prove hua (1080×1920, −14.0 LUFS naapa gaya; qa_check sahi PASS/FAIL deta hai). **Asal footage par pilot abhi baki hai** — founder ke clips + reference + brief ka intezaar hai (D-016). Masking (text-behind-subject) pipeline v2 me aayega; abhi segment-only realistic hai.
- **Kiske liye:** Jaipur ke real estate agents/brokers, builders/developers, property owners.

## 2. Script + Hook Writing — READY (knowledge)

- **Kya hai:** Reel ki script aur pehle 1–3 second ka hook likhna — viewer ka thumb rukna chahiye. 10 hook types ki library taiyaar hai (HOOKS_LIBRARY.md), script writing + retention ke patterns domain_knowledge/ me hain.
- **Status:** Knowledge taiyaar hai, lekin asal footage par abhi test nahi hua — pilot par prove hoga. Jhootha daava nahi: ye "READY (knowledge)" hai, "proven" nahi.
- **Kiske liye:** Agents/builders jo camera par bolte hain (presenter reels) + voiceover wali property reels.

## 3. Hindi/Hinglish Captions — PIPELINE-READY (ek sach ke saath)

- **Kya hai:** Bolte hue shabdon ke captions — Sumit-style, ek fixed jagah, zor wala shabd bada + brand rang. Bina awaaz dekhne walon ke liye zaroori.
- **Status:** Caption system pipeline me hai. **Sach:** Hindi speech test me caption tool zaroori shabd galat sunta hai (synthetic TTS speech par benchmark FAIL aaya) — isliye pilot par captions **script se banenge** (forced alignment), tool ke shabdon par bharosa nahi. Asal human speech ka test pilot par hoga.
- **Kiske liye:** Har reel ke saath — Hindi/Hinglish bolne wale presenters ke liye khaas.

## 4. Social Media Management — PLANNED

- **Kya hai:** Client ke Instagram/YouTube par reels dalna, caption/hashtag, posting schedule, comments ka jawab — poora page chalana.
- **Status:** Plan BUSINESS_SETUP_BLUEPRINT.md me hai, lekin **accounts abhi setup nahi hue** (Instagram/WhatsApp/Google Business Profile — sab founder ke taps + brand lock ke baad honge). Client delivery/publishing abhi founder-gated hai (D-017).
- **Kiske liye:** Agents/builders jinke paas page chalane ka time nahi hai.

## 5. Landing Page / Website — PLANNED

- **Kya hai:** Property/project ke liye ek-page website — photos, details, site-visit booking form/WhatsApp button. Agency ki apni website bhi isi me aayegi.
- **Status:** Free route verified hai (Cloudflare Pages — commercial allowed; Vercel Hobby business ke liye mana hai, ye trap blueprint me likha hai). **Website abhi bani nahi hai** — brand lock (palette/logo) ke baad banegi. Domain lena paisa-gate hai (founder haan).
- **Kiske liye:** Builders (project launch pages), bade agents (apni pehchaan wali site).

## 6. CRM + WhatsApp Automation (official route only) — PLANNED

- **Kya hai:** **CRM** = leads (interested buyers) ki list aur follow-up ka system. **WhatsApp Automation** = Meta ke official WhatsApp Cloud API se messages bhejna (site-visit reminder, nayi property ki jaankari) — sirf official route, unofficial tools (Evolution API/WAHA) **MANA** hain (number ban ka risk).
- **Status:** Ek-page plan RESEARCHED hai (WHATSAPP_CLOUD_API_PLAN.md — rates Meta ki Oct 2026 rate card se, paisa kharch se pehle official page par dobara confirm honge). **Setup abhi nahi hua** — Meta Business account, number, payment method sab founder ke steps hain, uski haan ke baad honge. CRM lead tracker ka draft (CSV) taiyaar hai.
- **Kiske liye:** Agents/builders jinke paas leads aati hain lekin follow-up miss ho jata hai.

## 7. 3D Floor Plan — PLANNED

- **Kya hai:** Upar se kata hua furnished plan (top view) — buyer ko size/layout ek nazar me samajh aaye. Brochure + reel dono me chalta hai.
- **Status:** Route research ho gaya hai (Sweet Home 3D CPU par chalta hai; stills + slow camera move FFmpeg se). **Tool abhi install/test nahi hua** — quality mid hogi, photoreal nahi (ye sach UNDER_CONSTRUCTION_DOMAIN.md me likha hai). Dimensions RERA carpet-area se match karna lazmi hai.
- **Kiske liye:** Builders (under-construction projects), resale flats ke agents.

## 8. Construction Progress Videos — PIPELINE-READY

- **Kya hai:** Site ki asal footage se mahina-dar-mahina progress video — date ke saath kya bana. Timelapse version bhi (mahino ka kaam 30 sec me). Bharosa banata hai: buyer ko lage paisa sahi jagah lag raha hai.
- **Status:** Phone shoot + hamari pipeline se **abhi ban sakta hai** (₹0 route). Market proof: NCR me ye service monthly retainer par bik rahi hai (Cheel Aerials, DEKHA). **Niyam:** date/milestone kabhi jhootha nahi — purani footage nayi bolkar dikhana fraud hai (RERA risk).
- **Kiske liye:** Builders/developers (under-construction projects/colonies).

## 9. CGI Walkthrough (3D pre-visualization) — PLANNED / FOUNDER-GATED

- **Kya hai:** Jo building abhi bani hi nahi, uska 3D video — bahar se flythrough, andar room-to-room walkthrough. Pre-launch booking ke liye.
- **Status:** **Founder-gated hai** — (1) AI-visuals policy ka faisla pending hai, (2) hamari machine par GPU nahi hai, photoreal CGI video local nahi banega. Raste: Kaggle free GPU sirf practice ke liye (D-023 — client ka paid render Kaggle par kabhi nahi), baad me GPU rent (paisa = founder haan) ya studio outsource. **RERA niyam:** har CGI render par "Artist's Impression" label + RERA number lazmi — asal photo jaisa dikhana mana hai.
- **Kiske liye:** Builders (pre-launch projects) — sirf founder ki haan ke baad offer hoga.

---

## Status ka saar

| # | Service | Status |
|---|---|---|
| 1 | Property Reel Editing | PIPELINE-READY (asal pilot baki) |
| 2 | Script + Hook Writing | READY (knowledge; pilot par prove hoga) |
| 3 | Hindi/Hinglish Captions | PIPELINE-READY (script-based route; asal speech test pilot par) |
| 4 | Social Media Management | PLANNED (accounts setup baki) |
| 5 | Landing Page / Website | PLANNED (brand lock ke baad) |
| 6 | CRM + WhatsApp Automation | PLANNED (official route; founder setup steps baki) |
| 7 | 3D Floor Plan | PLANNED (tool install/test baki) |
| 8 | Construction Progress Videos | PIPELINE-READY (phone shoot + pipeline) |
| 9 | CGI Walkthrough | PLANNED / FOUNDER-GATED (GPU + AI-visuals policy) |

**Ek imaandaar note:** Koi bhi service abhi client ko deliver nahi hui hai. Pehla asal saboot pilot se aayega (founder clips → ek reel → founder verdict). Usse pehle client delivery/publishing/paisa — sab founder-gated hai (D-017).
