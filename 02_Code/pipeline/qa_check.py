#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Real Media — QA Watchdog (automated checks)
=============================================
Ye script final video file ko naap kar batata hai: PASS / FAIL / UNKNOWN.
Ye sirf NAAP sakta hai — aankh se dekhna (safe zone, masking kinare,
chehre par text, spelling) iske bas ka NAHI hai. Wo checks
MANUAL-CHECK-REQUIRED aayenge. Script kabhi jhootha PASS nahi dega
(Mistake Register A2/A7).

Usool (BENCHMARKS.md + D-014):
  - Ek bhi critical FAIL = poora FAIL. Average score se koi nahi bachta (B8).
  - Jo naap nahi hua = UNKNOWN, PASS nahi.
  - Exit code 0 sirf tab, jab koi FAIL na ho.

Specs (EDITING_DOMAIN_MAP.md §13 + §11):
  1080x1920, H.264, 30fps, AAC 48kHz, duration <= 60s (warn > 45s),
  loudness -15.5..-12.5 LUFS (target -14), true peak <= -1.0 dBTP.

Sirf Python stdlib + ffprobe/ffmpeg (machine par pehle se hain). Koi pip nahi.

Istemaal:
  python3 qa_check.py video.mp4
  python3 qa_check.py video.mp4 --captions-burned   # captions video me ghule hue hain
