#!/usr/bin/env bash
# Put a style into a HyperFrames project so the editing agent (desktop app or CLI) sees it.
# Usage: bash styles/use.sh <style> <project-dir> [video ...]
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
style="${1:-}"; dir="${2:-}"
[ -n "$style" ] && [ -n "$dir" ] || { echo "usage: $0 <style> <project-dir> [video ...]"; ls -d "$HERE"/*/ | xargs -n1 basename | sed 's/^/  style: /'; exit 2; }
src="$HERE/$style"
[ -f "$src/STYLE.md" ] && [ -f "$src/frame.md" ] || { echo "✗ unknown style: $style (no $src/STYLE.md)"; exit 1; }
shift 2

if [ ! -f "$dir/index.html" ]; then
  APP_CLI="$HOME/Library/Application Support/HyperFrames/agent-cli/bin/hyperframes"
  if [ -x "$APP_CLI" ]; then "$APP_CLI" init "$dir" --skip-skills >/dev/null; else npx -y hyperframes init "$dir" --skip-skills >/dev/null; fi
fi

mkdir -p "$dir/assets/fonts" "$dir/reference"
cp "$src/STYLE.md" "$src/frame.md" "$dir/"
for f in "$src"/*.css; do [ -e "$f" ] && cp "$f" "$dir/assets/"; done
[ -d "$src/fonts" ] && find "$src/fonts" -maxdepth 1 -type f \( -name "*.ttf" -o -name "*.otf" -o -name "*.txt" \) -exec cp {} "$dir/assets/fonts/" \;
[ -x "$src/fonts/local.sh" ] && "$src/fonts/local.sh" "$dir"   # fonts that cannot live in git
[ -d "$src/reference" ] && cp "$src"/reference/* "$dir/reference/"
if [ -d "$src/template" ]; then   # approved baseline edit: parts to reuse, plus local sound effects
  mkdir -p "$dir/reference/template" && cp -R "$src"/template/compositions "$src"/template/*.html "$src"/template/*.py "$src"/template/*.jpg "$dir/reference/template/" 2>/dev/null || true
  [ -d "$src/template/sfx" ] && cp "$src"/template/sfx/* "$dir/assets/"
fi
[ -d "$src/presets" ] && mkdir -p "$dir/presets" && cp "$src"/presets/* "$dir/presets/"   # motion presets + add.sh
for v in "$@"; do cp "$v" "$dir/assets/"; done

echo "✓ $style → $dir"
echo "  next: open it in the HyperFrames desktop app and paste the prompt from STYLE.md (\"Prompt for the HyperFrames agent\")."
