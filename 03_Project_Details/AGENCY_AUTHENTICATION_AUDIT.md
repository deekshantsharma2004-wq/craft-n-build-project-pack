<!-- Original: /home/hatch/workspace/re-agency-constitution/AGENCY_AUTHENTICATION_AUDIT.md -->

# AGENCY AUTHENTICATION AUDIT — Real Media (2026-11-27)

**Founder order:** "Agency setup karo; skills/folders authenticate karo benchmark ke saath — sirf folder-folder hi to nahi hai, andar content hai to sahi na? Kami/improvement/miss batao, sab fix karo. Errors, failure reasons — business model aur quality badhane wali cheezein dekho."

**Tareeka:** Har skill file khol kar padhi, MASTER_FOLDER ki har file ka size/content check, pipeline asal me chalayi (fresh run), frames khud dekhe, qa_check chalaya. Har score ke saath saboot. Jhootha PASS nahi.

---

## (a) Skills Scorecard — 7 skills khol kar padhi

Score = content depth + correctness + usability (1–10). Saboot = file me asal me kya hai.

| Skill | Lines | Score | Saboot / Kami |
|---|---|---|---|
| re_shooting_guide | 91 | **8/10** | Asal content hai: phone settings, 6-shot list, lighting, moves, benchmarks, QA. Kami: asal shoot par test nahi (file khud kehti hai). Founder ke liye sabse usable skill. |
| re_edit_pipeline | 103 | **8/10** | Poora 9-step flow, har step par tool+licence, D-010, benchmarks, mistakes. Kami: Remotion/Motion Canvas abhi pipeline me jude nahi (file me hai, code me nahi) — pilot me FFmpeg-only chalega. Status line purani thi — **is audit me fix ki** (ab SYNTHETIC-PROVEN). |
| re_caption_style | 87 | **8/10** | 3 styles, Sumit placement discipline, safe zones, spelling QA, Hindi warning saaf. Kami: Devanagari render test nahi. Status line fix ki. |
| re_colour_look | 95 | **7/10** | Correction→grade order, hero-clip method, LUT licence table (IWLTBAP/CC0/freepresets-REJECT). Kami: preset values UNTESTED (file khud kehti hai) — asal footage par naapna baki. |
| re_sound_mix | 88 | **8/10** | Licence register rule, beat sync, ducking, LUFS two-pass, denoise. Kami: ducking kaan se verify nahi. Status line fix ki. |
| re_reference_decode | 103 | **8/10** | Two-version rule, OBSERVED/INFERRED/UNVERIFIED labels, side-by-side compare, masking regression. Kami: decode→build cycle kabhi chala nahi. |
| re_qa_gate | 96 | **9/10** | Sabse mazboot: full checklist, claim gate (price/RERA), licence gate, verdict rule. qa_check.py iska automated hissa hai aur asal me chalta hai (neeche saboot). Status line fix ki. |

**Nateeja:** Skills khaali/placeholder NAHI hain — har ek me asal steps, benchmarks, galti-lists, licence traps hain. Ek bhi skill "sirf naam" nahi hai. Sab ki ek hi kamzori: **asal footage par test nahi hua** — aur ye baat har file khud imaandari se kehti hai.

---

## (b) MASTER_FOLDER Content Report

- **Kul files:** 60+ .md files, 5,773 lines (wc se naapa). **Koi khaali file nahi** (sabse chhoti file 25 lines — AGENTS.md, usme asal roles hain). **Koi duplicate nahi** (md5 check — ek bhi duplicate hash nahi mila).
- **01_RULES (9 files):** RULE_BOOK 353 lines (~185 rules), FAILURE_AUDIT 334, FAILURE_SOLUTIONS 360, SECTION_WISE_MISTAKES 267 — sab asal content. Ek purani galat line mili (RULE_BOOK F7: "working name hai") — **fix ki**.
- **02_DOMAIN_DECODE (18 files + 5 originals):** Har file 36–60 lines, 18th (Under Construction) 305 lines. Har file me: matlab, techniques, benchmark, possible/nahi (sach), galtiyan, rules. Honesty labels (UNTESTED/UNVERIFIED/RESEARCHED) har file me hain. Kami: 01–17 files patli hain (36–49 lines) — depth pilot ke baad badhegi, abhi ye "map" hain, "kitab" nahi. Sach yahi hai.
- **03_TEAM_AND_SKILLS (12 files):** 7 skill summaries asal skills se milti hain (diff check kiya — summary chhoti hai, galat nahi). SKILL_REGISTRY updated hai (purani "EMPTY" wali galti fix ho chuki thi). GITHUB_RESOURCES 235 lines.
- **04_REFERENCES (5 files):** INDEX me 20 videos, har ek ke saath KYUN LIYA/QUALIFICATION/SEEKH. Ek reel (DZuK_mjN_JL) abhi UNVERIFIED hai — audit baki (founder ke kehne par hoga).
- **05_BRAND_AND_SYSTEM (6 files):** BRAND_MOTION_SYSTEM 427 lines — 3 palettes hex codes ke saath, lekin **PROPOSED, lock nahi**. Ek purani line ("final name bhi pending") — **fix ki**. SETUP_CHECKLISTS 130 lines (Instagram/WhatsApp/GBP ke step-by-step founder steps taiyaar hain).
- **Copies vs originals:** 9 files ki copies originals se sirf 2 lines (header) se alag hain — matlab copies taaza hain. Lekin ye system ka risk hai: original badle to copy purani padegi (FAILURE_AUDIT F-28 pehle se likha hai).

