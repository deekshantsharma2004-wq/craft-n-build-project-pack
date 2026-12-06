#!/usr/bin/env python3
"""run_pipeline.py — orchestrator: ingest -> scenes -> autocut -> captions -> grade -> soundmix -> export.

Per-step log + final pipeline_report.md (tool used, time, fallback or not, output path).
Uses venv python if present at ../venv/bin/python, else system python3.
Never overwrites the original input.

Usage: run_pipeline.py <input_video> <work_dir> [--transcript file.txt] [--music file] [--preset day|interior|evening]
"""
import json, subprocess, sys, time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
VENV_PY = HERE.parent / "venv" / "bin" / "python"
PY = str(VENV_PY) if VENV_PY.exists() else sys.executable

def run_step(name, cmd, log_lines):
    t0 = time.time()
    print(f"\n=== STEP: {name} ===")
    print(f"$ {' '.join(cmd)}")
    r = subprocess.run(cmd, capture_output=True, text=True)
    elapsed = round(time.time() - t0, 2)
    log_lines.append(f"--- {name} ({elapsed}s, exit={r.returncode}) ---")
    log_lines.append(r.stdout.strip())
    if r.stderr.strip():
        log_lines.append("[stderr] " + r.stderr.strip()[-3000:])
    print(r.stdout.strip())
    if r.returncode != 0:
        print(r.stderr[-2000:], file=sys.stderr)
        raise RuntimeError(f"Step '{name}' failed (exit {r.returncode})")
    return elapsed

def read_json(p):
    try:
        return json.loads(Path(p).read_text())
    except Exception:
        return {}

