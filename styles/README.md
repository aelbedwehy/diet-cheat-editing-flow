# Edit styles

One folder per style. The agent reads `STYLE.md` + `frame.md` before every edit in that style.

| Style | Folder | Formats |
| --- | --- | --- |
| Diet & Cheat | [`diet-cheat/`](diet-cheat/STYLE.md) | brand videos, short + long-form |
| Adham personal | [`adham-personal/`](adham-personal/STYLE.md) | layout picked per segment from the footage (single frame on the speaker; split only when two people trade turns); optional titles, keyword cut-aways, CRT frame |
| Shady Tarek | [`shady-tarek/`](shady-tarek/STYLE.md) | short clips from a long talk; mood hush or coach picked from the words; 12 motion presets in `presets/` (add with `presets/add.sh`) |

## Start a project in a style

```bash
bash styles/use.sh <style> <project-dir> [video ...]
```

Creates the HyperFrames project if needed and copies in: `frame.md`, `STYLE.md`, the style's `*.css`
→ `assets/`, `fonts/` → `assets/fonts/`, reference frames → `reference/`, and the videos → `assets/`.
Then open it in the HyperFrames desktop app and paste the prompt from the style's `STYLE.md`.

## What a style folder holds

| File | Must have |
| --- | --- |
| `STYLE.md` | Formats, caption pacing + placement, titles, transitions, grade, music, the prompt for the HyperFrames agent, a QA checklist with checkable lines, "measured vs guessed" |
| `frame.md` | Tokens only (canvas, colours, fonts, look and loudness numbers) in YAML frontmatter |
| `*.css` | Ready classes for every text element the style uses |
| `fonts/` | Font files + their licences |
| `reference/` | Key frames + `SOURCES.md` with the reference links |

## Add a style

1. Download the reference reels (`skills/download-video`), then measure them: `hyperframes measure cuts|look|events`,
   `hyperframes audio`, 1 fps contact sheets, pixel colours, text boxes.
2. Copy `adham-personal/` as the template, replace every number with the new measurements.
3. Check the CSS by rendering it over the original frames (overlay) until the text boxes line up.
4. Add the style to the tables here and in `AGENTS.md`.
