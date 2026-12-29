#!/usr/bin/env bash
# Local preview of the Medical Bacteriology Portal (static site, no backend).
# The old python/server.py no longer exists in this tree (audit §9.5/§10).
set -euo pipefail
PORT="${1:-8000}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$(dirname "$SCRIPT_DIR")"
echo "Serving Medical Bacteriology Portal on http://127.0.0.1:${PORT} ..."
python3 -m http.server "$PORT"
