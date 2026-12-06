<!-- Original: /home/hatch/workspace/re-agency-constitution/UNDER_CONSTRUCTION_DOMAIN.md -->

# Under-Construction Domain — CGI/3D Pre-Visualization, Progress Videos, Benchmarks

Owner: Muse (research desk) | Date: 2026-11-27 | Status: RESEARCH ONLY — kuch install nahi hua, kuch test nahi hua, koi service promise nahi
Founder order: D-022 — under-construction projects/colonies par bhi kaam hoga (builders ke saath); CGI se project pehle dikhana, benchmarks, references arrange karo. Founder correction (2026-11-27): GPU ki kami dead-end nahi — free/rent ke raste check karke likho (§5).

**Labels:** CONFIRMED = khud khol kar/dekh kar verify hua · RESEARCHED = source se padha, yahan test nahi · INFERRED = tark se nikla nateeja · UNVERIFIED = saboot nahi mila · ANDAAZ = estimate, pakka number nahi.

**Gates yaad rakho:** (1) AI-visuals policy founder ke faisle par atki hai — CGI service client ko tabhi offer hogi jab founder haan bole. (2) RERA: har CGI render par "Artist's Impression" label lazmi (§6). (3) D-021: kuch bhi AI-generated nahi lagna chahiye, kuch generic nahi. (4) D-010: har effect se pehle 7-point check.

---

## 1. Stack ka sach — hamari machine par 3D ka kya hoga

| Baat | Sach | Label |
|---|---|---|
| Machine | Linux VM, ~1.5 shared CPU (nproc 4 dikhta hai), 7.7 GB RAM, **GPU nahi**. Blender install **nahi** hai. | CONFIRMED (khud check kiya) |
| **Eevee** (Blender ka fast engine) | Sirf GPU par chalta hai — Blender manual: "no plan to support CPU rendering". GPU-less machine par ya fail hoga ya software OpenGL (llvmpipe) par rengta hua chalega. **Hamari VM par Eevee viable nahi.** | RESEARCHED (Blender manual + guides) |
| **Cycles** (photoreal engine) | CPU par chalta hai kahin bhi, lekin dheere. Ek archviz interior frame (1080p) RTX 2080 Ti par 128 samples = 2 min 5 sec, 1200 samples = 15 min 35 sec (Evermotion test, 2021). Hamari VM ka CPU us GPU se kai guna kamzor hai — ek achha frame ghanton le sakta hai. | RESEARCHED |
| Ek hi scene, dono engine | 2019 test: Cycles 45 min, Eevee 25 sec (same scene). Matlab video (900 frames) Cycles-CPU par = hafton; Eevee-GPU par = ghante. | RESEARCHED |
| **Sweet Home 3D** ka apna renderer | Java app, CPU ray-tracer (SunFlow) — GPU nahi chahiye. Floor plan + furniture + photo/video render CPU par hota hai. Quality: "plan karne ke liye achhi, publish karne ke liye nahi" (ek review ke shabd) — matlab mid-quality, photoreal nahi. | RESEARCHED |

**Seedha nateeja:** Local VM par full CGI walkthrough **video** nahi banega. Lekin ye dead-end nahi hai — §5 me GPU ke raste hain (free test routes + rent). Aur kai formats bina 3D render ke bhi bante hain (§2, §8).

---

## 2. Formats — poora domain tod-tod kar

