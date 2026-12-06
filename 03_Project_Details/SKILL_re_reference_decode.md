<!-- Original: /home/hatch/workspace/custom-skills/re_reference_decode/SKILL.md -->

# RE Reference Decode — reference video se two versions (Real Media, Jaipur)

**Status: RESEARCHED / UNTESTED** — method constitution + audits (Sumit, DX7G, Aaun) se bana hai. Is machine par kisi reference par poora decode→build cycle abhi test nahi hua.

**Ye skill kab use karein:** Jab founder/client koi reference reel de ("isi style me banao") — ya jab kisi page/reel ka style seekhna ho. D-008: references sirf style/skills seekhne ke liye hain; unke naam/bio/earnings/followers focus nahi hain (claims par zyada se zyada ek-line "unverified" note).

Format: **Technical word** = simple matlab.

---

## 1. Constitution two-version rule (sabse bada niyam)

Har reference par **do versions** bante hain (WORKFLOW.md pilot workflow):

| Version | Simple matlab | Kab |
|---|---|---|
| **Version A — Reference-Faithful** | Reference jaisa hi banaya hua (style, pacing, text, rang — sab reference ke hisaab se) | Pehle |
| **Version B — Muse Direction** | Muse ki apni behtar direction (wahi seekh, par hamare brand/property ke hisaab se behtar) | Baad me |

Ek hi version banana = rule todna. Founder dono dekh kar faisla karega.

## 2. Asset extraction — naap kar (andaz se nahi)

**Asset Extraction** = reference se uske hisse naap-naap kar nikalna. Har cheez number me likho:

1. **Timing / Pacing** — har shot kitne second ka hai; cut kahan girta hai; hook pehle kitne second me hai. (PySceneDetect se shot list nikal sakti hai — RESEARCHED route.)
2. **Colours** — main rang kaun se hain (hex code me likho jahan ho sake); din/raat ke rang alag-alag.
3. **Text Style** — font type (mota/gol/condensed), size ka anupaat (chhota→bada), jagah (centre/neeche), rang, kitne shabd ek baar me.
4. **Camera Moves** — pan/push-in/tilt/orbit kaun sa kahan (domain map §3 ke naam use karo).
5. **Transitions** — hard cut/match cut/whip/zoom kaun sa kahan, kyun kaam kar raha hai.
6. **Sound** — music mood, beat par cut hai ya nahi, SFX kahan, ducking hai ya nahi.
7. **Motion Graphics** — kinetic type, price card, lower third, icons — style + timing.

## 3. Observed vs Inferred — alag-alag label (lazmi)

Har finding par label lagega (WORKFLOW.md: "observed vs inferred alag"):

- **OBSERVED** = jo video me seedha dikha/naapa gaya (shot 2.1 sec ka hai; text neeche-centre hai).
- **INFERRED** = tark se nikla nateeja (ye 60fps shoot lagta hai; ye CapCut ka X effect lagta hai).
- **UNVERIFIED** = pakka nahi (tool kaun sa use hua, ye guess hai).

Inferred ko observed bolna = A2/A4 galti (fact invent karna / snippet ko proof manna). Label hamesha saath rahega.

## 4. Technique list (D-006 + D-010)

- Reference me use hui **har technique ka naam + best part** list karo (founder ki vocabulary ke liye — DECISIONS D-006/D-010).
- Har technique jo hum apnayenge, us par **D-010 7-point check** lagega: (1) kyun, (2) kis liye, (3) kaise, (4) possible mistakes, (5) kya bilkul nahi karna, (6) achha/bura, (7) dusri cheez kharab to nahi hogi.
- Reference ka effect **galat jagah/galat direction** me lagana founder ki asal chinta hai (D-011) — placement/direction/timing check bhi 7-point ke saath lagega.

## 5. Side-by-side compare

**Side-by-Side Compare** = reference aur hamara version ek saath chala kar milana.

- FFmpeg `hstack`/`vstack` se dono video ek frame me (domain map §4 split-screen route).
- Check: shot timing mila? text jagah mili? rang mila? pacing mili? Jahan farq hai, wahan wajah likho — jaan-bujh kar (Version B) ya galti se (fix karo).
- Compare bina "reference jaisa bana" bolna MANA (A2).

## 6. Masking regression test (Part 9.4)

**Masking** = bande/ghar ko kaat kar text peeche rakhna. **Regression Test** = har render par wahi jaanch dobara — purani galti wapas to nahi aayi.

- Har render par check: text chehre par to nahi? Mask kinara saaf hai (koi safed/ganda **halo** = kinare ki chamak nahi)? Flicker (jhilmil) to nahi? (B3 galti rok)
- Tool: **rembg** — **LICENCE TRAP: default BRIA model commercial = PAID (REJECT)**; sirf commercial-safe model, weight licence alag verify. CPU par slow — sirf chhote hisse.
- Test fail = render REJECT, dobara banao. "Thoda sa hi hai" nahi chalega (B8: critical failure = FAIL, average se nahi bachta).

## 7. D-015 brand rule

- Reference se seekha 3D/2.5D motion **hamare brand** (rang/motion) me hi banega — reference ka generic preset copy karna = REJECT (DECISIONS D-015).
- Reference ki seekh = *tareeka* (timing, placement, pacing), *brand content* (unki palette/logo) copy nahi hoga.

## 8. Benchmarks (naapne layak)

- Har reference ka decode sheet maujood: timing, colours, text style, pacing — numbers me.
- Har finding par OBSERVED/INFERRED/UNVERIFIED label.
- Version A + Version B dono bane; side-by-side compare record maujood.
- Har adopted technique par D-010 check likha hua.
- Masking regression test har render par pass (kinara saaf, chehre par text nahi, flicker nahi).

## 9. Possible mistakes (mistake register se)

- **A1/A4** — reference ke claims (earnings, followers) ko fact bolna. Rok: D-008 — claims side-note, style hi focus.
- **A2** — "reference jaisa bana liya" bina compare ke. Rok: side-by-side proof.
- **B1** — reference ko copy karke generic output ko premium bolna. Rok: Version B + D-015 brand-bound.
- **B3** — galat masking edge / text chehre par. Rok: regression test har render par.
- **B7** — ek hi galti dobara bina root cause. Rok: har rejection par root cause + regression test + verify.
- **D5** — purane project ki baat is project me mix karna. Rok: fresh scope, har reference isi project ke hisaab se.

## 10. QA checks

1. Decode sheet numbers me hai, labels ke saath?
2. Version A aur B dono hain? Side-by-side compare hua?
3. Har technique ka naam + best part list hai (founder vocabulary)?
4. Masking regression test pass hai?
5. Kuch bhi reference se copy hua hai jo hamare brand se nahi milta (D-015)?

## Sources
- SKILLS_ASSETS_SOURCING_PLAN.md §2.2 (is skill ka spec), §4 (teachers: Aaun, Sumit R-1, DX7G R-2 — AUDITED).
- WORKFLOW.md (pilot workflow: two versions, observed vs inferred, masking regression test Part 9.4).
- DECISIONS.md D-006 (vocabulary), D-008 (style focus), D-010 (7-point), D-011 (intent expansion), D-015 (brand-bound 3D).
- EDITING_DOMAIN_MAP.md §3–§8 (technique naam), §14 (benchmarks).
- MISTAKE_AND_MISCONDUCT_REGISTER.md (A1, A2, A4, B1, B3, B7, D5).

**Note:** follow_provided_reference skill (disk par) ka *method* constitution two-version rule se milta hai — ye skill usi method ka RE-specific roop hai, purani skill ka content copy nahi kiya gaya (founder rule).