def main():
    if len(sys.argv) < 3:
        print("Usage: run_pipeline.py <input_video> <work_dir> [--transcript f] [--music f] [--preset day]", file=sys.stderr); sys.exit(2)
    src, work = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    work.mkdir(parents=True, exist_ok=True)
    transcript = sys.argv[sys.argv.index("--transcript") + 1] if "--transcript" in sys.argv else None
    music = sys.argv[sys.argv.index("--music") + 1] if "--music" in sys.argv else None
    preset = sys.argv[sys.argv.index("--preset") + 1] if "--preset" in sys.argv else "day"
    emphasis_words = sys.argv[sys.argv.index("--emphasis-words") + 1] if "--emphasis-words" in sys.argv else None
    palette = sys.argv[sys.argv.index("--palette") + 1] if "--palette" in sys.argv else "A"

    steps, log_lines = [], []
    total0 = time.time()
    print(f"[pipeline] python={PY} input={src} work={work}")

    # 0 preflight — version check (F-03): galat version = ruk jao, chup-chaap fallback nahi
    e = run_step("preflight", [PY, str(HERE/"preflight.py")], log_lines)
    steps.append(("preflight", "requirements-lock.txt version check", False, e, "—"))

    # 1 ingest
    e = run_step("ingest", [PY, str(HERE/"ingest.py"), str(src), str(work)], log_lines)
    ing = read_json(work/"ingest_report.json")
    work_copy = ing.get("work_copy", str(work/"input.mp4"))
    steps.append(("ingest", ing.get("tool","ffprobe"), False, e, work_copy))

    # 2 scenes
    e = run_step("scenes", [PY, str(HERE/"scenes.py"), work_copy, str(work/"scenes.json")], log_lines)
    sc = read_json(work/"scenes.json")
    steps.append(("scenes", sc.get("tool","?"), sc.get("fallback_used", False), e, str(work/"scenes.json")))

    # 3 autocut
    trimmed = work/"trimmed.mp4"
    e = run_step("autocut", [PY, str(HERE/"autocut.py"), work_copy, str(trimmed), str(work/"cut_log.json")], log_lines)
    ac = read_json(work/"cut_log.json")
    steps.append(("autocut", ac.get("tool","?"), ac.get("fallback_used", False), e, str(trimmed)))

    # 4 captions
    cap_cmd = [PY, str(HERE/"captions.py"), str(trimmed), str(work), "--palette", palette]
    if transcript:
        cap_cmd += ["--transcript", transcript]
    if emphasis_words:
        cap_cmd += ["--emphasis-words", emphasis_words]
    e = run_step("captions", cap_cmd, log_lines)
    cp = read_json(work/"captions_report.json")
    captioned = cp.get("output", str(work/"captioned.mp4"))
    steps.append(("captions", cp.get("tool","?"), cp.get("fallback_used", False), e, captioned))

    # 5 grade
    graded = work/"graded.mp4"
    e = run_step("grade", [PY, str(HERE/"grade.py"), captioned, str(graded), "--preset", preset], log_lines)
    steps.append(("grade", f"FFmpeg preset '{preset}' (UNTESTED-PRESET)", False, e, str(graded)))

    # 6 soundmix
    mixed = work/"mixed.mp4"
    sm_cmd = [PY, str(HERE/"soundmix.py"), str(graded), str(mixed)]
    if music:
        sm_cmd += ["--music", music]
    e = run_step("soundmix", sm_cmd, log_lines)
    sm = read_json(work/"soundmix_report.json")
    steps.append(("soundmix", "loudnorm 2-pass + ebur128 verify", False, e, str(mixed)))

    # 7 export
    final = work/"final.mp4"
    e = run_step("export", [PY, str(HERE/"export.py"), str(mixed), str(final)], log_lines)
    ex = read_json(work/"export_report.json")
    steps.append(("export", "FFmpeg libx264 1080x1920", False, e, str(final)))

    total = round(time.time() - total0, 2)
    (work/"pipeline.log").write_text("\n\n".join(log_lines))

    # Run-report (F-12 fix): har step ka status — fallback chhupe nahi, dikhe.
    run_report = {
        "generated": datetime.now(timezone.utc).isoformat(),
        "input": str(src), "total_s": total,
        "steps": [{"step": n, "tool": t, "status": "FALLBACK" if fb else "PASS",
                   "time_s": el, "output": o} for n, t, fb, el, o in steps],
        "any_fallback": any(fb for _, _, fb, _, _ in steps),
    }
    (work/"run_report.json").write_text(json.dumps(run_report, indent=2))
    if run_report["any_fallback"]:
        print("\n[pipeline] ⚠️ FALLBACK CHALA — run_report.json me saaf likha hai. "
              "QA ise PASS-WITH-FALLBACK dikhayega (F-12).")

    # Final report — all numbers measured, never guessed (B4)
    ev = sm.get("ebur128_verify", {})
    lines = [
        "# Pipeline Report — Real Media Edit Pipeline v1",
        f"Generated: {datetime.now(timezone.utc).isoformat()}",
        f"Input: `{src}` (original untouched; work copy used)",
        f"Python: `{PY}`",
        f"Total time: **{total}s**",
        "",
        "## Steps",
        "| Step | Tool used | Fallback? | Time (s) | Output |",
        "|---|---|---|---|---|",
    ]
    for name, tool, fb, el, outp in steps:
        lines.append(f"| {name} | {tool} | {'YES' if fb else 'no'} | {el} | `{outp}` |")
    lines += [
        "",
        "## Measured numbers (ffprobe / ebur128 — not guessed)",
        f"- Input: {ing.get('video',{}).get('width')}x{ing.get('video',{}).get('height')} "
        f"@ {ing.get('video',{}).get('fps')}fps, {ing.get('duration_s')}s, "
        f"audio={ing.get('audio')}",
        f"- Scenes detected: {sc.get('scene_count')} ({sc.get('tool')})",
        f"- Autocut: {ac.get('input_duration_s')}s -> {ac.get('output_duration_s')}s "
        f"(removed {ac.get('removed_s')}s)",
        f"- Captions: {cp.get('word_count')} words, font={cp.get('font_used')}, "
        f"emphasis mode: {cp.get('emphasis_mode')}, marked={cp.get('emphasis_marked')}, palette={cp.get('palette')}",
        f"- Loudness verify (ebur128): integrated={ev.get('integrated_lufs')} LUFS, "
        f"LRA={ev.get('loudness_range_lu')} LU, true peak={ev.get('true_peak_dbtp')} dBTP "
        f"(target -14 LUFS / -1 dBTP)",
        f"- Export measured: {ex.get('measured')}",
        "",
        "## Honest gaps",
        "- Grade preset values are UNTESTED-PRESET (v1 starting points, not benchmarked on real footage).",
        "- Emphasis = marked-only (F-06 fix); script me mark na ho to koi shabd bada nahi hoga.",
        "- Masking/rembg NOT in v1 (segment-only tareeka alag se test hua hai, pipeline me nahi).",
        "- Hindi word-timing: synthetic TTS test hua hai (FIXES_ROUND1_REPORT); asal human speech ka test pilot par hoga.",
        "",
        f"Final file: `{final}`",
        f"Full log: `{work/'pipeline.log'}`",
    ]
    report = work/"pipeline_report.md"
    report.write_text("\n".join(lines) + "\n")
    print(f"\n[pipeline] DONE in {total}s. Final: {final}\n[pipeline] Report: {report}")

if __name__ == "__main__":
    main()
