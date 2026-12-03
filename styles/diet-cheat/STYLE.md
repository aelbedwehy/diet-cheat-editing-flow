# Style: Diet & Cheat

Brand videos for **Diet & Cheat** (Egyptian nutrition and fitness coaching, dietncheat.com).
Tokens: [`frame.md`](frame.md) (brand truth: exact hex and fonts, never approximate).
Loading the brand kit into the HyperFrames desktop app: [`README.md`](README.md).

## Rules

- Captions: only [`captions.css`](captions.css) (Hacen Saudi Arabia XL, blue lead line + yellow→amber punch line).
  Shorts: 1 word per caption, 2 max. Long-form: longer phrase revealed word by word.
  No captions while a motion graphic or on-screen text is showing.
- Logo: `logos/dnc-logo-on-dark.svg` / `logos/dnc-mark-on-dark.svg` (shield with orange heart).
  The plain white shield is the old logo. Logos only from `logos/`; never redraw or generate them.
- Quote dietncheat.com only for numbers or claims, and confirm prices first.

## QA checklist

- [ ] Every caption uses `captions.css` unchanged; word count per caption within the pacing rule.
- [ ] No caption while a graphic or on-screen text shows.
- [ ] Colors and fonts exactly as `frame.md`; logo from `logos/` only.
- [ ] Words match the transcript; nothing off-frame or over the face (`hyperframes snapshot`).

## Prompt for the HyperFrames agent

```text
Edit this video in the "Diet & Cheat" style. frame.md is the single source of brand truth: read it and
STYLE.md first and obey them exactly. Captions only with assets/captions.css. When done, run the QA
checklist in STYLE.md, report every line as PASS/FAIL with evidence, fix every FAIL and run it again.
```