| # | Format | Simple matlab | Builder ko kyun chahiye | Trending? (saboot) | Hamare setup par? | Free tools | Possible galtiyan |
|---|---|---|---|---|---|---|---|
| 1 | **3D Exterior Flythrough** | Bahar se building ke chaaron taraf camera udta hua — jo abhi bani hi nahi | Pre-launch booking: buyer ko project "dikhe" bina bane; NRI/remote buyer site nahi aa sakta | Haan — har bade studio ka core product (360 Space, SQUAREI, East Digital sab bechte hain) | ❌ Local nahi. GPU route se (§5) | Blender (Cycles/Eevee) | Galat scale (building asal se badi), nakli aas-paas (jo park/road hai hi nahi), RERA label bhoolna |
| 2 | **Interior Walkthrough** | Flat ke andar room-to-room camera chalna, furnished | Sample flat banne se pehle hi layout/light/finish samjhana | Haan — 360 Space ka "sample apartment room by room" standard hissa hai | ❌ Local nahi. GPU route se | Blender; halka version Sweet Home 3D | Furniture scale galat (room bada lagta hai), window se nakli view, finish jo milega hi nahi |
| 3 | **3D Floor Plan** | Upar se kata hua (top view) furnished plan — deewarein aadhi unchai par | Buyer ko size/layout ek nazar me; brochure + reel dono me chalta hai | Haan — 360 Space "3D Floor Plan Rendering" alag service hai | ✅ **Haan** — Sweet Home 3D CPU par; stills + slow camera move (2.5D) FFmpeg se | Sweet Home 3D (GPL), Blender stills | Galat dimensions (carpet area RERA se mismatch), darwaze/khidki ki jagah galat |
| 4 | **Drone + CGI Overlay** | Asal drone footage me CGI building khadi dikhana — khaali plot par bhavishya | "Yahi jagah, yahi building" — location ka bharosa + bhavishya ka sapna ek saath | Haan — 360 Space "Walkthroughs with drone footage" service; Emaar reel me render→drone cut (§7) | ⚠️ Aadha: drone footage hired operator se; camera tracking Blender me CPU par possible lekin skill + samay bhaari; render ke liye GPU route | Blender (motion tracking inbuilt), COLMAP (sparse) | Tracking fisalna (building "tairti" lage), roshni/shadow match na hona, aas-paas ki asal building gayab karna |
| 5 | **Construction Progress Video** | Site ki asal footage — mahina-dar-mahina kya bana, date ke saath | Bharosa: buyer ko lage paisa sahi jagah lag raha hai; RERA-season communication; lenders/investors milestone check | Haan, zoron par — Emaar, Kamdhenu, SNS, Binghatti sab kar rahe hain (§7); NCR me iski monthly service ₹9,999/mo par bik rahi hai (Cheel Aerials) | ✅ **Haan, abhi** — phone shoot + hamari FFmpeg pipeline; drone hired operator se jab chahiye | FFmpeg pipeline (hamari), phone camera | Date/milestone galat likhna, purani footage nayi bolkar dikhana (jhooth = RERA risk), ek hi angle repeat na karna (comparison toot-ta hai) |
| 6 | **Progress Timelapse** | Mahino ki footage tez karke ek video — building uthti hui dikhe | "Speed" ka saboot; saal bhar ka kaam 30 sec me | Haan — SNS Elevate (12 mahine), Kamdhenu Premia (10 mahine), Binghatti Hills (21 mahine) | ✅ **Haan** — fixed-angle photos/clips har visit par + FFmpeg jodna | FFmpeg, phone | Angle badal jana (timelapse jhatke khata hai), beech ke mahine gayab (buyer ko shak) |
| 7 | **Before → After (Raw → Furnished)** | Ek hi angle: khaali/raw pehle, furnished baad me — beat par badalna | "Is khaali flat me zindagi kaisi lagegi" — emotion bechta hai | Haan — EDITING_DOMAIN_MAP me pehle se (Nov 2026 data: 14–23x views, US data, RESEARCHED) | ✅ Real footage se haan (do baar same angle shoot). CGI version GPU route se | FFmpeg; CGI ke liye Blender | Angle hilna, furnished version me aisi cheez jo milegi nahi (false promise) |
| 8 | **Virtual Staging** | Khaali room ki photo me digital furniture daal dena | Bina furniture khareede flat "jeevant" dikhana; resale/rental listing ke liye | Haan, lekin AI-tools ke sahare — free tier bahut chhota (2 photo/din type) | ⚠️ Ruka hua — AI-visuals policy founder-gated hai; AI-look ka risk sabse zyada yahi hai | AI web tools (free tier tiny), Blender manual staging (slow) | Furniture scale galat, deewar/khidki badal jana (AI hallucination), bina label ke asli photo jaisa dikhana |
| 9 | **360° Tour** | Buyer khud ghum-ghum kar dekhe — phone par ungli se | Remote/NRI buyer bina site visit ke "andar" ghus jata hai | Haan — 360 Space, Yantram sab bechte hain; sales gallery standard | ⚠️ Viewer ✅ free (Pannellum). Content: 360 camera (paisa) ya 3D render (GPU) ya phone-photo stitch (quality ghategi) | Pannellum (MIT), Hugin (stitch), Blender equirect render | Stitch ki lakeerein (seams), tedha horizon, kam resolution = dhundla |
| 10 | **Day–Night CGI** | Ek hi CGI shot din se raat me badalta hua — lights jalti hain | "Shaam ko project kaisa lagega" — premium feel, launch film ka hero shot | Haan — SQUAREI "daylight, sunset, night lighting" bechta hai; DX7G reel me real-footage version pehle se audited | ❌ Local nahi (do render pass). Real footage version ✅ (same angle din+raat shoot) | Blender (GPU route); real ke liye phone | Raat me aisi lights jo asal me hongi nahi, aasman ka rang nakli |

**Sources:** 360 Space walkthrough services page (DEKHA — khol kar padha), East Digital real-estate page (DEKHA), Firms Marketing CGI page (RESEARCHED), SQUAREI page (RESEARCHED), Cheel Aerials rate card (DEKHA), EDITING_DOMAIN_MAP (apni file).

---

## 3. Benchmarks — top-notch kaisa dikhta hai, market kya leta hai

**Quality benchmark (bade studios ka standard):**
- Ek hi 3D model se sab kuch: stills, walkthrough film, 360 tour, reels — sab match karein (360 Space ka usool).
- Storyboard pehle, white-model (grey) camera path approve, phir test renders, phir final — render ke baad badlav sabse mehnga padta hai (360 Space process, DEKHA).
- Walkthrough ka standard order: arrival/approach → lobby → amenities → sample flat room-by-room → unit se view → closing aerial + project naam (360 Space, DEKHA).
- Output: 1080p/4K master + 9:16 reels cut-downs + silent version site-office screens ke liye.
- Unreal Engine 5 real-time ray-tracing / V-Ray GPU — bade studio GPU par hi chalte hain (SQUAREI, RESEARCHED). Matlab benchmark quality = GPU quality hai; CPU se wahi quality nahi milegi — ye sach founder ko pata hona chahiye.

