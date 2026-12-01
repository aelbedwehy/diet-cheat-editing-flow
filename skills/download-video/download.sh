#!/usr/bin/env bash
# Download TikTok / Instagram videos from a link into inbox/ (best quality MP4, no TikTok watermark when available).
# Usage: bash skills/download-video/download.sh [--cookies <browser>] <url> [url ...]
#   --cookies chrome|safari|firefox  use your logged-in browser session (private or login-walled posts)
set -uo pipefail
cd "$(dirname "$0")/../.."                        # repo root
COOKIES=()
[ "${1:-}" = "--cookies" ] && { COOKIES=(--cookies-from-browser "${2:?browser name}"); shift 2; }
[ $# -gt 0 ] || { echo "usage: $0 [--cookies <browser>] <tiktok-or-instagram-url> ..."; exit 2; }
command -v yt-dlp >/dev/null || { echo "yt-dlp missing: run bash setup.sh"; exit 1; }
mkdir -p inbox
day="$(date +%F)"; fail=0
for url in "$@"; do
  case "$url" in
    https://*tiktok.com/*)    site=tiktok ;;
    https://*instagram.com/*) site=instagram ;;
    *) echo "✗ not a TikTok/Instagram https link: $url"; fail=1; continue ;;
  esac
  if yt-dlp ${COOKIES[@]+"${COOKIES[@]}"} --no-playlist --restrict-filenames \
       -S 'res,vcodec:h264,acodec:aac' --merge-output-format mp4 \
       -o "inbox/${day}-${site}-%(uploader|uploader_id|NA)s-%(id)s.%(ext)s" \
       --print after_move:filepath "$url"; then :
  else
    fail=1; echo "✗ failed: $url"
    [ ${#COOKIES[@]} -eq 0 ] && echo "  private or login-walled? retry with: --cookies chrome"
  fi
done
exit $fail
