<!-- Original: /home/hatch/workspace/re-agency-constitution/domain_knowledge/HOOKS_LIBRARY.md -->

# HOOKS_LIBRARY — reel ke pehle 3 second ki kala

**Ye knowledge kab use hogi:** Har reel ka hook chunne se pehle — kaunsa hook is property par chalega, phone footage par possible hai ya nahi, ye yahan se milega.
**Kaise badhegi:** Naya hook mile to neeche "Seekh Log" me date + source ke saath judega. Jo verify nahi = UNVERIFIED.
**Rule yaad rakho:** Hook pehle 1–2 sec me aana chahiye (EDITING_DOMAIN_MAP §14). Har effect par D-010 ka 7-point check pehle lagega.

---

## Hook ke types (har ek ke saath: example, pehle 3 sec, phone par possible?)

### 1. Question Hook — sawaal se roko
- **Pehle 3 sec me kya hota hai:** Bada text ya presenter ki pehli line ek sawaal hoti hai — "3BHK chahiye, budget 1 crore se kam?" Viewer jawab dhundne ke liye rukta hai.
- **Example:** DX7G reel ka beat-word structure iska cousin hai — "THIS HOUSE → CALLING → GOTCHA!" har beat par naya shabd (DX7G_REEL_AUDIT). Sawaal wala roop hamara adaptation hai (INFERRED).
- **Phone footage par possible?** ✅ Haan — sirf text + pehli line chahiye, koi gear nahi.
- **Galti:** Sawaal ka jawab video me na dena.

### 2. Price Hook — price hi pehli line
- **Pehle 3 sec me kya hota hai:** "₹95 lakh me Vaishali me kya milta hai?" — price + area pehle frame par. Viewer turant decide karta hai ye uske liye hai ya nahi.
- **Example:** @tatlondono ka "is price me kya milta hai" hook (REFERENCE_LINKS B6); @propertygallery13 ka first-frame size+location text (REFERENCE_LINKS B4).
- **Phone footage par possible?** ✅ Haan — text overlay hi hai.
- **Galti:** Price client-confirmed na ho (RERA gate) — bina confirm price hook me bhi nahi aayega.

### 3. Shock / Number Hook — bada number, zor wala shabd
- **Pehle 3 sec me kya hota hai:** Ek number ya shabd sabse bada, rang me, awaaz ke saath pop hota hai. Baaki shabd chhote safed.
- **Example:** Sumit reel — emphasis word huge red/pink, surrounding words small white, word-by-word pop synced to speech (SUMIT_REEL_AUDIT).
- **Phone footage par possible?** ✅ Haan — ye editing ka kaam hai (kinetic typography, faster-whisper timing).
- **Galti:** Har shabd bada kar dena = hierarchy khatm (EDITING_DOMAIN_MAP §4).

### 4. Call-Graphic Hook (UI Mockup Hook) — nakli phone call
- **Pehle 3 sec me kya hota hai:** Screen par nakli iPhone incoming-call graphic ("The Perfect House — Mobile", laal/hare button) + "THIS HOUSE" bada text ghar ke peeche (roof letters ko dhakti hai). Presenter lawn par hose se paani dalta hai — mazaak + concept dono.
- **Example:** DX7G reel (karly.closedit) — audit me "the strongest lesson" kaha gaya hai (DX7G_REEL_AUDIT).
- **Phone footage par possible?** ⚠️ Aadha — call graphic Remotion me ban jayega (UI Mockup, EDITING_DOMAIN_MAP §6), lekin ghar ke peeche text ke liye masking chahiye (rembg, sirf chhote hisse par). Asli brand ka logo bina permission nahi (EDITING_DOMAIN_MAP §6).
- **Galti:** Concept ko har reel me dohrana; ya concept itna bada ki property dikhe hi nahi.

### 5. Text-Behind-Subject Hook (Masking Hook) — text bande/ghar ke peeche
- **Pehle 3 sec me kya hota hai:** Bada shabd subject ke peeche jata hai — subject text ke beech ko dhakta hai. Opening line Sumit reel me bilkul aisi thi (head covers middle of text).
- **Example:** Sumit reel opening (SUMIT_REEL_AUDIT) + DX7G "HOUSE" roofline ke peeche + OC Infraventures ka 3D hero word presenter ke peeche (OC_PAGE_AUDIT) + DigiBeez ka 3D glossy keyword (DIGIBEEZ_PAGE_AUDIT).
- **Phone footage par possible?** ⚠️ Haan, lekin mehenga — rembg per-frame mask, sirf hook segment (0–15s) realistic hai CPU par (EDITING_DOMAIN_MAP §8). Kinare par safed/ganda halo = sabse aam galti.
- **Galti:** Text chehre ke upar aa jana; hero text bande ke peeche kat jana (OC ki ek reel me "EL…CO" kata dikha — OC_PAGE_AUDIT).