**Market price benchmark (jo studios asal me le rahe hain — sab RESEARCHED/DEKHA, hamari pricing nahi):**
| Service | Market rate (source) | Samay |
|---|---|---|
| Empty plot → photoreal home view (1 still + before/after) | ₹24,000/plot se shuru (East Digital, DEKHA) | — |
| Launch Visual Kit (6 exterior + 4 interior renders + aerial) | ₹1,80,000/project se shuru (East Digital) | 21 working days |
| Pre-Sell System (kit + 60–90 sec walkthrough film + interactive tour) | ₹5,00,000/project se shuru (East Digital) | — |
| Studio retainer | ₹75,000/month (East Digital) | 6-month minimum |
| Still renders (general market) | quote-based (Firms Marketing) | 2–4 weeks |
| Full walkthrough animation | quote-based (Firms Marketing) | 4–8 weeks |
| 60-sec walkthrough (3DArchPreVision) | quote-based | 7–21 business days |
| Construction progress drone monitoring | ₹9,999/mo (1 flight), ₹17,999 (2), ₹31,999 (4) — Cheel Aerials NCR (DEKHA) | monthly |
| AI-based walkthrough (Upwork, Chennai studio) | $215–355 (AI credits wala route — hamare no-AI-look niyam se takrata hai, sirf jaankari) | ~3 din/60 sec (daawa) |

**Seekh:** CGI walkthrough mehnga aur slow kaam hai (lakhon ₹, hafte). Progress videos saste aur repeat-wale hain (monthly retainer model) — hamare ₹0 setup ke liye wahi pehla kadam hai (§8).

---

## 4. Galtiyan — is domain ki khaas galti-list (D-010 check ke liye)

1. **RERA label bhoolna** — CGI render bina "Artist's Impression" ke = buyer complaint + authority fine ka risk (§6). Sabse badi galti.
2. **Galat scale** — building/flat asal se bada dikhana; furniture chhota karke room bada dikhana. RERA carpet-area se mismatch = gumrah karna.
3. **Nakli surroundings** — jo park, road, mall, lake asal me hai hi nahi (ya sanctioned nahi) use dikhana.
4. **Fake view** — window se aisa view jo us floor/unit se milega hi nahi.
5. **AI-look** — CGI/AI image ka nakli lagna: zyada perfect, plastic jaisi satah, ajeeb roshni. D-021 ke khilaf. Virtual staging me sabse zyada.
6. **Progress video me jhooth** — purani footage nayi date ke saath, ya milestone jo hua hi nahi ("slab complete" jab nahi hua). Ye seedha fraud ki category hai.
7. **Timelapse angle badalna** — har visit par camera ki jagah/angle badal gaya to building "uchhalti" dikhegi, jaadu tootega.
8. **Drone+CGI tracking fisalna** — CGI building asal footage par tairti/sarakti lage = turant nakli pakda jata hai.
9. **Client ki file ajnabi machine par** — free render farm (SheepIt) ya public tunnel par client ka .blend = confidentiality leak.
10. **Free GPU ke terms todna** — Kaggle par client ka commercial render = terms violation, account band ho sakta hai (§5).
11. **Render time ka jhootha vaada** — bina test kiye "2 din me walkthrough" bolna. Pehle ek frame render karke naapo, phir samay bolo.
12. **Sanctioned plan se alag dikhana** — jo amenity/amenities plan me approved nahi, use pakka bolkar dikhana.

---

## 5. GPU ke raste — free aur rent (founder correction: "possible hai na?")

Founder ka sawaal sahi hai: GPU ki kami dead-end nahi hai. Raste check kiye — har route ke saath sach likha hai. **"Possible nahi" kahin nahi likha, kyunki raste hain; lekin har raste ki shart hai.**

### 5.1 FREE raste

**A. Kaggle Notebooks (founder ka account hai)**
- Kya milta hai: **GPU T4 x2** (2× NVIDIA T4, 16 GB VRAM har ek; P100 15 Sep 2026 ko retire ho gaya), ~**30 GPU-hours/week** ("sometimes higher"), ek session max **12 hours**, quota reset Saturday 00:00 UTC, ~29–30 GB RAM, 20 GB saved disk, 4 CPU cores. Phone verification chahiye. (RESEARCHED — Kaggle docs ko quote karne wale Nov 2026 guides; Kaggle ki apni limit pages JS-only hain, isliye numbers guides se hain.)
- Blender chalega? **Haan, tested hai** — ek published guide (dev.to, Nov 2026) me Kaggle par headless Blender Cycles render karke dikhaya gaya hai (Blender 4.2 LTS, T4, `blender -b -E CYCLES`). Ek aur project Kaggle par poora Blender GUI bhi chalata hai (Hugging Face dataset). Eevee headless Kaggle par **UNVERIFIED** (guide ne sirf Cycles test kiya; Eevee ko EGL context chahiye — Linux+GPU par Blender 3.4+ ka EGL fallback hai, lekin hamara test nahi hua).
- Background execution: "Save & Run All" se notebook browser band karke bhi chalta rehta hai — render ke liye ye bada fayda hai. (RESEARCHED)
- **⚠️ SABSE BADA TRAP — Terms:** Kaggle Terms of Use (22 June 2025): *"You will only use the Services for your own internal, personal, non-commercial use, and not on behalf of or for the benefit of any third party."* Acceptable Use Policy "server farming" aur "activity unrelated to ML data science" ko abuse kehta hai. Violation = account termination. **Matlab: Kaggle par seekhna, test karna, apna pilot-proof banana = theek. Client ke liye paid render = terms ke khilaf.** Ye baat founder ko saaf pata honi chahiye — hum Kaggle ko client-delivery ka rasta nahi bana sakte.
- Ek account per person hi allowed — dusra account bana kar quota badhana bhi violation hai.