**Nateeja:** Folder-folder nahi hai — andar asal content hai. Kachra bhi hai: project root me scratch files (deephomes-search-raw.xml 197K, deephomes-posts.json 163K, enriched JSON, thumb jpg), references_videos/_excluded me 52MB reject videos, pipeline/work 46MB purane renders. Ye kaam ke nahi — saaf karna chahiye (founder ki haan se, delete = uska faisla).

---

## (c) Pipeline Fresh Run — asal me chalaya (2026-11-27, is audit me)

Input: synthetic_rooms.mp4 (20s) + transcript + synthetic music, preset=day. **Kul samay: 140.05s.**

| Step | Result | Saboot |
|---|---|---|
| preflight | PASS | lockfile version check 0.28s |
| ingest | PASS | ffprobe: 1080×1920, 30fps, 20.0s |
| scenes | PASS | PySceneDetect ne 3 scenes pakde (0–7, 7–14, 14–20s) |
| autocut | PASS (primary tool) | auto-editor ne 3.2s kaata (20.0 → 16.8s) — fallback NAHI chala |
| captions | FALLBACK (sach) | faster-whisper chala lekin synthetic tones me speech nahi mili → transcript fallback, 16 words, ASS burn-in hua |
| grade | PASS (preset UNTESTED) | day preset laga |
| soundmix | PASS | ebur128 verify: **−14.0 LUFS**, true peak −9.4 dBTP |
| export | PASS (bitrate kam) | 1080×1920 H.264 30fps, lekin **5.24 Mbps** (target 8–12) — synthetic simple content ki wajah se |
| qa_check | FAIL (sahi pakda) | Specs+loudness PASS; FAIL = bitrate 5.2 Mbps + licence log gayab. `--captions-burned` ke saath bhi 2 FAIL rahe — watchdog jhootha PASS nahi deta |

**Frames khud dekhe:** 2s aur 8s ke frames me captions saaf burn hue hain ("Ye hai", "sabse bada 3 BHK"), font sahi hai (Montserrat/Anton), jagah neeche-centre safe zone me hai. Footage synthetic test-pattern hai (isiliye rang-biranga dikhta hai) — ye machine-test hai, dekhne layak video nahi, founder ko nahi jayega (rule U20).

**Blender:** `~/tools/blender/blender --version` → **Blender 4.2.9 LTS** — installed hai, claim sahi hai.

**Fonts:** fc-list me Anton + Montserrat ExtraBold maujood — claim sahi hai.

**Nateeja:** Pipeline asal me chalti hai. Kamzoriyan wahi hain jo pehle se likhi hain: Hindi asal speech untested, grade presets untested, bitrate asal footage par naapna baki, masking pipeline me auto-juda nahi.

---

## (d) Agency Setup Checklist — asal agency ko kya chahiye vs hum kahan hain

