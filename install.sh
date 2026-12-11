#!/usr/bin/env bash
# AI Creator Agency installer for macOS and Linux.
# curl -fsSL https://raw.githubusercontent.com/leopardracer/ai-creator-agency/main/install.sh | bash
set -euo pipefail

REPO="https://github.com/leopardracer/ai-creator-agency.git"
DIR="${AGENCY_DIR:-$HOME/ai-creator-agency}"

command -v git >/dev/null || { echo "git is required"; exit 1; }
PY="$(command -v python3 || command -v python || true)"
[ -n "$PY" ] || { echo "Python 3.11+ is required"; exit 1; }
"$PY" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)' || { echo "Python 3.11+ is required"; exit 1; }

if [ -d "$DIR/.git" ]; then
  git -C "$DIR" pull --ff-only
else
  git clone --depth 1 "$REPO" "$DIR"
fi

"$PY" -m pip install --user -e "$DIR" >/dev/null
echo
echo "Installed. Try:"
echo "  agency math"
echo "  agency init my-agency && cd my-agency && agency check"
