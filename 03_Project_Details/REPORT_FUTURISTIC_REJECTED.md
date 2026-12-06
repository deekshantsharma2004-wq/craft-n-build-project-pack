<!-- Original: /home/hatch/workspace/craft-and-build/brand/futuristic/REPORT_FUTURISTIC.md -->

# Craft N Build — Futuristic Directions (DRAFT · Founder Approval Pending)

Founder feedback (2026-11-30): pichla N Ribbon board "cheap" laga — dynamic + futuristic chahiye, isi UI/UX par posts aur content banege. Isiliye 3 nayi directions, teeno ANIMATED video me. Slogan nahi (hold), "TM" nahi, koi price number nahi. Sab DRAFT — founder chat me dekh kar pick karega.

Har direction me: 1 logo sting (1080×1920, 3.5s) + 2 post templates (1080×1350, 4.5s, loop-friendly) + 1 poster PNG.

## Direction 1 — Neon Glass Future (`dir1-neon-glass/`)
- **Kya hai:** Dark glassmorphism — sheeshe jaisa panel, uske andar glowing violet→purple gradient N, panel ke chaaron ore ghoomti light streaks, floating particles, lime spark. Naam letter-by-letter upar slide hota hai (kinetic type).
- **Kyun:** Glass + glow = modern tech-agency feel; panel ek "UI card" jaisa lagta hai, isliye aage ke saare posts/reels isi card system par ban sakte hain.
- **Post banane me:** Post templates me wahi glass panel + streaks + particles background hai — sirf headline badlo, brand feel waisa hi rahega. Reel end-card ke liye sting seedha use hoga.

## Direction 2 — Liquid Chrome 3D (`dir2-liquid-chrome/`)
- **Kya hai:** Metallic chrome N — chamakta hua liquid-metal look, N par shine sweep guzarta hai, neeche halki reflection, patli silver ring, dark background, spaced futuristic type ("S O F T W A R E • W E B S I T E S • D E S I G N").
- **Kyun:** Chrome = premium/luxury signal. Real-estate ke premium clients (builders, luxury projects) ko ye sabse zyada "badi agency" lagega.
- **Post banane me:** Chrome N har post ka hero rahega; headline bold white. Luxury property posts ke liye best fit.

## Direction 3 — Aurora Mesh (`dir3-aurora-mesh/`)
- **Kya hai:** Behte hue aurora/mesh gradient rang (violet→purple, lime ki halki jhalak) jo dheere-dheere flow hote hain, safed-lavender gradient N, bold kinetic typography — "Craft / N / Build" shabd ek-ek karke aate hain, N lime me.
- **Kyun:** Sabse zyada "alive" aur Gen Z feel. Gradient kabhi rukta nahi, isliye har post/video me movement milega — static kabhi nahi lagega.
- **Post banane me:** Aurora background hi pehchan hai — koi bhi headline daalo, rang khud brand bolenge. Reels ke background ke liye bhi perfect.

## Files
- `dir1-neon-glass/logo-sting.mp4`, `post-new-project.mp4`, `post-property-reel.mp4`, `poster.png`
- `dir2-liquid-chrome/logo-sting.mp4`, `post-new-project.mp4`, `post-property-reel.mp4`, `poster.png`
- `dir3-aurora-mesh/logo-sting.mp4`, `post-new-project.mp4`, `post-property-reel.mp4`, `poster.png`

## QA (U20 — har video ke frames khol kar khud dekhe)
- Saare 9 videos ffprobe se verify: stings 1080×1920 / 3.5s, posts 1080×1350 / 4.5s, 30fps, silent.
- Spelling "Craft N Build" har jagah sahi, koi kata text nahi, koi price/fake number nahi.
- Defects mile aur fix hue: (1) "PROPERTY REEL" headline kinaron ko chhoo rahi thi → font auto-fit (max 86% width) karke re-render. (2) Aurora ke rang gole-gole (bokeh jaise) lag rahe the → zyada blobs + zyada blur + soft falloff karke smooth mesh banaya, re-render.
- Ek sach: ye directions PIL/FFmpeg se bani hain (₹0 route) — asli 3D render (Blender) jitni depth Chrome me nahi hai; founder ko Chrome direction pasand aaye to Blender version baad me ban sakta hai.