"""

import argparse
import json
import os
import re
import subprocess
import sys

# ---- Pass/fail ke number (EDITING_DOMAIN_MAP §11/§13 se) ----
REQ_W, REQ_H = 1080, 1920
REQ_FPS = 30.0
FPS_TOL = 0.5
REQ_VCODEC = "h264"
REQ_ACODEC = "aac"
REQ_SAMPLE_RATE = 48000
MAX_DURATION_S = 60.0
WARN_DURATION_S = 45.0
LUFS_MIN, LUFS_MAX = -15.5, -12.5   # target -14 LUFS
TP_MAX = -1.0                        # dBTP
BITRATE_MIN_MBPS, BITRATE_MAX_MBPS = 8.0, 12.0   # 1080x1920 reel target band (F-09 fix)


def run(cmd):
    """Command chalao, (returncode, stdout, stderr) do. Kabhi crash nahi."""
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        return p.returncode, p.stdout or "", p.stderr or ""
    except Exception as e:  # tool hi na mile to bhi sach batao
        return -1, "", str(e)


def ffprobe_json(path):
    rc, out, err = run([
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", path,
    ])
    if rc != 0 or not out.strip():
        return None, err.strip() or "ffprobe fail"
    try:
        return json.loads(out), ""
    except json.JSONDecodeError as e:
        return None, f"ffprobe output samajh nahi aaya: {e}"


def parse_fps(stream):
    """avg_frame_rate '30000/1001' jaisi hoti hai — number banao."""
    for key in ("avg_frame_rate", "r_frame_rate"):
        v = stream.get(key, "")
        if v and v != "0/0":
            try:
                if "/" in v:
                    num, den = v.split("/", 1)
                    den = float(den)
                    return float(num) / den if den else None
                return float(v)
            except ValueError:
                continue
    return None


def measure_loudness(path):
    """
    ffmpeg loudnorm (measure mode) se integrated LUFS + true peak naapo.
    Return: (lufs, true_peak, error_text). Naap na ho to (None, None, wajah).
    """
    rc, _out, err = run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", path,
        "-af", "loudnorm=I=-14:TP=-1:LRA=11:print_format=json",
        "-f", "null", "-",
    ])
    # loudnorm ka JSON stderr me aata hai — aakhiri {...} block pakdo
    m = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", err, re.DOTALL)
    if m:
        try:
            data = json.loads(m[-1])
            return float(data["input_i"]), float(data["input_tp"]), ""
        except (json.JSONDecodeError, KeyError, ValueError):
            pass
    # Fallback: ebur128 summary parse karo ("I:  -14.0 LUFS" / "Peak: -1.0 dBFS")
    rc2, _o2, err2 = run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", path,
        "-af", "ebur128=peak=true", "-f", "null", "-",
    ])
    lufs_m = re.findall(r"\bI:\s*(-?\d+(?:\.\d+)?)\s*LUFS", err2)
    peak_m = re.findall(r"True peak:\s*\n?\s*Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS", err2)
    if not peak_m:
        peak_m = re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS", err2)
    if lufs_m and peak_m:
        return float(lufs_m[-1]), float(peak_m[-1]), ""
    return None, None, "loudness naap nahi hua (parse fail) — UNKNOWN, PASS nahi"


def find_sidecar(video_path, exts):
    """Video ke saath wali folder me usi naam ki sidecar file dhoondho."""
    base, _ = os.path.splitext(video_path)
    for ext in exts:
        cand = base + ext
        if os.path.isfile(cand):
            return cand
    return None


def find_licence_log(video_path):
    """Video ke saath licence_log.md / .json hai? (koi bhi naam variant)"""
    folder = os.path.dirname(os.path.abspath(video_path))
    for name in ("licence_log.md", "licence_log.json",
                 "license_log.md", "license_log.json",
                 "LICENCE_LOG.md", "LICENSE_LOG.md"):
        cand = os.path.join(folder, name)
        if os.path.isfile(cand):
            return cand
    return None


def main():
    ap = argparse.ArgumentParser(
        description="Real Media QA watchdog — video file naap kar PASS/FAIL/UNKNOWN")
    ap.add_argument("video", help="video file ka path (mp4)")
    ap.add_argument("--captions-burned", action="store_true",
                    help="captions video ke andar ghule (burned) hain — "
                         "sidecar nahi hai. Watchdog aankh se phir bhi verify karega.")
    ap.add_argument("--run-report", default=None,
                    help="pipeline ka run_report.json (F-12). Na do to video ke "
                         "folder me run_report.json dhoondha jayega.")
    args = ap.parse_args()
    path = args.video

    results = []  # (check_name, status, detail, critical)

    def add(name, status, detail, critical=True):
        results.append((name, status, detail, critical))

    print("=" * 64)
    print("Real Media QA Watchdog — automated naap")
    print(f"File: {path}")
    print("=" * 64)

    if not os.path.isfile(path):
        print(f"FAIL  file mili hi nahi: {path}")
        print("OVERALL: FAIL (file nahi hai)")
        return 1

    probe, perr = ffprobe_json(path)
    if probe is None:
        add("ffprobe", "FAIL", f"file padh nahi sakte: {perr}")
        print_results(results)
        return 1

    streams = probe.get("streams", [])
    fmt = probe.get("format", {})
    vstreams = [s for s in streams if s.get("codec_type") == "video"]
    astreams = [s for s in streams if s.get("codec_type") == "audio"]

    # ---- 1. Resolution ----
    if not vstreams:
        add("Resolution", "FAIL", "video stream hi nahi hai")
    else:
        v = vstreams[0]
        w, h = v.get("width"), v.get("height")
        if w == REQ_W and h == REQ_H:
            add("Resolution", "PASS", f"{w}x{h} (chahiye {REQ_W}x{REQ_H})")
        else:
            add("Resolution", "FAIL", f"{w}x{h} hai, chahiye {REQ_W}x{REQ_H}")

    # ---- 2. FPS ----
    if not vstreams:
        add("FPS", "FAIL", "video stream nahi — fps naap nahi sakte")
    else:
        fps = parse_fps(vstreams[0])
        if fps is None:
            add("FPS", "UNKNOWN", "ffprobe se fps nahi mila")
        elif abs(fps - REQ_FPS) <= FPS_TOL:
            add("FPS", "PASS", f"{fps:.2f} fps (chahiye {REQ_FPS:.0f} ±{FPS_TOL})")
        else:
            add("FPS", "FAIL", f"{fps:.2f} fps hai, chahiye {REQ_FPS:.0f} ±{FPS_TOL}")

    # ---- 3. Video codec ----
    if not vstreams:
        add("Video codec", "FAIL", "video stream hi nahi hai")
    else:
        vc = (vstreams[0].get("codec_name") or "").lower()
        if vc == REQ_VCODEC:
            add("Video codec", "PASS", f"{vc} (chahiye {REQ_VCODEC})")
        else:
            add("Video codec", "FAIL", f"{vc or 'unknown'} hai, chahiye {REQ_VCODEC}")

    # ---- 4. Audio codec + sample rate ----
    if not astreams:
        add("Audio codec", "FAIL", "audio stream hi nahi hai (awaaz gayab?)")
    else:
        a = astreams[0]
        ac = (a.get("codec_name") or "").lower()
        try:
            sr = int(a.get("sample_rate") or 0)
        except ValueError:
            sr = 0
        if ac == REQ_ACODEC and sr == REQ_SAMPLE_RATE:
            add("Audio codec", "PASS", f"{ac} {sr} Hz (chahiye {REQ_ACODEC} {REQ_SAMPLE_RATE} Hz)")
        else:
            add("Audio codec", "FAIL",
                f"{ac or 'unknown'} {sr} Hz hai, chahiye {REQ_ACODEC} {REQ_SAMPLE_RATE} Hz")

    # ---- 5. Duration ----
    dur_raw = fmt.get("duration") or (vstreams[0].get("duration") if vstreams else None)
    try:
        dur = float(dur_raw) if dur_raw is not None else None
    except (TypeError, ValueError):
        dur = None
    if dur is None:
        add("Duration", "UNKNOWN", "duration naap nahi hua")
    elif dur <= 0:
        add("Duration", "FAIL", f"{dur:.2f}s — video khaali hai")
    elif dur > MAX_DURATION_S:
        add("Duration", "FAIL", f"{dur:.1f}s hai, limit {MAX_DURATION_S:.0f}s")
    elif dur > WARN_DURATION_S:
        add("Duration", "PASS", f"{dur:.1f}s — WARNING: {WARN_DURATION_S:.0f}s se lamba hai, "
                                f"log beech me chhod sakte hain (domain map §13)")
    else:
        add("Duration", "PASS", f"{dur:.1f}s (limit {MAX_DURATION_S:.0f}s)")

    # ---- 6. Loudness (LUFS + true peak) ----
    if not astreams:
        add("Loudness", "FAIL", "audio nahi hai — loudness ka sawal hi nahi")
    else:
        lufs, tp, lerr = measure_loudness(path)
        if lufs is None or tp is None:
            add("Loudness", "UNKNOWN", lerr)
        else:
            ok_lufs = LUFS_MIN <= lufs <= LUFS_MAX
            ok_tp = tp <= TP_MAX
            detail = (f"naapa gaya: {lufs:.1f} LUFS, true peak {tp:.1f} dBTP "
                      f"(chahiye {LUFS_MIN}..{LUFS_MAX} LUFS, peak <= {TP_MAX} dBTP)")
            if ok_lufs and ok_tp:
                add("Loudness", "PASS", detail)
            else:
                add("Loudness", "FAIL", detail)

    # ---- 7. Captions (sidecar ya burned-declared) ----
    sidecar = find_sidecar(path, (".ass", ".srt"))
    if sidecar:
        add("Captions", "PASS",
            f"sidecar mili: {os.path.basename(sidecar)} "
            f"(timing/spelling watchdog aankh se bhi check karega)")
    elif args.captions_burned:
        add("Captions", "PASS",
            "builder ne --captions-burned kaha hai (captions video me ghule hue). "
            "Watchdog full-watch me aankh se verify karega — ye sirf ghoshna hai, saboot nahi.")
    else:
        add("Captions", "FAIL",
            "na .ass/.srt sidecar mili, na --captions-burned kaha gaya. "
            "Captions lazmi hain (domain map §12).")

    # ---- 8. Safe zone — script aankh nahi hai ----
    add("Safe zone", "MANUAL-CHECK-REQUIRED",
        "script ye dekh NAHI sakta. Watchdog poora video dekh kar check karega: "
        "text upar ~14%, neeche ~20-35%, kinare ~6% ke andar hai ya nahi (domain map §12).",
        critical=False)

    # ---- 9. Bitrate (F-09 fix) ----
    br_raw = fmt.get("bit_rate") or (vstreams[0].get("bit_rate") if vstreams else None)
    try:
        br_mbps = float(br_raw) / 1_000_000 if br_raw is not None else None
    except (TypeError, ValueError):
        br_mbps = None
    if br_mbps is None:
        add("Bitrate", "UNKNOWN", "ffprobe se bitrate nahi mila")
    elif BITRATE_MIN_MBPS <= br_mbps <= BITRATE_MAX_MBPS:
        add("Bitrate", "PASS", f"{br_mbps:.1f} Mbps (target band {BITRATE_MIN_MBPS:.0f}–{BITRATE_MAX_MBPS:.0f} Mbps)")
    else:
        add("Bitrate", "FAIL", f"{br_mbps:.1f} Mbps hai, target band {BITRATE_MIN_MBPS:.0f}–{BITRATE_MAX_MBPS:.0f} Mbps "
                               f"(neeche = Instagram par dhundla, upar = file bekaar badi)")

    # ---- 10. Run report / fallback (F-12 fix) ----
    rr_path = args.run_report
    if not rr_path:
        cand = os.path.join(os.path.dirname(os.path.abspath(path)), "run_report.json")
        rr_path = cand if os.path.isfile(cand) else None
    if not rr_path or not os.path.isfile(rr_path):
        add("Run report", "UNKNOWN",
            "run_report.json nahi mili — koi step fallback chala ya nahi, pata nahi (F-12). "
            "Bina run-report ke fallback chhup sakta hai.", critical=False)
    else:
        try:
            rr = json.loads(open(rr_path, encoding="utf-8").read())
            fb_steps = [s.get("step") for s in rr.get("steps", []) if s.get("status") == "FALLBACK"]
            if fb_steps:
                add("Run report", "FALLBACK",
                    f"FALLBACK CHALA in steps me: {', '.join(fb_steps)} — quality gir sakti hai, "
                    f"watchdog khaas taur par ye steps dekhe (F-12).", critical=False)
            else:
                add("Run report", "PASS", f"run_report.json mili, koi fallback nahi ({rr_path})")
        except Exception as e:
            add("Run report", "UNKNOWN", f"run_report.json padh nahi sakte: {e}", critical=False)

    # ---- 11. Licence log ----
    lic = find_licence_log(path)
    if lic and os.path.getsize(lic) > 0:
        add("Licence log", "PASS", f"mili: {os.path.basename(lic)} ({os.path.getsize(lic)} bytes). "
                                   f"Har asset ki entry watchdog alag se padhega (C4).")
    elif lic:
        add("Licence log", "FAIL", f"{os.path.basename(lic)} hai par khaali hai — entry lazmi hai (C4)")
    else:
        add("Licence log", "FAIL",
            "video ke saath licence_log.md/.json nahi hai. Har music/font/icon/SFX/LUT "
            "ka licence entry bina client delivery nahi (C4, sourcing plan §3).")

    return print_results(results)


def print_results(results):
    print()
    fails = 0
    fallbacks = []
    pending = []
    for name, status, detail, critical in results:
        tag = status
        print(f"{tag:<22} {name}: {detail}")
        if status == "FAIL":
            fails += 1
        elif status == "FALLBACK":
            fallbacks.append(name)
        elif status in ("UNKNOWN", "MANUAL-CHECK-REQUIRED"):
            pending.append(name)
    print("-" * 64)
    if fails:
        print(f"OVERALL: FAIL — {fails} check(s) fail. Critical fail = poora FAIL (B8). "
              f"Fix karke dobara chalao.")
        return 1
    if fallbacks:
        print("OVERALL: PASS-WITH-FALLBACK — naap pass hai LEKIN pipeline ka koi step "
              "fallback chala hai (F-12). Ye PASS nahi hai — founder ko saaf dikhega, "
              "watchdog fallback wale steps khaas taur par dekhe.")
        if pending:
            print("Baki checks: " + ", ".join(pending) + ".")
        print("Watchdog ka full-watch verdict aane tak delivery NAHI (D-014).")
        return 0
    if pending:
        print("OVERALL: PASS (automated naap) — LEKIN ye checks baki hain: "
              + ", ".join(pending) + ".")
        print("Watchdog ka full-watch verdict aane tak delivery NAHI. "
              "Script ka PASS = final PASS nahi (D-014).")
        return 0
    print("OVERALL: PASS (automated naap). Watchdog ka full-watch verdict phir bhi lazmi hai (D-014).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
