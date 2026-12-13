#!/usr/bin/env bash
# One-time setup in a fresh cloud container. Safe to run again.
set -euo pipefail
cd "$(dirname "$0")/.."
(cd preview && npm ci --silent)
python3 -c "import numpy, PIL" 2>/dev/null || pip install -q numpy pillow
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
node -e "require('playwright')" 2>/dev/null || { echo "Playwright missing (should be pre-installed)"; exit 1; }
git config user.name  >/dev/null || git config user.name  "Shorts Bot"
git config user.email >/dev/null || git config user.email "shorts-bot@users.noreply.github.com"
echo "setup OK"