| # | Cheez | Status | Kya banana baki hai |
|---|---|---|---|
| 1 | Naam | **HAI** | Real Media FINAL (D-018). Clearance waive — risk record hai. |
| 2 | Logo | **NAHI HAI** | Banana baki — palette pick ke baad. Founder verdict lagega. |
| 3 | Rang (palette) | **ADHOORA** | 3 options taiyaar (hex codes ke saath). Founder ko 1 chunna hai. |
| 4 | Font | **ADHOORA** | Anton + Montserrat installed (OFL). Lock founder karega. |
| 5 | Instagram account | **NAHI HAI** | Checklist taiyaar (SETUP_CHECKLISTS). Brand lock ke baad founder ke steps se banega. |
| 6 | WhatsApp Business | **NAHI HAI** | Checklist + Cloud API plan taiyaar. Number founder tay karega. |
| 7 | Google Business Profile | **NAHI HAI** | Checklist taiyaar. Brand lock ke baad. |
| 8 | Portfolio / sample reel | **NAHI HAI** | Pilot hi sample banega — founder ke clips par atka hai (D-016). |
| 9 | Pricing / packages | **NAHI HAI** | F10 founder-gated. Market benchmarks hain (progress video ₹9,999/mo NCR), hamari rakam founder tay karega. |
| 10 | Quotation format | **ADHOORA → ab DRAFT HAI** | Is audit me template banaya (business_setup/QUOTATION_TEMPLATE.md). Founder approval baki. |
| 11 | Client agreement/contract | **ADHOORA → ab DRAFT HAI** | Draft banaya. Vakil se check lazmi (F6). |
| 12 | Invoice / GST | **ADHOORA → ab DRAFT HAI** | Template banaya. GST chahiye ya nahi — CA/founder faisla, UNVERIFIED. |
| 13 | CRM / lead tracking | **ADHOORA → ab STRUCTURE HAI** | CSV tracker banaya (business_setup/CRM_LEAD_TRACKER.csv). Asal CRM software baad me. |
| 14 | Client onboarding process | **ADHOORA → ab CHECKLIST HAI** | Checklist banayi (business_setup/CLIENT_ONBOARDING_CHECKLIST.md). |
| 15 | Delivery process | **HAI (kagaz par)** | WORKFLOW 10-step + QA gate + watch-before-send. Asal delivery kabhi hui nahi. |
| 16 | Payment terms | **NAHI HAI** | Founder tay karega (advance kitna, late fee). Templates me jagah chhodi hai. |
| 17 | RERA compliance | **ADHOORA** | Act ke niyam Gazette se VERIFIED (Sec 3/9/10/11(2)). Rajasthan portal live check + "Real Media agent hai ya nahi" wala sawaal vakil se baki. |
| 18 | Domain / website | **NAHI HAI** | Domain kharidna = paisa = founder gate. Website baad me (₹0 route: free hosting possible). |
| 19 | Business email | **NAHI HAI** | Founder tay karega kaun sa email. |
| 20 | Team / roles | **HAI (kagaz par)** | 7 roles defined. Asal me ek Muse + subagents — ye sach pehle se likha hai. |
| 21 | Tools / pipeline | **HAI** | Upar (c) me prove hua. |
| 22 | References / knowledge | **HAI** | 20 videos + 49 docs + domain knowledge. |
| 23 | Rules / QA system | **HAI** | Rule Book + Watchdog + mistake register + failure audit/solutions. |

**Ginti:** HAI = 6 · ADHOORA = 8 (jinme 5 is audit me draft ban gaye) · NAHI HAI = 9.

---

## (e) Missing + Improvements (business model + quality)

**Sabse badi 5 kamiyaan:**
1. **Pilot nahi hua** — poora system asal footage par 0% proven. Ye sabse badi kami hai; baaki sab iske peeche hai.
2. **Brand lock nahi** — logo nahi, palette pick nahi, font lock nahi. Bina iske Instagram/WhatsApp/GBP kuch nahi ban sakta (checklists khud ye kehti hain).
3. **Distribution zero** — Instagram, WhatsApp, GBP, website, email — kuch setup nahi. Achha video bhi kahin nahi jayega.
4. **Paisa ka rasta nahi bana** — pricing, payment terms, invoice/GST — sab founder ke faisle par atke hain (sahi gate hai, lekin business tabhi chalega jab ye tay honge).
5. **Hindi captions ka benchmark FAIL** — hamari pehchan (Sumit-style captions) ki sabse kamzor kadi; script-based captions chalenge, lekin asal human speech ka test pilot par hi hoga.