**B. Google Colab Free**
- Kya milta hai: 1× T4 (16 GB), session max ~12 hours, idle disconnect (~90 min ka figure web par chalta hai; Google exact number publish nahi karta), weekly quota fixed nahi — dynamic limits, availability guaranteed nahi. Disk ephemeral (Drive mount karna padta hai). (RESEARCHED — Google FAQ + Nov 2026 guides)
- Blender: technically chal sakta hai (Linux + GPU), lekin free tier par background execution nahi — browser/tab band = session khatm. Lamba render = najuk. Commercial terms par mera direct verification nahi hua — **UNVERIFIED**, lekin practical limits hi ise production ke liye kamzor banate hain.
- Verdict: chhote test ke liye backup route; bharosa Kaggle par zyada (background exec + fixed quota).

**C. SheepIt — free community render farm (Blender ke liye)**
- Kaise kaam karta hai: volunteers ki machines tumhare frames render karti hain; badle me tumhe dusron ke frames render karke points kamane padte hain. Points: order karne par 10/min (CPU) ya 180/min (GPU) kharch; render karne par 38/min (CPU) ya 684/min (GPU) milte hain — ratio 3.8:1, matlab 1 ghanta render mangao to ~16 min wapas dena padta hai (same device type, reference machine par naapa). 453 clients online the jab Nov 2026 me check hua. (RESEARCHED — SheepIt FAQ + Nov 2026 review)
- Hamari dikkat: (1) Hamari VM kamzor hai (1.5 shared CPU, GPU nahi) — points kamana bahut dheere hoga. (2) **Client ki .blend file ajnabi volunteers ki machines par jati hai** — confidentiality risk. (3) Deadline ki koi guarantee nahi — queue points par hai, balance negative gaya to project soft-pause. (4) Project size limit ~2 GB (directory record).
- Verdict: **STUDY-ONLY / apne test projects ke liye.** Client kaam ke liye nahi (confidentiality + deadline).

**D. Aur free raste (chhote):** Amazon SageMaker Studio Lab (4 GPU-hours/day, approved account chahiye), Lightning AI (15 free credits/month ≈ 22 T4 hours, ek-baari type). Dono RESEARCHED (Nov 2026 guides). Kaggle ke muqable chhote hain; backup list me rakho.

### 5.2 RENT ke raste — sirf jaankari, STUDY-ONLY (paisa kharch founder-gated hai)

| Route | Keemat (Nov 2026 snapshots) | Note |
|---|---|---|
| RunPod Community Cloud — RTX 4090 (24 GB) | **$0.34/hr** | Fixed rate card, third-party host, SLA nahi; kabhi out-of-stock |
| RunPod Secure Cloud — RTX 4090 | $0.69–0.89/hr | RunPod ke apne data center, SLA |
| Vast.ai marketplace — RTX 4090 | median ~$0.47–0.54/hr (sabse sasta offer $0.13–0.28, unverified host) | Live market, keemat ghante-ghante badalti hai; unverified host par restart/risk |
| Blender render farms (per-frame) | e.g. Drop & Render: 250-frame job ~€11.70 se (Sapphire tier, unke calculator se) | Farm 100+ machines par baant deta hai — samay ghanton se minutes me |

Sources: spheron.network, llmpanel.io, joulemath.com, aliteq.com — sab Nov 2026 me RunPod pricing page / Vast API se liye gaye snapshots (RESEARCHED). Keemat badalti rehti hai — rent karne se pehle dobara check.

### 5.3 Render samay ka andaaz — 30-second walkthrough (900 frames @30fps)

Sab **ANDAAZ** hai (scene complexity, resolution, samples par nirbhar). Saboot ke tukde:
- T4 ka Blender benchmark score 1,440 (top card RTX PRO 6000 Blackwell 16,272 — matlab T4 rendering me kamzor card hai). (RESEARCHED — dropandrender benchmark)
- Drop & Render ka andaaz: T4 par unke benchmark animation ke 250 frames ≈ 20h50m (≈5 min/frame).
- RenderStreet ke T4 tests (2021): Classroom scene 1080p/300 samples ≈ 1 min/frame.
- Evermotion archviz interior RTX 2080 Ti par: 128 samples = 2m05s, 1200 samples = 15m35s. T4 2080 Ti se kamzor hai.
- Ek simple logo animation (120 frames) T4 par 8 min me hui (Hive Render ka daawa) — simple scene bahut tez hota hai.

| Route | 30-sec walkthrough (900 frames) ka andaaz | Hafte ke free quota me fit? |
|---|---|---|
| Kaggle T4 — Cycles, archviz, 1080p, moderate samples + denoise | ~1–5 min/frame → **15–75 ghante** (ANDAAZ) | Ek video hi poora hafta kha sakta hai. Sirf test/learning ke liye (terms). |
| Kaggle T4 — Eevee (agar headless chala to) | ~2–10 sec/frame → **30 min – 2.5 ghante** (ANDAAZ, UNVERIFIED headless) | Haan, aaram se — lekin quality Cycles se neeche (no true GI, screen-space reflections). |
| Rent RTX 4090 — Cycles | T4 se ~4–5x tez (benchmark score ke hisaab se INFERRED) → **~4–15 ghante → ~$1.5–13** (ANDAAZ) | N/A — paisa founder-gated. |
| Local VM — Cycles CPU | Ek frame hi ghanton — video **practical nahi** (ANDAAZ, lekin disha pakki) | N/A |

