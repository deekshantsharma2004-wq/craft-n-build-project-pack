<!-- Original: /home/hatch/workspace/craft-and-build/brand/final/docs/TYPOGRAPHY_SYSTEM.md -->

# Craft N Build — Typography System (DRAFT · APPROVAL PENDING)

**Status:** Draft — founder approval chat me pending hai.
**Font family:** **Satoshi** (Fontshare, ITF Free Font License v2.0 — commercial logo use allowed, verified 2026-11-30). Font files: `~/.local/share/fonts/satoshi/` (Black, Bold, Medium).

---

## 1. Kaun sa weight kahan

| Weight | File | Kahan use hoga |
|---|---|---|
| **Black (900)** | Satoshi-Black.ttf | Logo wordmark, bade headings, reel ke bade text (price, hook) |
| **Bold (700)** | Satoshi-Bold.ttf | Sub-headings, buttons, card titles, captions ke emphasis shabd |
| **Medium (500)** | Satoshi-Medium.ttf | Body text, bio lines, documents ka normal text |

**Logo wordmark hamesha Satoshi Black me hoga** — aur final logo files me wordmark **font-outline (path) me badla hua hai** (opentype.js se), matlab jis machine par Satoshi na ho, wahan bhi logo ek jaisa dikhega, tootega nahi.

---

## 2. Size scale (screen ke liye sujhav)

| Level | Size | Weight | Example |
|---|---|---|---|
| Display / Hero | 72–120px | Black | Website hero headline, reel hook text |
| H1 | 48–64px | Black | Section headings |
| H2 | 32–40px | Bold | Sub-headings, card titles |
| Body | 16–20px | Medium | Paragraph, bio, description |
| Caption / Small | 12–14px | Medium | Footnotes, labels, timestamps |

**Reel captions (1080×1920):** main caption text kam se kam **48px** (phone par padha jaye), emphasis shabd Bold + brand rang (Violet/Purple Light dark par). Caption style ki poori detail `re_caption_style` skill me hai.

---

## 3. Rules (pakke)

- **Ek hi font family har jagah** — Satoshi. Doosra font jodna = founder approval. (Devanagari Hindi text ke liye Satoshi me Devanagari nahi hai — Hindi captions ke liye Noto Sans Devanagari fallback use hoga; ye UNVERIFIED hai ki kaun sa Devanagari font final hoga — pilot par decide hoga.)
- **Letter-spacing:** bade headings me halka tight (-1% se -2%), chhote labels me halka wide (+2% se +5%, uppercase labels ke liye).
- **Line-height:** headings 1.05–1.15, body 1.5–1.6.
- **Alignment:** left-align default. Center sirf reel end-card / hero jaise display moments par.
- **Case:** Headings Title Case ya Sentence case. ALL CAPS sirf chhote labels (jaise "QUOTATION", section tags) ke liye — poora paragraph kabhi caps nahi.

---

## 4. Galat use (kabhi nahi)

- Logo wordmark ko kisi aur font me dobara type karna ❌ (hamesha outline wali master file use karo)
- Body text Black weight me likhna ❌ (padhna mushkil hota hai)
- 12px se chhota text kahin bhi ❌
- Gradient text chhote size par ❌ (contrast gir jata hai — COLOUR_SYSTEM.md dekho)
