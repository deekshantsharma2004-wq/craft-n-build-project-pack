#!/usr/bin/env python3
"""captions.py — word-timed captions -> ASS (Sumit style) -> burn-in.

Primary: faster-whisper (small, int8, word_timestamps) if importable.
Fallback: transcript text file with even timing (logged FALLBACK clearly).
If faster-whisper runs but finds NO speech (e.g. synthetic tones) -> logged
honestly as "no speech detected", then transcript fallback used to prove render path.

Sumit style (SUMIT_REEL_AUDIT.md): centred, small white words + huge coloured
emphasis word, word-by-word pop. Emphasis = MARKED-ONLY (F-06 fix, 2026-11-27):
sirf wahi shabd bada hota hai jo script me *word* se mark ho (transcript path)
ya --emphasis-words me diya gaya ho (whisper path). Mark na ho to koi shabd
bada nahi hoga — purani last/longest heuristic hata di gayi hai.

Fonts (F-08 fix): base = Montserrat ExtraBold, emphasis = Anton (dono OFL,
~/.local/share/fonts/realmedia/ me installed, licence files saath).
Palette (BRAND_MOTION_SYSTEM.md, PROPOSED — founder pick baki): default A
(Jaipur Heritage: emphasis Deep Maroon #7A1F2B, base Warm White #F7F3EC).
--palette B|C se badal sakte hain.

Safe zones (EDITING_DOMAIN_MAP §12): top ~14%, bottom ~20-35%, sides ~6%.
For 1080x1920: MarginL/R=65 (~6%), MarginV=460 (~24% from bottom, alignment=2).
Alignment 2 = bottom-centre. Captions sit above platform UI dead zone.

Usage: captions.py <video> <work_dir> [--transcript file.txt] [--brand-color &H00FFFF00]
Outputs: <work_dir>/words.json, <work_dir>/captions.ass, <work_dir>/captioned.mp4
"""
import json, subprocess, sys, time
from pathlib import Path

# Palettes (BRAND_MOTION_SYSTEM.md §1 — PROPOSED, founder pick baki hai).
# ASS colour format &HAABBGGRR (alpha, blue, green, red).
PALETTES = {
    "A": {"emphasis": "&H002B1F7A", "base": "&H00ECF3F7"},  # Deep Maroon #7A1F2B / Warm White #F7F3EC
    "B": {"emphasis": "&H00C9B818", "base": "&H00FFFFFF"},  # Bright Cyan #18B8C9 / Pure White
    "C": {"emphasis": "&H003A5DB6", "base": "&H00EFF6FA"},  # Terracotta #B65D3A / Sand White #FAF6EF
}
FONT_BASE = "Montserrat ExtraBold"  # OFL, installed (F-08 fix)
FONT_EMPHASIS = "Anton"             # OFL, installed (F-08 fix)
BASE_SIZE = 54
EMPHASIS_SIZE = 150  # BRAND_MOTION L3 spec: ~140-220px

