#!/usr/bin/env bash
# Get a Mac ready for the Diet & Cheat HyperFrames editing flow.
# Checks every tool; installs what is missing (Homebrew / npx / uv only).
#
#   bash setup.sh                  check + install the core tools
#   bash setup.sh --check          report only, change nothing
#   extra (optional, large): --with-tts (Kokoro voice) · --with-music (MusicGen, ~1 GB torch)
#                            --with-parakeet (English-only fast transcription model)
#
# Exit 0 = READY, 1 = a required tool is still missing.
set -uo pipefail

CHECK_ONLY=0; WITH_TTS=0; WITH_MUSIC=0; WITH_PARAKEET=0
for a in "$@"; do case "$a" in
  --check) CHECK_ONLY=1 ;; --with-tts) WITH_TTS=1 ;; --with-music) WITH_TTS=1; WITH_MUSIC=1 ;;
  --with-parakeet) WITH_PARAKEET=1 ;; *) echo "unknown option: $a"; exit 2 ;; esac; done

HF_VERSION="0.10.6"   # pin to the version HyperFrames Studio ships; bump when the app updates
APP_CLI="$HOME/Library/Application Support/HyperFrames/agent-cli/bin/hyperframes"
PY_VENV="$HOME/.hyperframes/py"
HERE="$(cd "$(dirname "$0")" && pwd)"
missing=0

[ "$(uname)" = Darwin ] || { echo "This flow supports macOS only."; exit 1; }

ok()  { printf '  \033[32m✓\033[0m %-24s %s\n' "$1" "$2"; }
bad() { printf '  \033[31m✗\033[0m %-24s %s\n' "$1" "$2"; }
# hf: the HyperFrames CLI — app copy if present, else npx (skills/models always via npx: the app copy refuses them)
hf()    { if [ -x "$APP_CLI" ]; then "$APP_CLI" "$@"; else npx -y "hyperframes@$HF_VERSION" "$@"; fi; }
hfnpx() { npx -y "hyperframes@$HF_VERSION" "$@"; }

need() { # need <label> <check-cmd> <install-cmd> <required 1|0>
  local out
  if out="$(eval "$2" 2>/dev/null)"; then ok "$1" "$(printf '%s' "$out" | head -1)"; return; fi
  if [ $CHECK_ONLY = 1 ]; then bad "$1" "missing → setup would run: $3"; [ "$4" = 1 ] && missing=1; return; fi
  echo "  … installing $1"
  if eval "$3" && out="$(eval "$2" 2>/dev/null)"; then ok "$1" "installed"; return; fi
  bad "$1" "still missing"; [ "$4" = 1 ] && missing=1
}

echo "Diet & Cheat editing flow — setup ($([ $CHECK_ONLY = 1 ] && echo check only || echo check + install))"

echo "Base"
need "Homebrew"      "brew --version"   "echo 'Install Homebrew first: https://brew.sh' >&2; false" 1
need "Node.js"       "node -v"          "brew install node" 1
need "Google Chrome" "test -x '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' && echo present" \
                     "echo 'Install Chrome: https://www.google.com/chrome/' >&2; false" 1

echo "HyperFrames"
need "HyperFrames Studio" "test -d /Applications/HyperFrames.app && echo present" \
                     "echo 'Download HyperFrames Studio: https://hyperframes.heygen.com' >&2; false" 1
need "hyperframes CLI" "hf --version" "true" 1
need "HyperFrames skills" "ls -d ~/.claude/skills/hyperframes ~/.agents/skills/hyperframes ~/.codex/skills/hyperframes 2>/dev/null | head -1" \
                     "SKILLS_CLONE_TIMEOUT_MS=900000 hfnpx skills -y -g </dev/null" 0

echo "Media"
need "FFmpeg + FFprobe" "ffmpeg -version && ffprobe -version" "brew install ffmpeg" 1
need "yt-dlp"        "yt-dlp --version" "brew install yt-dlp" 1

echo "Transcription"
need "whisper-cpp"   "command -v whisper-cli" "brew install whisper-cpp" 1
if [ $WITH_PARAKEET = 1 ]; then
  need "Parakeet (English)" "hfnpx models list 2>&1 | grep parakeet | grep -v 'not installed'" "hfnpx models install parakeet" 0
fi

if [ $WITH_TTS = 1 ]; then
  echo "Optional voice / music"
  need "uv"          "uv --version" "brew install uv" 0
  need "Python venv" "'$PY_VENV/bin/python' --version" "uv venv '$PY_VENV' --python 3.12" 0
  need "Kokoro TTS"  "'$PY_VENV/bin/python' -c 'import kokoro_onnx, soundfile; print(\"ok\")'" \
                     "VIRTUAL_ENV='$PY_VENV' uv pip install kokoro-onnx soundfile" 0
  [ $WITH_MUSIC = 1 ] && need "MusicGen deps" "'$PY_VENV/bin/python' -c 'import torch, transformers; print(torch.__version__)'" \
                     "VIRTUAL_ENV='$PY_VENV' uv pip install transformers torch numpy soundfile" 0
  echo "  → before using TTS/music: export HYPERFRAMES_PYTHON=\"$PY_VENV/bin/python\""
fi

echo "Project"
need "Brand kit"     "test -f '$HERE/styles/diet-cheat/frame.md' && echo styles/diet-cheat/frame.md" "false" 1
[ $CHECK_ONLY = 1 ] || mkdir -p "$HERE/inbox" "$HERE/exports"

echo
if [ $missing = 0 ]; then echo "READY — next: START.md section 3"; else echo "NOT READY — fix the ✗ lines above, then run again"; fi
exit $missing
