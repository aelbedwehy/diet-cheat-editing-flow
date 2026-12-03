# Editing flow (HyperFrames) — agent rules

One repo, several **edit styles**. A teammate sends a video; this flow edits it in HyperFrames
in the style they pick. Each style is a folder in [`styles/`](styles/README.md).

| Style | Folder | For |
| --- | --- | --- |
| Diet & Cheat | [`styles/diet-cheat/`](styles/diet-cheat/STYLE.md) | Diet & Cheat brand videos (dietncheat.com) |
| Adham personal | [`styles/adham-personal/`](styles/adham-personal/STYLE.md) | Adham's personal vlog / podcast clips (Adham_Vlogcast look) |
| Shady Tarek | [`styles/shady-tarek/`](styles/shady-tarek/STYLE.md) | Short clips cut from a long talk, Shady_Tarek look: hush (reflective) or coach (teaching) mood + 12 motion presets |

## Pick the style first (every edit)

1. The user names a style ("adham personal", "دايت اند شيت", "ستايل أدهم") → use it.
   No style named → ask: `أي ستايل؟ diet-cheat ولا adham-personal ولا shady-tarek؟`. Never guess, never mix two styles.
2. Read `styles/<style>/STYLE.md` and `styles/<style>/frame.md` **completely** before touching the edit.
   STYLE.md is the law for that video: its numbers are exact, its "Don't" list is binding.
3. Set up the HyperFrames project with `bash styles/use.sh <style> <project-dir>`: it copies
   `frame.md`, `STYLE.md`, the style's CSS and fonts into the project so the HyperFrames agent sees them.
4. Before saying "done", run the style's **QA checklist** (end of its STYLE.md) and report each line
   as pass/fail with evidence (`hyperframes check`, `hyperframes snapshot`). Fix, then run it again
   until a pass finds nothing.

## When the user says "start" (or ابدأ / ستارت / setup)

1. Read [`START.md`](START.md).
2. Run `bash setup.sh --check`, show the result, then ask before running `bash setup.sh`
   (it installs software with Homebrew / npx).
3. After **READY**, walk them through START.md section 3, one step at a time.

## When the user asks "what tools do you have?" / "how do I start?"

Answer from START.md section 2 and 3, plus a fresh `bash setup.sh --check`. Do not answer from memory.

## When the user pastes a TikTok or Instagram link

Use the `download-video` skill (`skills/download-video/SKILL.md`): it saves the video to `inbox/`.
Links given as **style references** go to the style's `reference/` notes after analysis, not into an edit.

## Rules for every style

- Captions are checked word by word against the transcript (spelling, timing, nothing missing),
  nothing off-frame or over a face (`hyperframes snapshot`). Review loop until a pass finds nothing.
- Never invent numbers, prices, or health claims.
- Never publish, upload, post, or send anything without an explicit request for that exact action.
- Install only through `setup.sh`. Anything else: ask first.
- Raw videos go in `inbox/`, renders in `exports/YYYY-MM-DD-<slug>/`. Both are git-ignored.
- Reply in Egyptian Arabic unless the user writes in another language.

## Add a new style

Follow [`styles/README.md`](styles/README.md) → "Add a style". Then add its row to the table above.

## Repo map

| Path | What |
| --- | --- |
| [`START.md`](START.md) | Tools, setup, how to start an edit |
| [`styles/`](styles/README.md) | One folder per edit style (`STYLE.md` rules, `frame.md` tokens, CSS, fonts, references) + `use.sh` |
| `skills/download-video/` | Skill: TikTok / Instagram link → `inbox/` (linked in `.claude/skills` and `.agents/skills`) |
| `setup.sh` | Check + install tools (`--check` = report only) |
| `inbox/`, `exports/` | Local only (created by `setup.sh`) |