**Kaun sa format free GPU par asal me ban sakta hai (sach):**
- ✅ Test renders, stills (hero shots), chhoti Eevee/Cycles clips — seekhne aur pilot-proof ke liye (Kaggle, personal use).
- ✅ 3D floor plan stills + slow-move video — Sweet Home 3D local CPU par bhi (§8).
- ⚠️ Poora 30–60 sec photoreal walkthrough Cycles me free quota par = ek hafte ka quota ek video me; Eevee me possible lekin quality compromise + headless unverified.
- ❌ Client delivery free GPU par — Kaggle terms rokta hai; Colab/SheepIt bharosa/confidentiality rokta hai. Client CGI video ka asal rasta = **rented GPU (founder ki haan se)** ya studio ko outsource (hamara kaam: storyboard, script, edit, cut-downs).

---

## 6. RERA / legal — CGI par kya lazmi hai

**Label honesty:** Neeche ki baatein compliance guides (agency blogs) se hain — RESEARCHED, official Rajasthan RERA source se meri direct verification **nahi** hui. Client kaam se pehle official source (RERA Rajasthan website) + builder ke lawyer se confirm karna lazmi hai. Ye legal advice nahi hai.

Guides ke hisaab se (immobiliertech, codelithlab, sandmotion — sab Nov 2026 crawls):
1. **"Artist's Impression" label har render/3D view par** — image ke paas, door ke legal page me nahi. "Renders are allowed; passing them off as reality is not."
2. **RERA registration number + state RERA website URL** har advertisement par (video/reel bhi advertisement hai). Maharashtra me QR code bhi mandatory (1 Aug 2023 se; 628 projects par fine ki reports, ₹50,000 tak).
3. **One-line disclaimer** creative ke description/first comment me: "This is not an offer or invitation to sell. Project registered under RERA No. [number], details at [state RERA URL]. Images are artist's impressions. Terms and conditions apply."
4. **Sanctioned plan se match** — jo amenity approved nahi, use pakka bolkar mat dikhao; floor plan sanctioned wala hi "final" bolo. Carpet area registered plan se consistent rakho.
5. **Progress photos dated** — asal construction photo par date; purani photo nayi bolkar nahi.
6. **Version log** — kaunsi visual kab kya dikhaya, iska record rakho (sandmotion checklist).
7. AI-generated imagery par bhi wahi rules lagu hain.
8. Unregistered project ki marketing/booking invite karna hi RERA Act rokta hai — project registered hai ya nahi, pehle ye check.

**Hamara rule (is file se):** Real Media ki har CGI/progress deliverable me — (a) har CGI frame par "Artist's Impression" chhota saaf label, (b) end-card/description me RERA number + disclaimer (builder se number likhit me lo), (c) progress video me asal date + milestone builder se likhit confirm. Bina inke delivery nahi.

---

## 7. References — verified examples (D-019 format: KYUN LIYA / QUALIFICATION / HUM KYA SEEKHENGE)

### R1. Emaar India — "THE 88" Construction Progress Reel (Instagram) — DEKHA
- Link: https://www.instagram.com/reel/Dfr1IPvNdSe/ · Posted 2026-11-13 · @emaarindia (verified, 80,121 followers) · 36 likes, 3 comments
- Kya hai: CGI render se shuruaat → asal drone footage; "Tower 01/02 roof slab complete" text overlays; din+raat shots; workers close-up; end me logo + **RERA Haryana disclaimer ("images are artistic impressions")**.
- **KYUN LIYA:** Bade builder ka asal progress format — CGI aur asal footage ek hi reel me, disclaimer ke saath.
- **QUALIFICATION:** Render→real cut (sapna pehle, saboot baad me), milestone text saaf, legal disclaimer end-card me.
- **HUM KYA SEEKHENGE:** Progress reel ka order — pehle "kaisa dikhega" (render/still), phir "kahan tak pahuncha" (asal footage + date + milestone), aakhir me disclaimer. Engagement kam hai (36 likes) — matlab ye format buyers ke liye hai, viral ke liye nahi; client ko ye sach pehle bolna hai.

### R2. SNS Developers, Surat — "SNS Elevate" 12-Month Timelapse Reel — DEKHA
- Link: https://www.instagram.com/reel/DNfx82fOcHe/ · Posted 2025-08-18 · @snsdevelopers_surat (1,339 followers) · 10 likes
- Kya hai: Month 0 (Mar 2024) se Month 12 (Feb 2025) tak har mahine ka milestone text overlay ke saath — diaphragm wall → excavation → raft → basement slabs → 6th floor slab.
- **KYUN LIYA:** Chhota builder (Surat) monthly milestone timelapse kar raha hai — hamare Jaipur builders ke size ka asal example.
- **QUALIFICATION:** Mahina-dar-mahina text labels; technical milestones ke naam saaf (PCC, raft, plinth).
- **HUM KYA SEEKHENGE:** Har mahine ek fixed-angle clip + milestone text = saal ke aakhir me ready timelapse. Engagement bahut kam (10 likes) — ye "trust asset" hai, reach asset nahi. Client ko pehle din se ye ummeed set karni hai.

