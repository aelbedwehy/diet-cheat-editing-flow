#!/usr/bin/env bash
# Put the style's main face into a project: <project>/assets/fonts/ap-arabic-bold.ttf
# Prefers a licensed Simplified Arabic Bold you dropped in fonts/local/ (git-ignored);
# else macOS Arial Bold (same Arabic design, licensed with the Mac, kept out of git).
set -euo pipefail
dest="$1/assets/fonts/ap-arabic-bold.ttf"; here="$(cd "$(dirname "$0")" && pwd)"
for f in "$here"/local/[Ss]impbdo.ttf "$here"/local/SimplifiedArabic*Bold*.ttf "/System/Library/Fonts/Supplemental/Arial Bold.ttf"; do
  if [ -f "$f" ]; then cp "$f" "$dest"; echo "  font: $(basename "$f") → assets/fonts/ap-arabic-bold.ttf"; exit 0; fi
done
echo "✗ no Arabic bold face found: put simpbdo.ttf (Simplified Arabic Bold) in styles/adham-personal/fonts/local/"; exit 1