### 6. Guess-the-Price Hook — price chhupa kar rakho
- **Pehle 3 sec me kya hota hai:** Screen par "Guess The Price" + countdown text, tour shuru. Viewer comment me guess karne ke liye poora dekhta hai, end me price reveal hota hai.
- **Example:** Chhote accounts par chalta format — @abodeslc, @caleb_fitzhenry, @real.mattdavis (REFERENCE_LINKS B7, REPORTED). Bade accounts par chalta hai ya nahi = UNVERIFIED.
- **Phone footage par possible?** ✅ Haan — countdown text + end card hi chahiye, pipeline me aasan hai.
- **Galti:** Price reveal itna late ki viewer nikal jaye; ya guess karne ko kehna lekin comments ka jawab hi na dena (engagement mar jata hai).

### 7. White Flicker Hook — safed chamak wala hook
- **Pehle 3 sec me kya hota hai:** Subject ki cutout frame-by-frame safed chamakti hai (flicker) — aankh turant wahi jati hai.
- **Example:** Aaun Day 13 "White Flicker Hook" — frame cuts + background remove + Luma blow-out + "Glow 2" (AAUN_AUDIT; exact CapCut numbers UNVERIFIED).
- **Phone footage par possible?** ⚠️ Flash asan hai (FFmpeg brightness/eq), cutout flicker bhaari hai (rembg chahiye) — EDITING_DOMAIN_MAP §8.
- **Galti:** Baar-baar flicker = aankh dukhna; sirf hook par, poori reel me nahi.

### 8. First-Frame Title Card Hook — pehla frame hi poster
- **Pehle 3 sec me kya hota hai:** Pehla frame ek socha hua title card hota hai — hero shot + bada text (2–3 fonts mix, ek shabd gold). Random frame nahi.
- **Example:** Karrar Visuals — har reel ka pehla frame designed title card; talking-head reels me pehle 2 sec me bold hook line (KARRAR_PAGE_AUDIT).
- **Phone footage par possible?** ✅ Haan — ye sabse sasta premium trick hai, phone footage par bhi chalega (Karrar audit ki seekh #1).
- **Galti:** Title card itna lamba ki viewer ko lage video shuru hi nahi hua — 2 sec se zyada nahi.

### 9. Day-to-Night Hook — din se raat ek jhatke me
- **Pehle 3 sec me kya hota hai:** Ek hi framing me ghar pehle din me, phir match cut se raat ko jalta hua. Sasta, asardar.
- **Example:** DX7G reel (DX7G_REEL_AUDIT) + Karrar ke cinematic tours ka din → andar → raat order (KARRAR_PAGE_AUDIT).
- **Phone footage par possible?** ✅ Haan — shart ye hai ki ek hi angle din me aur shaam ko dono shoot ho (re_shooting_guide shot #6).
- **Galti:** Angle badal jana — match cut toot jata hai.

### 10. Story Hook — kahani se shuru
- **Pehle 3 sec me kya hota hai:** Ek line ki kahani — "Owner ne ye ghar..." phir tour. Kahani reel ko share karwati hai.
- **Example:** @priyamsaraswat "Best Houses and Stories" (REFERENCE_LINKS B1).
- **Phone footage par possible?** ✅ Haan — sirf script chahiye.
- **Galti:** Jhoothi kahani (no fake rule).

---

## Hook chunne ka rule (kaunsa kab)

| Property ki haalat | Hook |
|---|---|
| Price hi khaas hai | Price Hook / Shock Number |
| Ek khaas dikkat hal hoti hai | Question Hook |
| Ghar ki kahani hai | Story Hook |
| Presenter camera par hai | Text-Behind / Flicker |
| Exterior sundar hai, din+shaam shot milega | Day-to-Night |
| Engagement chahiye, price suspense ban sakta hai | Guess-the-Price |
| Kuch khaas nahi, saaf tour hai | First-Frame Title Card |

**Ek reel = ek hook.** Do hook ek saath = viewer confuse. Aur hook ka concept har reel me naya — DigiBeez ki kamzori (wahi template baar-baar) hum nahi dohraenge.

---

## Seekh Log (nayi seekh yahan date ke saath judegi)

### 2026-11-27 — Seed (D-020)
- 10 hook types seed hue — sab audited reels (Sumit, DX7G, OC, DigiBeez, Karrar, Aaun) + REFERENCE_LINKS se.
- **Knowledge gap:** Koi hook abhi hamari footage par test nahi hua. Kaunsa hook Jaipur buyer par sabse zyada chalta hai = pilot ke baad pata chalega. Guess-the-Price bade accounts par = UNVERIFIED.