### R3. Kamdhenu Spaces — "THE PREMIA" Monthly Timelapse (Oct 2024–Jul 2025) — DEKHA
- Link: https://www.instagram.com/reel/DM4ghKZP0Kt/ · Posted 2025-08-02 · @kamdhenu_spaces (verified, 5,815 followers) · 72 likes
- Kya hai: Excavated pit → foundation → slabs/columns → rebar → 4–5 floors + tower crane; drone + ground shots; energetic music; logo end-card.
- **KYUN LIYA:** Residential builder ka saaf monthly progress format, drone+ground mix ke saath.
- **QUALIFICATION:** Mahina-wise progression saaf padha jata hai; aas-paas ke buildings se location context milta hai.
- **HUM KYA SEEKHENGE:** Drone wide + ground close-up ka mix; har mahine same do-teen angles repeat. Yahi hamari pehli progress service ka template ban sakta hai.

### R4. Binghatti (Dubai) — "Binghatti Hills" Timelapse Jun 2024–Mar 2026 — DEKHA (global benchmark)
- Link: https://www.instagram.com/reel/DXPLXY6COtP/ · Posted 2026-04-17 · @binghatti (verified, 2,066,350 followers) · 4,229 likes, 102 comments
- Kya hai: Cinematic aerial + ground footage, dated stills ki ladi (Jun 2024 → Mar 2026), epic orchestral music, facade/workers close-ups.
- **KYUN LIYA:** Global top-notch benchmark — progress video ko "film" kaise banate hain.
- **QUALIFICATION:** Dated stills sequence, low-angle height shots, comment me log completion date pooch rahe hain (buyer interest ka saboot).
- **HUM KYA SEEKHENGE:** Date-stamped stills ki ladi + cinematic music = progress video bhi premium lag sakta hai. Lekin unka budget/drone setup hamara nahi — technique lo, scale ka vaada mat karo.

### R5. Godrej Nest, Sector 150 Noida — Bird Eye View Walkthrough (YouTube) — DEKHA (page)
- Link: https://www.youtube.com/watch?v=4nJ-1pG1Vo4 · Channel: Property Xpo (broker channel) · purana video (~2020 ke aas-paas, UNVERIFIED date)
- Kya hai: CGI aerial/bird-eye walkthrough — 7 towers, golf course, amenities; description me price range (₹66.1L–1.63Cr), configurations.
- **KYUN LIYA:** Indian bade project ka classic CGI walkthrough format — broker bhi yahi video ghumata hai saalon tak.
- **QUALIFICATION:** Aerial se shuruaat, amenities ki ladi, price+config description me.
- **HUM KYA SEEKHENGE:** Ek achha walkthrough saalon chalta hai (evergreen asset) — lekin banane ka kharcha/samaya bhi usi hisaab ka hai. Quality aaj ke benchmark se purani hai — technique ka order lo, quality ka vaada isse mat naapo.

### R6. East Digital, Lucknow — Archviz Studio (packages page) — DEKHA
- Link: https://eastdigital.in/solutions/real-estate
- Kya hai: Fixed-price packages — ₹24,000/plot (empty land → photoreal), ₹1,80,000 Launch Kit (21 din), ₹5,00,000 Pre-Sell System (60–90 sec film + tour), ₹75,000/mo retainer.
- **KYUN LIYA:** Indian market ki asal keemat — builder CGI ke liye kitna deta hai, iska saboot.
- **QUALIFICATION:** Package me deliverables gin kar diye hain (6 exterior + 4 interior renders…); "before construction bookings open" wala vaada saaf likha hai.
- **HUM KYA SEEKHENGE:** Pricing ka benchmark aur package banana seekho. Hamari pehli CGI-adjacent service (progress video) iske muqable bahut sasti padegi — wahi hamara entry point hai.

### R7. 360 Space, Mumbai — Walkthrough Services (page) — DEKHA
- Link: https://www.360space.in/3d-architectural-walkthrough-animation-services
- Kya hai: Poora process — brief/script → storyboard → white-model camera path → test renders → music/VO → draft/revisions/masters. Ek model se film + 360 tour + reels + drone-CGI.
- **KYUN LIYA:** Top-notch studio ka workflow — benchmark process.
- **QUALIFICATION:** Storyboard pehle approve, grey animatic par timing lock, phir mehnga render — galti sasti jagah par pakdi jati hai.
- **HUM KYA SEEKHENGE:** Yahi order hamare har video kaam me lagu hai (D-010 + storyboard-first). CGI kabhi karein to pehle white-model/animatic, phir render.

### R8. Sukil & Khushboo, Chennai — VME Infrastructure 4-Month Timelapse — REPORTED
- Link: https://sukilandkhushboo.com/corporate-film-makers-in-chennai-sukil-khushboo/v/vme-infrastructure-long-term-timelapse?categoryId=67b457814a00222e07f889fc
- Kya hai: 4 mahine ka fixed-camera construction timelapse; garmi me camera overheat na ho iske liye custom cooled setup; site par secured camera.
- **KYUN LIYA:** India me long-term timelapse ki asal dikkat (garmi, camera security) ka saboot.
- **QUALIFICATION:** Fixed camera months tak — asal timelapse (monthly clips jodna nahi).
- **HUM KYA SEEKHENGE:** Fixed-camera timelapse = hardware + site permission + mahino ka intezaar. Hamara rasta monthly fixed-angle clips hai (sasta, bina hardware risk ke) — founder ko ye farak saaf bolna hai.

