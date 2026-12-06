<!-- Original: /home/hatch/workspace/craft-and-build/brand/v3-craft/REPORT_V3.md -->

# Craft N Build — V3 Brand Directions (DRAFT · Approval Pending)

Founder ne V2 reject kiya tha: "IT LOOKS AI GENERATED." V3 me wo galti dohraai nahi gayi — koi procedural gradient+particles nahi, koi font-letter+gradient logo nahi. Teeno directions haath ki design jaisi banayi gayi hain: custom geometry, film grain, asal easing (ease-out + halka overshoot), dhyaan se kerning. Sab DRAFT hai — founder chat me dekh kar pick karega.

---

## Direction 1 — Hand-Crafted Monogram
**Kya hai:** Grid par haath se banaya interlocking C+N+B mark — C ka arc, uske andar N, aur N ki right stem hi B ki stem hai (do bumps). Ek hi lime point (N ke top-left joint par). Sting me mark stroke-by-stroke draw-on hota hai, phir wordmark akshar-akshar uthta hai.
**Kyun AI nahi lagega:** Mark kisi font ka letter nahi hai — custom vector geometry hai. Flat rang (safed + ek lime point), koi rainbow gradient nahi. Har frame par film grain. Motion me ease-out + overshoot hai, linear program-wali harkat nahi.
**Post banane me kaise kaam aayega:** Mark chhota karke top-left corner me baithta hai, headline neeche — har post ke liye sirf headline badalna hai. Mark DP/favicon/watermark har jagah chalega kyunki ek-rang hai.

## Direction 2 — Blender Chrome N
**Kya hai:** Blender (Cycles) me asal 3D chrome N — metallic material, studio light cards (safed key, violet rim, lime strip), slow rotation, dark studio background. Upar wordmark + grain composite.
**Kyun AI nahi lagega:** Ye procedural 2D effect nahi — asal 3D geometry par asal light reflection hai. Grain + dark studio ise photo jaisa banata hai.
**Post banane me kaise kaam aayega:** Chrome N hero visual hai — post ke upar 3D N, neeche text band. Premium/futuristic feel sabse zyada isi me hai.
**Sach (QA):** Ye teeno me sabse kamzor hai — final angle par N slab/kitaab jaisa lagta hai, letter saaf nahi padhta (Satoshi Black ka N chauda hai + rotation). Agar founder ko chrome direction pasand aaye to fix taiyaar hai: patla letter, kam rotation, dobara render (script `blender_chrome2.py` ready hai, sirf render time lagega).

## Direction 3 — Editorial Type-First
**Kya hai:** Typography hi hero hai — Swiss/editorial layout: bade CRAFT / N (lime) / BUILD, upar meta row (EST. JAIPUR · SOFTWARE / WEBSITES / DESIGN), neeche numbered index (01 Software, 02 Websites, 03 Design). Post me wahi system: kicker, badi headline, meta table.
**Kyun AI nahi lagega:** Koi effect hi nahi — sirf type, spacing aur grid. Editorial design insaan ki sabse purani pehchan hai. Grain + kinetic lekin insaan-wali pace (overshoot ke saath slide).
**Post banane me kaise kaam aayega:** Sabse aasan system — har post ek hi grid: upar naam, beech me badi headline, neeche meta rows. Naya post = sirf text badlo.

---

## QA ka sach
- Har video ke frames nikaal kar khud dekhe; ffprobe se sab verify (stings 1080×1920, posts 1080×1350, 30fps, silent; Dir1/Dir3 sting 3.5s post 4.5s; Dir2 sting 3.2s post 4.2s — Blender 6fps render + interpolation ki wajah se).
- Spelling "Craft N Build" har jagah sahi. Koi price number nahi, slogan nahi, "TM" nahi, personal naam kahin nahi.
- Defects mile aur fix karke re-render kiya: (1) Dir3 me "CRAFT" right edge se kat raha tha → auto-fit font size; (2) Dir1 me B ke bumps blob ban rahe the → bada radius + patla stroke.
- Blender ki sachchai: Eevee is VM par nahi chala (libEGL missing tha — apt se install kiya, phir bhi software-GL par 4m16s/frame). Cycles CPU par 360×640, 12 samples, 6fps render karke upscale + minterpolate kiya gaya. Isiliye Dir2 thoda soft hai aur duration 3.2/4.2s hai. GPU mile to full-res re-render ho sakta hai.
- Dir2 ka letter-readability issue upar saaf likha hai — chhupaya nahi gaya.

## Files
- Dir1: `dir1-monogram/` — logo-sting.mp4, post-new-project.mp4, poster.png
- Dir2: `dir2-blender-chrome/` — logo-sting.mp4, post-new-project.mp4, poster.png (+ poster_post.png)
- Dir3: `dir3-editorial/` — logo-sting.mp4, post-new-project.mp4, poster.png
- Build scripts isi folder me hain (`build_pil.py`, `blender_chrome2.py`, `composite_dir2.py`) — aage ke posts isi system se ban sakte hain.
