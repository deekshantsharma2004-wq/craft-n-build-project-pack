#!/usr/bin/env bash
# rebuild_venv.sh — venv toot jaye to ek command se wapas banao (F-10 fix).
# Istemaal: bash pipeline/rebuild_venv.sh
# Ye script requirements-lock.txt ke EXACT versions install karegi,
# phir preflight chalakar verify karegi. Koi naya version nahi ghusega.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname "$HERE")"
VENV="${RM_VENV:-$ROOT/venv}"  # RM_VENV sirf test ke liye (fresh venv prove karna)

echo "[rebuild] venv: $VENV"
if [ ! -x "$VENV/bin/python" ]; then
  echo "[rebuild] venv nahi hai — naya bana raha hoon (python3 -m venv)"
  python3 -m venv "$VENV"
fi
"$VENV/bin/pip" install --upgrade pip -q
echo "[rebuild] lockfile se install: $HERE/requirements-lock.txt"
"$VENV/bin/pip" install -r "$HERE/requirements-lock.txt"
echo "[rebuild] preflight verify:"
"$VENV/bin/python" "$HERE/preflight.py"
echo "[rebuild] smoke test (qa_check --help):"
"$VENV/bin/python" "$HERE/qa_check.py" --help >/dev/null && echo "[rebuild] qa_check chalta hai ✓"
echo "[rebuild] DONE — venv taiyaar hai."