### R9. Cheel Aerials, Delhi NCR — Construction Drone Monitoring (rate card) — DEKHA
- Link: https://www.cheelaerials.in/construction-drone-monitoring/
- Kya hai: ₹9,999/mo (1 flight) se ₹31,999/mo (4 flights); fixed waypoints har visit repeat; 20 stills + 60-sec update + running timelapse + Drive archive. Vertical reel add-on ₹1,499.
- **KYUN LIYA:** Progress-video service ka ready-made business model + keemat benchmark.
- **QUALIFICATION:** "Same angles every month" usool; buyer newsletters + RERA-season communication ke liye use hota hai (unke shabd).
- **HUM KYA SEEKHENGE:** Retainer model: ek baar angle fix, har mahine repeat — client chipka rehta hai. Jaipur me drone hired operator se hoga (DGCA niyam alag se verify — EDITING_DOMAIN_MAP me pehle se note hai).

---

## 8. GitHub / free tools — verified (real page khol kar)

| Tool | Kaam | Stars | Licence | Activity | Verdict |
|---|---|---|---|---|---|
| **Blender** (github.com/blender/blender — official mirror) | 3D modeling, Cycles/Eevee render, motion tracking, compositing | 22,621★ | GPL-3.0 | Active (168k commits) | **KEEP** (tool pakka; lekin VM par render slow — §1, §5) |
| **Pannellum** (mpetroff/pannellum) | Web 360° panorama viewer — tour dikhane ke liye | 4,932★ | MIT | Active, not archived | **KEEP** — 360 tour ka viewer ₹0 me pakka |
| **Marzipano** (google/marzipano) | 360° viewer (Google ka) | 2,259★ | Apache-2.0 | **ARCHIVED** (public archive) | **STUDY-ONLY** — band ho chuka hai; Pannellum use karo |
| **COLMAP** (colmap/colmap) | Photogrammetry (photos se 3D + camera positions) | 13,309★ | BSD (README; GitHub NOASSERTION) | Active (3,233 commits) | **STUDY-ONLY** — sparse CPU par chalega lekin bhaari; dense MVS ko CUDA chahiye |
| **Meshroom** (alicevision/Meshroom) | Photogrammetry pipeline (node-based) | 13,117★ | MPLv2 | Active (6,578 commits) | **REJECT (hamari VM ke liye)** — depth maps ko CUDA GPU chahiye; bina GPU ke kaam nahi karega |
| **Blendkit** (BlenderKit/Blendkit) | Blender ke andar asset library (models/materials/HDRI) | 297★ | GPL-2.0 (addon) | Active (2,007 commits, 92 releases) | **STUDY-ONLY** — addon free hai lekin assets freemium hain; har asset ki licence alag check hogi; generic assets = D-021 generic-ban se takraav |
| **Sweet Home 3D** | Floor plan + furniture + CPU photo/video render | — (SourceForge project; GitHub page maine verify nahi ki) | GPL-2.0+ (RESEARCHED — opensource.com + official site) | v7.5 (May 2025 site update, RESEARCHED) | **KEEP** — 3D floor plan ka ₹0 rasta; quality mid (photoreal nahi) |

Notes:
- Blender ke bundled addons (Archimesh, etc.) Blender ke saath aate hain — alag se verify nahi kiye, UNVERIFIED.
- Hugin (panorama stitching) Pannellum ke README me multires ke liye zikr hai — uski apni licence/activity maine alag se verify nahi ki (UNVERIFIED).
- Koi bhi tool install karne se pehle D-003 wala rasta: licence check → sandbox test → benchmark. Is file se kuch install nahi hua hai.

---

## 9. Hamari pehli service — saaf sujhav (sach ke saath)

### ✅ Abhi ban sakta hai (₹0, local CPU, hamari pipeline)
1. **Construction Progress Update Videos** (monthly) — phone shoot (fixed angles) + FFmpeg edit + date/milestone text + disclaimer end-card. Market benchmark ₹9,999/mo (NCR drone wala); hamara phone-based version usse sasta padega. **Ye pehli service honi chahiye** — repeat retainer, builder ko har mahine chahiye, RERA-season me kaam aata hai.
2. **Progress Timelapse** — har visit ke fixed-angle clips jod kar; saal ke aakhir me hero video.
3. **Before → After (real footage)** — raw flat vs furnished sample flat, same angle.
4. **3D Floor Plan stills + slow-move reel** — Sweet Home 3D se stills, FFmpeg se slow zoom/pan (2.5D). Quality mid — client ko pehle sample dikha kar hi vaada.
5. **360° Tour (viewer side)** — Pannellum ready hai; content ke liye phone-photo stitch (Hugin) test karna hoga — quality test ke baad hi vaada.

### ⚠️ Free GPU par sirf seekhna/test (client delivery nahi)
- Kaggle T4 par Blender Cycles/Eevee test renders, stills, chhoti clips — skill banana aur pilot-proof ke liye. **Client ka paid kaam Kaggle par = terms violation** (§5.1A).
- SheepIt par apne test projects — client files nahi (confidentiality).

