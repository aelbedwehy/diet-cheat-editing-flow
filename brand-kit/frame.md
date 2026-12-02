---
brand: Diet & Cheat
name_ar: دايت اند شيت
site: https://dietncheat.com
sourced: 2026-12-02  # colors/fonts measured from the live site (EN + /ar) and the approved carousel identity
colors:
  main: "#062C4A"        # Navy — hero background, primary blocks
  secondary: "#FFB521"   # Amber — headline words, CTA buttons, highlights
  accent: "#01E4FC"      # Cyan — alternate headline words, buttons, punctuation
  text: "#FFFFFF"        # text on dark grounds
  background: "#151109"  # Night — section background
  neutral: "#FFFAF0"     # Cream — light sections
  text_on_light: "#0F172B"
  steel: "#5D9AD4"       # secondary blue panels
  logo_orange: "#F58A29" # inside the logo only, never as a UI color
  social_variant:        # approved Instagram carousel identity ("cinematic HUD")
    ground: "#12181D"
    gold: "#F4B848"
    cyan: "#68E1F8"
    steel: "#6CA5D0"
    brick: "#A54643"
captions:   # PRIMARY on-video text style (Abdullah, 2026-12-02); ready CSS: captions.css; reference: reference/caption-style-reference.png
  font: { family: "Hacen Saudi Arabia XL", file: fonts/HacenSaudiArabia-XL.ttf }
  lead_line: { size: 0.55x, gradient_top: "#82C2E4", gradient_bottom: "#4D98C3" }   # small sky-blue line on top
  punch_line: { size: 1x, gradient_top: "#F7E960", gradient_mid: "#F2C448", gradient_bottom: "#EEAE3E" }   # big yellow→amber line
  outline: "#051217"   # hairline outline + soft dark glow
fonts:
  caption_arabic: { family: "Hacen Saudi Arabia XL", file: fonts/HacenSaudiArabia-XL.ttf }   # primary for all on-video Arabic text
  caption_arabic_light: { family: "Hacen Saudi Arabia", file: fonts/HacenSaudiArabia.ttf }
  display_latin: { family: "Bricolage Grotesque", weights: [700, 800], file: fonts/BricolageGrotesque-Variable.ttf }
  body_latin: { family: "Inter", weights: [400, 500, 600], file: fonts/Inter-Variable.ttf }
  label_mono: { family: "DM Mono", weights: [400, 500], files: [fonts/DMMono-Regular.ttf, fonts/DMMono-Medium.ttf] }
  display_arabic: { family: "Alexandria", weights: [700, 800], file: fonts/Alexandria-Variable.ttf }
  body_arabic: { family: "Cairo", weights: [400, 600], file: fonts/Cairo-Variable.ttf }
weights: display is always 700–800 and UPPERCASE in English; body 400–500; never thin weights
logos:
  on_dark: logos/dnc-logo-on-dark.svg    # white wordmark + orange shield
  on_light: logos/dnc-logo-on-light.svg  # dark wordmark + orange shield
  on_dark_png: logos/dnc-logo-on-dark-2400.png   # transparent PNG render of on_dark
  on_light_png: logos/dnc-logo-on-light-2400.png # transparent PNG render of on_light
  app_icon: logos/dnc-app-icon-512.png  # official site icon: shield on navy circle
  mark_on_dark: logos/dnc-mark-on-dark.svg    # current shield mark (white + orange heart), cut from the official logo; corner watermark
  mark_on_light: logos/dnc-mark-on-light.svg
  mark_on_dark_png: logos/dnc-mark-on-dark-1080.png
  retired: the plain white shield without the heart is the OLD logo; never use it
---

# Diet & Cheat — video design spec

**Who:** Egyptian online nutrition and fitness coaching (personalized, medically supervised diet
and workout plans with daily coach follow-up, all in one app). Cairo-based.

**Feel:** loud, sporty, confident. Big uppercase headlines, hard contrast, sharp diagonal
"lightning" shapes in amber cutting across navy. Never soft, pastel, or clinical.

## Use

- Default ground is **dark**: Navy `#062C4A` or Night `#151109`. Cream `#FFFAF0` only for a calm
  light section.
- Headlines alternate **Amber / Cyan by line or by word** (site hero: "YOUR" cyan, "COACH," amber).
  End a headline with a cyan or amber period.
- One CTA per frame: amber or cyan block, navy text, bold uppercase ("GET STARTED NOW").
- Small eyebrow labels in DM Mono, amber, uppercase, letter-spaced ("WHY US", "REAL RESULTS").
- Diagonal amber zig-zag / lightning band as the signature graphic shape; angular, never rounded blobs.
- **On-video captions and Arabic headlines (primary):** Hacen Saudi Arabia XL, two lines centered:
  a small sky-blue lead line (`#82C2E4`→`#4D98C3`) over a big yellow→amber punch line
  (`#F7E960`→`#EEAE3E`), hairline `#051217` outline + soft dark glow. Use `captions.css` as is.
  This is the only caption style.
- **Caption pacing:** shorts = 1 word on screen at a time, 2 at most. Long-form = a longer
  phrase that appears word by word with the speech.
- **No captions** while a motion graphic or on-screen text is showing.
- Arabic UI/body text: Alexandria bold for secondary headings, Cairo for body, right-to-left. Brand in Arabic: «دايت اند شيت».
  Audience voice: Egyptian Arabic, direct light coach tone.
- Logo: on-dark version over navy/night; on-light version over cream. Shield mark (`dnc-mark-on-dark.svg`, with the orange heart) as a small
  top-right watermark (the carousel identity fixes it there).
- Instagram-style nutrition explainers may use the **social variant** palette (cinematic HUD:
  dark stone ground, gold + cyan HUD lines, realistic food under rim light).

## Don't

- Don't use the logo orange `#F58A29` outside the logo.
- Don't redraw, recolor, stretch, or let a model generate the logo. Use the files.
- Don't invent numbers or claims. Only quote what the site states, e.g. "40,000+ active clients",
  "Licensed medical team", tagline "YOUR COACH, APP. YOUR RESULTS." Prices and offers change: confirm before using.
- No miracle-result promises; the brand promises "realistic, sustainable results".
- No thin fonts, no gradients-as-background, no stock pastel wellness look.
