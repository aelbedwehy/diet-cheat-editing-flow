# START — Diet & Cheat video editing flow

This file owns: **which tools the flow uses, how to get a Mac ready, and how to start an edit.**
Editing itself happens in **HyperFrames Studio**. The AI agent in this repo (Claude Code or Codex)
gets the machine ready, transcribes, downloads references, and drives the `hyperframes` CLI.

## 1. Get ready

Requirements: a Mac, [Homebrew](https://brew.sh), Google Chrome, and
[HyperFrames Studio](https://hyperframes.heygen.com) (signed in, so brand kits work).

```bash
bash setup.sh --check   # report only, changes nothing
bash setup.sh           # installs whatever is missing, ends with READY or NOT READY
```

Optional extras (large, only if needed): `--with-tts` (Kokoro local voice), `--with-music`
(MusicGen, ~1 GB), `--with-parakeet` (fast English-only transcription).

## 2. Tools

| Tool | Use in this flow | Installed by |
| --- | --- | --- |
| HyperFrames Studio | Main editor: timeline, agent, brand kit, render | you (download) |
| `hyperframes` CLI | `transcribe`, `preview`, `render`, `check`, `snapshot`, `capture`, `measure`, `beats`, `normalize-audio`, `remove-background`. `setup.sh` uses the copy inside the app, or `npx hyperframes` | comes with the app |
| HyperFrames skills | Teach Claude Code / Codex to write HyperFrames compositions | `setup.sh` |
| FFmpeg / FFprobe | Cut, convert, extract audio, read video info | `setup.sh` |
| yt-dlp | Download reference videos (YouTube, Instagram, TikTok) | `setup.sh` |
| Skill `download-video` | Paste a TikTok / Instagram link → MP4 in `inbox/` (`bash skills/download-video/download.sh <url>`) | this repo |
| whisper-cpp | Local transcription; Arabic needs `-l ar -m large-v3` (or `medium`) | `setup.sh` |
| HeyGen speech engine | Best for Egyptian Arabic, speaker labels; uses the HyperFrames plan | in the app / `--engine heygen` |
| Brand kit | Diet & Cheat colors, fonts, logos, rules; `brand-kit/frame.md` = brand truth | this repo |
| Kokoro / MusicGen / Parakeet | Optional local voice, music, English transcription | `setup.sh --with-…` |

Not set up: YouTube **upload** (no API credentials), cloud render (`hyperframes cloud`, billed), Docker.

## 3. Start an edit

1. `bash setup.sh` → **READY**.
2. Raw video → `inbox/`, or paste a TikTok / Instagram link and the `download-video` skill saves it there.
3. Transcribe: `hyperframes transcribe inbox/<file> -l ar -m large-v3 --to srt`
   (or `--engine heygen` for the best Egyptian Arabic).
4. Brand kit, once per HyperFrames workspace: follow [`brand-kit/README.md`](brand-kit/README.md)
   (or drop `brand-kit/` into a HyperFrames chat with [`brand-kit/FRAMEY-PROMPT.md`](brand-kit/FRAMEY-PROMPT.md)).
5. HyperFrames Studio → new project → **Brand kit for this project → Diet & Cheat** → add the video
   and `brand-kit/frame.md`, and tell the agent: *"frame.md is the single source of brand truth —
   read it first and obey it exactly."*
6. Edit in the app. Check from the terminal: `hyperframes check`, `hyperframes snapshot`.
7. Render → `exports/YYYY-MM-DD-<slug>/`.

`inbox/` and `exports/` stay on your machine (git-ignored). Never publish or upload anything
without an explicit request.