### 💰 Rented GPU par ban sakta hai (founder ki haan se hi — STUDY-ONLY abhi)
- Full CGI exterior flythrough / interior walkthrough video, day-night CGI, drone+CGI overlay.
- Andaaz kharcha: RTX 4090 rent $0.34–0.89/hr; 30-sec walkthrough render ~$1.5–13 (ANDAAZ, §5.3). Asli kharcha modeling ka samay hai, render ka nahi — modeling skill abhi hamare paas proven nahi hai (UNVERIFIED — pehle test project par naapna hoga).

### ❌ Abhi nahi ban sakta (vaada mat karo)
- Photoreal CGI walkthrough video local VM par.
- Virtual staging as a service (AI-visuals policy pending + free tiers 2 photo/din jaisi chhoti + AI-look risk).
- Fixed-camera months-long timelapse (hardware + site setup chahiye — Sukil & Khushboo wala rasta mehnga hai).

### Sujhav ka saar
**Pehli under-construction service = Monthly Progress Video retainer** (real footage, ₹0 cost, hamari pipeline ready). CGI walkthrough ko abhi "seekhne + test" mode me rakho (Kaggle personal test), aur jab founder AI-visuals policy + GPU rent par haan bole, tab ek chhota test project karke asal samay/kharcha naap kar hi client ko kuch bolo.

---

## 10. Sources (jo asal me khole/padhe)

- East Digital: https://eastdigital.in/solutions/real-estate (DEKHA)
- 360 Space: https://www.360space.in/3d-architectural-walkthrough-animation-services (DEKHA)
- Cheel Aerials: https://www.cheelaerials.in/construction-drone-monitoring/ (DEKHA)
- Emaar reel: https://www.instagram.com/reel/Dfr1IPvNdSe/ (DEKHA)
- SNS reel: https://www.instagram.com/reel/DNfx82fOcHe/ (DEKHA)
- Kamdhenu reel: https://www.instagram.com/reel/DM4ghKZP0Kt/ (DEKHA)
- Binghatti reel: https://www.instagram.com/reel/DXPLXY6COtP/ (DEKHA)
- Godrej Nest walkthrough: https://www.youtube.com/watch?v=4nJ-1pG1Vo4 (DEKHA — page)
- Blender manual (Eevee limitations): https://docs.blender.org/manual/es/2.81/render/eevee/limitations.html (RESEARCHED via search)
- Kaggle GPU limits: https://fastero.com/blog/kaggle-gpu + https://fastero.com/blog/kaggle-notebooks (RESEARCHED, Nov 2026)
- Kaggle terms: https://www.maborak.com/blog/kaggle-free-gpu-ai-server + https://agentdeals.dev/vendor/kaggle (RESEARCHED — Terms of Use quote kaggle.com/terms se)
- Blender on Kaggle: https://dev.to/amrendra_singh_c700783152/render-blender-online-free-headless-on-a-kaggle-gpu-21jo (RESEARCHED)
- Colab limits: https://fastero.com/blog/google-colab-limits + https://projectech.in/guides/google-colab-free-gpu-ml-student-guide/ (RESEARCHED)
- SheepIt: https://client.sheepit-renderfarm.com/faq + https://www.blender.farm/blog/free-blender-render-farm (RESEARCHED)
- GPU rent prices: https://www.spheron.network/blog/gpu-cloud-pricing-comparison-runpod-vs-vastai-2026/ + https://joulemath.com/gpu/rtx-4090/ + https://aliteq.com/cheapest-rtx-4090-rental (RESEARCHED, Nov 2026 snapshots)
- T4 benchmarks: https://dropandrender.com/benchmarks/gpu/nvidia-tesla-t4 + https://blog.render.st/third-gpu-upgrade-at-our-render-farm-in-three-years/ + https://evermotion.org/articles/show/12433/blender-cycles-x-render-speed-test-in-archviz-scenes (RESEARCHED)
- Eevee vs Cycles: https://www.blender3darchitect.com/light-and-rendering/comparing-corona-render-cycles-eevee-and-luxrender/ + https://irendering.net/blender-cycles-vs-eevee-next-2026-when-to-use-real-time-when-to-use-ray-tracing/ (RESEARCHED)
- RERA guides: https://www.immobiliertech.com/guides/rera-compliant-landing-page-checklist + https://codelithlab.com/rera-compliance-for-builder-websites-in-india/ + https://sandmotion.in/blog/rera-trakheesi-3d-marketing-compliance/ (RESEARCHED — secondary sources, official verification baki)
- Sweet Home 3D: https://opensource.com/article/19/10/interior-design-sweet-home-3d (RESEARCHED)
- Virtual staging free tiers: https://www.interiorstaging.net/free-virtual-staging + https://roomagen.com/ (RESEARCHED)
- GitHub (sab DEKHA — page khol kar): https://github.com/blender/blender · https://github.com/mpetroff/pannellum · https://github.com/google/marzipano · https://github.com/colmap/colmap · https://github.com/alicevision/Meshroom · https://github.com/BlenderKit/BlenderKit

**UNVERIFIED baki hai:** Kaggle par Eevee headless; Colab ke commercial terms (direct padhe nahi); Rajasthan RERA ke official niyam (guides se hain); hamari modeling skill/samay (koi test project nahi hua); Hugin ki licence/activity; Blender bundled addons ki haalat.