**Improvements (₹0 pehle, quality/business dono):**
1. Pilot se pehle ek **asal Hindi speech test** kisi bhi phone-recorded 30s clip par (founder khud bol kar bhej de to sabse sachha test hoga) — caption timing ka sach pilot se pehle pata chal jayega.
2. **Bitrate fix:** export preset ko 8–12 Mbps band me pakka karo (asal footage par naap kar) — abhi synthetic par 5.2 aata hai.
3. **Masking ko pipeline me jodo** (abhi alag script hai) — hook segment auto bane.
4. **Ek hi sach ki ek hi jagah:** MASTER_FOLDER copies ka risk — originals ko hi master rakho, copies ko "snapshot" label karo (abhi bhi hai, lekin refresh ka niyam banna chahiye: har bade badlav ke baad refresh).
5. **Scratch saaf karo:** root ki raw XML/JSON/thumb files + _excluded 52MB + pipeline/work 46MB — founder ki haan se.
6. **DZuK reel ka audit** — founder ki bheji reel abhi UNVERIFIED padi hai; audit karne se reference set poora hoga.
7. **Business model ki ek saaf line:** pehla paisa kahan se aayega — sabse sasta rasta = ek agent ki ek property ka sample reel (pilot) → founder verdict → wahi sample usi agent ko pitch. Ye PITCHING.md me hai, lekin "pehla client kaun, kab" ka koi plan nahi hai — pilot ke baad banna chahiye.
8. **Turnaround ka sach:** 20s synthetic par 140s laga; asal 45s reel + revisions = ghanton. Client ko samay ka vaada pilot par naapne ke baad hi (R-04 pehle se hai).

---

## (f) Is audit me kya FIX kiya (saboot ke saath)

1. **RULE_BOOK.md F7 purani line** — "working name hai" → "Naam FINAL hai (D-018...)". Original + MASTER copy dono fix. Saboot: grep line 308/309.
2. **BRAND_MOTION_SYSTEM.md line 20** — "final name bhi pending hai" hata kar D-018 note lagaya. Dono copies fix.
3. **4 skills ki purani status lines** — re_edit_pipeline, re_caption_style, re_qa_gate, re_sound_mix: "UNTESTED, pipeline chala nahi" → "SYNTHETIC-PROVEN / REAL FOOTAGE UNTESTED" (sach ke hisaab se — pipeline chal chuka hai, asal footage baki hai).
4. **5 missing business drafts banaye** (business_setup/ + MASTER_FOLDER/06_BUSINESS_SETUP/ copies):
   - QUOTATION_TEMPLATE.md, CLIENT_AGREEMENT_DRAFT.md, INVOICE_TEMPLATE.md, CLIENT_ONBOARDING_CHECKLIST.md, CRM_LEAD_TRACKER.csv
   - Sab DRAFT label ke saath — founder-gated cheezein (pricing, payment, GST) khaali chhodi hain, invent nahi ki.
5. **Pipeline fresh run karke prove kiya** — 140.05s, har step ka number upar (c) me hai. Frames khud dekhe.

**Fix NAHI kiya (wajah ke saath):** scratch files delete nahi ki (delete = founder ka faisla); DZuK audit nahi kiya (founder ke kehne par hoga, pehle se aisa likha hai); palette/logo/pricing nahi banaya (founder ke faisle hain).

---

## (g) Kya baki hai — founder ke steps (alag se)

1. **Palette chunna** — A (Heritage Maroon-Gold) / B (Trust Blue-Cyan) / C (Sandstone Minimal). Ek shabd ka faisla.
2. **Pilot ke clips** — kisi ek property ke phone clips (shooting guide taiyaar hai). Ye sabse bada atka hua kaam hai.
3. **Kaggle phone verification** — ek OTP step (CGI practice ke liye).
4. **Rule-tiers par haan/na** — D-010 ko chhota karna hai ya nahi (RULE_TIERS_DRAFT me ek sawaal taiyaar hai).
5. **Brand lock ke baad:** Instagram/WhatsApp/GBP accounts (checklists taiyaar, har step ek line me).
6. **Pricing + payment terms** — pilot ke baad, asal samay naap kar.
7. **Vakil se 2 sawaal:** Real Media Sec 9 "agent" hai ya nahi; agreement draft check. (Paisa lagega — founder gate.)
8. **Scratch saaf karne ki haan** — root scratch + _excluded 52MB + pipeline/work 46MB.

**Muse ke bache hue kaam (founder ki haan ke baad):** DZuK audit, bitrate preset pakka karna (pilot par), masking pipeline-integration, RERA portal live check (browser lagega — parent arrange karega).

---

*Ye audit 2026-11-27 ko asal files khol kar, pipeline chala kar, frames dekh kar banaya gaya hai. Jo verify nahi hua, wo UNVERIFIED likha hai.*
