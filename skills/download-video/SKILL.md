---
name: download-video
description: Download a TikTok or Instagram video (reel, post, story link) into inbox/ from just its link. Use when the user pastes a tiktok.com / vm.tiktok.com / instagram.com link or says "نزّل الفيديو ده", "حمّل", "download this video".
---

# Download a TikTok / Instagram video

1. Take every TikTok / Instagram link from the message.
2. From the repo root run:
   ```bash
   bash skills/download-video/download.sh <url> [url ...]
   ```
3. Report the saved path(s) it prints (`inbox/YYYY-MM-DD-<site>-<account>-<id>.mp4`).
4. If it fails with a login / private / "rate-limit" error, ask the user which browser they are
   logged in with, then retry: `bash skills/download-video/download.sh --cookies chrome <url>`.
   Never ask for passwords; cookies are read from the browser locally.

Notes
- Best quality MP4. TikTok: the no-watermark stream when the platform offers it.
- Needs `yt-dlp` + `ffmpeg` (`bash setup.sh`). If downloads start failing on all links, run
  `brew upgrade yt-dlp` (sites change often).
- Use downloads only as edit material or reference the team has the right to use. Do not re-post
  other people's videos.
