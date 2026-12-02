# deitAndCheat Claude editing flow — agent rules

Editing flow for **Diet & Cheat** videos (Egyptian nutrition and fitness coaching, dietncheat.com).
A teammate sends a video; this flow gets it edited on-brand in HyperFrames Studio.

## When the user says "start" (or ابدأ / ستارت / setup)

1. Read [`START.md`](START.md).
2. Run `bash setup.sh --check`, show the result, then ask before running `bash setup.sh`
   (it installs software with Homebrew / npx).
3. After **READY**, walk them through START.md section 3, one step at a time.

## When the user asks "what tools do you have?" / "how do I start?"

Answer from START.md section 2 and 3, plus a fresh `bash setup.sh --check`. Do not answer from memory.

## When the user pastes a TikTok or Instagram link

Use the `download-video` skill (`skills/download-video/SKILL.md`): it saves the video to `inbox/`.

## Rules

- Captions: only `brand-kit/captions.css` (Hacen Saudi Arabia XL, blue lead line + yellow→amber punch line).
  Shorts: 1 word per caption, 2 max. Long-form: longer phrase revealed word by word.
  No captions while a motion graphic or on-screen text is showing.
- After captions are done, run a review loop until a pass finds nothing: check every word against the
  transcript (spelling, timing, nothing missing), word count per caption, no caption over graphics,
  nothing off-frame or over the face (`hyperframes snapshot`). Fix, then review again.
- Logo: `dnc-logo-on-dark.svg` / `dnc-mark-on-dark.svg` (shield with orange heart). The plain white shield is the old logo.
- `brand-kit/frame.md` is the brand truth: exact hex and fonts, never approximate. Logos only from
  `brand-kit/logos/`; never redraw or generate them.
- Never invent numbers, prices, or health claims. Quote dietncheat.com only, and confirm prices first.
- Never publish, upload, post, or send anything without an explicit request for that exact action.
- Install only through `setup.sh`. Anything else: ask first.
- Raw videos go in `inbox/`, renders in `exports/YYYY-MM-DD-<slug>/`. Both are git-ignored.
- Reply in Egyptian Arabic unless the user writes in another language.

## Repo map

| Path | What |
| --- | --- |
| [`START.md`](START.md) | Tools, setup, how to start an edit |
| `skills/download-video/` | Skill: TikTok / Instagram link → `inbox/` (linked in `.claude/skills` and `.agents/skills`) |
| `setup.sh` | Check + install tools (`--check` = report only) |
| [`brand-kit/`](brand-kit/README.md) | HyperFrames brand kit: `frame.md`, logos, fonts, PDF guide, references, load steps |
| `inbox/`, `exports/` | Local only (created by `setup.sh`) |
