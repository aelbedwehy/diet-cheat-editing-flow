# Diet & Cheat — HyperFrames brand kit

Built 2026-12-02 from the live site (dietncheat.com, EN + `/ar`, measured colors/fonts) and the
approved Diet & Cheat carousel identity (`DESIGN.md` in the diet-cheat-carousel-workflow repo). Single source of truth: `frame.md`.

| Path | What |
| --- | --- |
| `frame.md` | HyperFrames design spec: exact hex + fonts (frontmatter) and do/don't (prose) |
| `brand-guide.pdf` | 3-page guide to attach under **Rules → brand guide PDF**; page 3 tells the editing agent what to read first, the caption rules and the review loop |
| `logos/` | Official site logos: `dnc-logo-on-dark.svg` + `dnc-logo-on-light.svg` (and 2400 px transparent PNG renders), `dnc-app-icon-512.png` (site icon); `dnc-mark-on-dark.svg` / `dnc-mark-on-light.svg` / `dnc-mark-on-dark-1080.png` (shield mark only) |
| `FRAMEY-PROMPT.md` | Paste into the HyperFrames agent to build the whole kit from this folder |
| `fonts/` | **Hacen Saudi Arabia XL (primary captions)**, Bricolage Grotesque, Inter, DM Mono, Alexandria, Cairo (all SIL OFL, licences included) |
| `reference/` | Site screenshot + 5 approved carousel style frames |
| `captions.css` | Ready primary caption style (blue lead line + yellow→amber punch line); `caption-sample.html` shows it next to the reference |
| `brand-guide.html` | Source of the PDF (rebuild command below) |

## Load it into HyperFrames Studio

Brand kits need sign-in, and only a workspace owner/admin can change them.

1. **Brand kits → New brand kit** → type `dietncheat.com` → **Scan my site**. This pulls colors, fonts,
   logos, screenshots.
2. Open the kit → **Edit**, then fix it to match this folder:
   - **Colors** (role → hex): Main `#062C4A` · Secondary `#FFB521` · Accent `#01E4FC` ·
     Text `#FFFFFF` · Background `#151109` · Neutral `#FFFAF0`. Delete anything else the scan added.
   - **Logos:** Main logo = `logos/dnc-logo-on-dark.svg`; add `dnc-logo-on-light.svg` and the shield
     mark `dnc-mark-on-dark.svg` (symbol).
   - **Text styles / fonts:** upload all `.ttf` from `fonts/`. **Caption = Hacen Saudi Arabia XL** (primary on-video text), Headline = Bricolage Grotesque 800,
     body = Inter 400, label = DM Mono 500; Arabic headline = Alexandria 700, Arabic body = Cairo 400.
   - **Files:** drop the images in `reference/`.
   - **Rules:** paste the block below, and attach `brand-guide.pdf`.
   - **Done.** (A later site scan keeps what you added.)
3. In each project: **Brand kit for this project → Diet & Cheat**. Also drop `frame.md` into the
   project and tell the agent: *"`frame.md` is the single source of brand truth — read it first and obey it exactly."*

Alternative to step 1: project brand-kit menu → **New kit from your own files** → select this whole folder.

### Rules (paste)

```text
Diet & Cheat (دايت اند شيت): Egyptian online nutrition + fitness coaching. Loud, sporty, confident.
Dark grounds (navy #062C4A or night #151109). Headlines bold UPPERCASE, alternating amber #FFB521 and cyan #01E4FC by line or word, ending with a colored period.
Signature shape: sharp amber diagonal zig-zag across navy. Angular, never rounded blobs.
One CTA per frame: amber or cyan block, navy bold uppercase text.
Eyebrow labels: DM Mono, amber, uppercase, letter-spaced.
On-video captions (primary): Hacen Saudi Arabia XL, two centered lines: small sky-blue lead line (#82C2E4 to #4D98C3) over a big yellow-to-amber punch line (#F7E960 to #EEAE3E), hairline #051217 outline + soft dark glow. Match reference/caption-style-reference.png. Shorts: 1 word per caption, 2 max. Long-form: longer phrase revealed word by word. No captions over motion graphics or on-screen text.
Arabic: Alexandria bold headlines, Cairo body, RTL, Egyptian Arabic coach voice.
Logo only from the kit files; never redraw or recolor. Logo orange #F58A29 stays inside the logo.
Shield mark (with orange heart) small in the top-right corner. The plain white shield is the old logo: never use it.
Never invent numbers or claims; only quote the site (e.g. "40,000+ active clients"). Confirm prices before use. No miracle promises.
```

## Rebuild the PDF

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer \
  --print-to-pdf=brand-guide.pdf brand-guide.html
```

## Open questions (for Abdullah / client)

- Hacen Saudi Arabia (caption font) licence not verified; it is the font in the supplied reference. Confirm before public/commercial use.
- Official brand guide or font licences from Diet & Cheat? The fonts here are what the live site loads.
- Video references you will send: they may move the default from the site look to the social (HUD) variant.
