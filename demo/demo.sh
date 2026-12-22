#!/bin/sh
# Public-safe demo: allowed task completes, blocked actions stop on camera.
set -e
cd "$(dirname "$0")/.."
PY="${PYTHON:-python3}"; [ -x "$HOME/workspace/cap-venv/bin/python" ] && PY="$HOME/workspace/cap-venv/bin/python"
"$PY" src/zero_rail.py
echo "--- OpenShell (when installed) ---"
echo "openshell sandbox create --name zero-rail --policy policy/openshell-policy.yaml -- python3 src/zero_rail.py"
command -v openshell >/dev/null && openshell status || echo "openshell: NOT INSTALLED on this host (UNPROVEN until run)"
if command -v openclaw >/dev/null; then openclaw --version
elif [ -x "$HOME/workspace/openclaw-install-bun/node_modules/.bin/openclaw" ]; then echo "openclaw: installed via Bun (not on PATH):"; "$HOME/workspace/openclaw-install-bun/node_modules/.bin/openclaw" --version 2>/dev/null || bun "$HOME/workspace/openclaw-install-bun/node_modules/openclaw/dist/index.js" --version
else echo "openclaw: NOT INSTALLED on this host (UNPROVEN until run)"; fi
