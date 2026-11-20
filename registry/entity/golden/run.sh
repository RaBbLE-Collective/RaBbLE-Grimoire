#!/usr/bin/env bash
# Usage: run.sh [--surface pocket|web] [diff.py args]
#   pocket (default): set head_on. Device frames vs the web rig at elevation 0 (ruling 27). expected.json.
#   web:              set tilt17. Web-only surfaces at elevation 17, baseline guard only (baselines/web-tilt17).
# Exit non-zero on any fixture off expectation.
set -euo pipefail
cd "$(dirname "$0")"
SURF=pocket
if [ "${1:-}" = "--surface" ]; then SURF="$2"; shift 2; fi
[ -d .venv ] || { uv venv .venv -q && uv pip install -q pillow numpy playwright; .venv/bin/python -m playwright install chromium; }
case "$SURF" in
  pocket) ./capture_device.sh out/device >/dev/null
          .venv/bin/python -I capture_web.py --elevation 0 --out out/web >/dev/null
          .venv/bin/python -I diff.py --set head_on "$@" ;;
  web)    .venv/bin/python -I capture_web.py --elevation 17 --out out/web17 >/dev/null
          .venv/bin/python -I diff.py --set tilt17 --web out/web17 --out out/report17 "$@" ;;
  *) echo "surface must be pocket or web" >&2; exit 2 ;;
esac