def ass_time(s: float) -> str:
    h = int(s // 3600); m = int((s % 3600) // 60); sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"

def try_whisper(video: str):
    """Returns (words, note). words=None if tool missing."""
    try:
        from faster_whisper import WhisperModel
    except Exception as e:
        return None, f"faster-whisper import failed: {e}"
    try:
        model = WhisperModel("small", device="cpu", compute_type="int8")
        segments, info = model.transcribe(video, word_timestamps=True, vad_filter=True)
        words = []
        for seg in segments:
            for w in (seg.words or []):
                words.append({"word": w.word.strip(), "start": round(w.start, 3),
                              "end": round(w.end, 3), "emphasis": False})
        return words, f"language={info.language} prob={round(info.language_probability,3)}"
    except Exception as e:
        return None, f"faster-whisper run failed: {e}"

def transcript_words(text: str, duration: float):
    """Even timing across duration — FALLBACK ONLY, timing is approximate by design.
    Emphasis marking (F-06): *word* ya **word** = emphasis=True (asterisk hat jayega)."""
    toks = text.split()
    if not toks:
        return []
    parsed = []
    for t in toks:
        emph = t.startswith("*") and t.endswith("*") and len(t) > 2
        parsed.append((t.strip("*"), emph))
    step = duration / len(parsed)
    return [{"word": w, "start": round(i * step, 3), "end": round((i + 1) * step, 3),
             "emphasis": e} for i, (w, e) in enumerate(parsed)]

def mark_emphasis(words, emphasis_list):
    """Whisper path ke liye: --emphasis-words wale shabd mark karo (case/punct-insensitive)."""
    import re as _re
    targets = {_re.sub(r"[^\w]", "", t).lower() for t in emphasis_list if t.strip()}
    n = 0
    for w in words:
        if _re.sub(r"[^\w]", "", w["word"]).lower() in targets:
            w["emphasis"] = True
            n += 1
    return n

def group_phrases(words, max_words=4, max_gap=0.6):
    phrases, cur = [], []
    for w in words:
        if cur and (len(cur) >= max_words or w["start"] - cur[-1]["end"] > max_gap):
            phrases.append(cur); cur = []
        cur.append(w)
    if cur:
        phrases.append(cur)
    return phrases

def build_ass(words, play_res_x=1080, play_res_y=1920, palette="A") -> str:
    pal = PALETTES.get(palette, PALETTES["A"])
    emph_color, base_color = pal["emphasis"], pal["base"]
    header = f"""[Script Info]
Title: Real Media Captions v2 (Sumit style, marked emphasis, palette {palette} PROPOSED)
ScriptType: v4.00+
PlayResX: {play_res_x}
PlayResY: {play_res_y}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,{FONT_BASE},{BASE_SIZE},{base_color},{base_color},&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,3,1,2,65,65,460,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    for phrase in group_phrases(words):
        if not phrase:
            continue
        # Emphasis = MARKED-ONLY (F-06 fix): sirf emphasis=True wale shabd bade honge.
        # Word-by-word pop: each word appears at its start time; phrase shown cumulatively.
        for i, w in enumerate(phrase):
            start = w["start"]
            # Each cumulative event ends when the NEXT word starts (else libass stacks overlaps).
            end = phrase[i + 1]["start"] if i + 1 < len(phrase) else phrase[-1]["end"]
            if end <= start:
                end = start + 0.05
            shown = []
            for j, pw in enumerate(phrase[: i + 1]):
                if pw.get("emphasis"):
                    shown.append(rf"{{\fn{FONT_EMPHASIS}\c{emph_color}\fs{EMPHASIS_SIZE}}}{pw['word']}{{\fn{FONT_BASE}\c{base_color}\fs{BASE_SIZE}}}")
                else:
                    shown.append(pw["word"])
            text = " ".join(shown)
            lines.append(f"Dialogue: 0,{ass_time(start)},{ass_time(end)},Default,,0,0,0,,{text}")
    return header + "\n".join(lines) + "\n"

def main():
    t0 = time.time()
    if len(sys.argv) < 3:
        print("Usage: captions.py <video> <work_dir> [--transcript file.txt]", file=sys.stderr); sys.exit(2)
    video, work = sys.argv[1], Path(sys.argv[2])
    work.mkdir(parents=True, exist_ok=True)
    transcript = None
    if "--transcript" in sys.argv:
        transcript = Path(sys.argv[sys.argv.index("--transcript") + 1]).read_text().strip()
    emphasis_list = []
    if "--emphasis-words" in sys.argv:
        emphasis_list = sys.argv[sys.argv.index("--emphasis-words") + 1].split(",")
    palette = sys.argv[sys.argv.index("--palette") + 1] if "--palette" in sys.argv else "A"

    # duration for fallback timing
    pr = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
                         "-of", "csv=p=0", video], capture_output=True, text=True)
    dur = float(pr.stdout.strip())

    words, note = try_whisper(video)
    tool, fallback = "faster-whisper small int8", False
    if words is None:
        print(f"[captions] TOOL MISSING — {note}. FALLBACK: transcript even-timing.")
        tool, fallback = "transcript even-timing (fallback)", True
        if not transcript:
            print("[captions] ERROR: no transcript provided for fallback.", file=sys.stderr); sys.exit(1)
        words = transcript_words(transcript, dur)
    elif len(words) == 0:
        print(f"[captions] faster-whisper ran but NO SPEECH DETECTED ({note}). "
              "This is expected for synthetic tones. Using transcript fallback to prove ASS render path.")
        tool, fallback = "faster-whisper (no speech) + transcript fallback", True
        if not transcript:
            print("[captions] ERROR: no speech and no transcript provided.", file=sys.stderr); sys.exit(1)
        words = transcript_words(transcript, dur)

    # Emphasis marking (F-06): whisper path par --emphasis-words se mark karo;
    # transcript path par *word* pehle se parse ho chuka hai.
    if emphasis_list:
        mark_emphasis(words, emphasis_list)
    marked = sum(1 for w in words if w.get("emphasis"))
    (work / "words.json").write_text(json.dumps(
        {"tool": tool, "fallback_used": fallback, "note": note, "word_count": len(words),
         "emphasis_marked": marked, "words": words}, indent=2))
    ass = build_ass(words, palette=palette)
    ass_path = work / "captions.ass"
    ass_path.write_text(ass)

    out = work / "captioned.mp4"
    # ass filter needs escaped path; run from work dir with relative name
    r = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-i", str(Path(video).resolve()),
                        "-vf", f"ass={ass_path.name}",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                        "-c:a", "copy", str(out.resolve())],
                       capture_output=True, text=True, cwd=str(work))
    if r.returncode != 0:
        print(f"[captions] burn-in FAILED:\n{r.stderr[-2000:]}", file=sys.stderr); sys.exit(1)

    meta = {"tool": tool, "fallback_used": fallback,
            "font_used": f"{FONT_BASE} (base) + {FONT_EMPHASIS} (emphasis)",
            "font_note": "OFL fonts installed ~/.local/share/fonts/realmedia/ (fc-list verified, F-08 fix); licence files saath hain",
            "emphasis_mode": "marked-only (F-06 fix): *word* transcript me ya --emphasis-words se; heuristic hata di gayi",
            "emphasis_marked": marked, "palette": f"{palette} (PROPOSED — founder pick baki)",
            "word_count": len(words), "ass_file": str(ass_path), "output": str(out),
            "elapsed_s": round(time.time() - t0, 3)}
    (work / "captions_report.json").write_text(json.dumps(meta, indent=2))
    print(f"[captions] tool={tool} fallback={fallback} words={len(words)} -> {out} ({meta['elapsed_s']}s)")

if __name__ == "__main__":
    main()
