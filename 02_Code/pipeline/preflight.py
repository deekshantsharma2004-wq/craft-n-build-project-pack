#!/usr/bin/env python3
"""preflight.py — pipeline shuru hone se pehle version check (F-03 fix).

requirements-lock.txt (pip freeze) se critical packages ke exact versions
padho aur installed versions se milao. Mismatch = RUK JAO, saaf error do.
Chup-chaap fallback chalana mana hai (F-12).

Usage: preflight.py [--lockfile path]
Exit: 0 = sab match, 1 = mismatch/missing (pipeline nahi chalegi).
"""
import sys
from importlib import metadata
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Package name (pip) -> importlib.metadata name (aam taur par same)
CRITICAL = ["av", "faster-whisper", "scenedetect", "librosa", "rembg",
            "auto-editor", "ffmpeg-normalize", "ctranslate2", "onnxruntime"]


def read_lock(path: Path):
    locked = {}
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "==" not in line:
            continue
        name, ver = line.split("==", 1)
        locked[name.strip().lower()] = ver.strip()
    return locked


def main():
    lock_path = HERE / "requirements-lock.txt"
    if "--lockfile" in sys.argv:
        lock_path = Path(sys.argv[sys.argv.index("--lockfile") + 1])
    if not lock_path.exists():
        print(f"[preflight] FAIL — lockfile nahi mili: {lock_path}", file=sys.stderr)
        sys.exit(1)
    locked = read_lock(lock_path)
    print(f"[preflight] lockfile: {lock_path} ({len(locked)} packages)")
    bad = []
    for pkg in CRITICAL:
        want = locked.get(pkg.lower())
        try:
            got = metadata.version(pkg)
        except metadata.PackageNotFoundError:
            got = None
        if want is None:
            print(f"[preflight] WARN {pkg}: lockfile me nahi hai (installed={got})")
            continue
        if got is None:
            bad.append(f"{pkg}: installed NAHI hai (chahiye {want})")
            print(f"[preflight] FAIL {pkg}: installed nahi hai, chahiye {want}")
        elif got != want:
            bad.append(f"{pkg}: installed {got}, chahiye {want}")
            print(f"[preflight] FAIL {pkg}: installed {got}, chahiye {want}")
        else:
            print(f"[preflight] OK   {pkg}=={got}")
    if bad:
        print("[preflight] RUKO — version mismatch hai. Pipeline nahi chalegi. "
              "Fix: venv me `pip install -r requirements-lock.txt` chalao.", file=sys.stderr)
        for b in bad:
            print(f"  - {b}", file=sys.stderr)
        sys.exit(1)
    print("[preflight] PASS — saare critical versions lockfile se match karte hain.")


if __name__ == "__main__":
    main()
