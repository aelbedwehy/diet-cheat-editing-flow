# Style: Adham personal

Personal vlog / podcast clips in the **Adham_Vlogcast** look: two people talking in a real place
(rooftop gym, a lived-in room), warm and intimate, white Arabic captions that change with every
word or two, a few loud title moments, a soft instrumental bed under the whole talk.

Read this file **completely** before editing. Numbers here are exact; where something is a
judgement it says so. Tokens: [`frame.md`](frame.md). Ready CSS: [`adham.css`](adham.css).
Reference frames: [`reference/`](reference/) (sources: [`reference/SOURCES.md`](reference/SOURCES.md)).

## 0. Approved baseline: start every edit from here

Abdullah approved this edit on 2026-12-03 as **the base for every future Adham-personal video**:
«لو قضيت عليهم… فشل», a 72.7 s vertical short cut from a car vlog (one speaker). Look at
[`template/baseline-sheet.jpg`](template/baseline-sheet.jpg) before you build anything.

What it does, in order:
1. **Cold open on the speaker on camera** with the strongest line («مش هدفك إنك تقضي، هدفك القبض وليس القضاء»):
   punch-in + shake + boom on the verb, then the speaker's own words stamped as blocks (pink «القبض», white
   «وليس», red crossed-out «القضاء.») with a stamp each and a 2-frame negative flash. Never open on illustrations.
2. **Single frame on the one speaker** (no split), the source's illustrations full-frame in their own time.
3. **Explainer graphics on every number, time, place, comparison and plan**: counters (12 cars, 30–40 men),
   place tag, name reveal («الدهّابة.»), countdown clock, 6 vs 40 panel, ambush arrows, illustration montage.
4. **Captions** 1–2 words, Hacen Saudi Arabia XL slanted, white, under the chin; off while a graphic shows text.
5. **Punchline hit** on «busted»: black & white, negative strobe, red «BUSTED.», shake, boom + stamps.
6. **End card**: «الدهب اللي في بلدك أمانة.» rises on black.
7. **Sound**: voice + effects only (whoosh into each graphic, tick under the clock, radio static, boom/stamp on
   hits). No music on this one.
8. Graphics font Hacen Saudi Arabia XL (timer JetBrains Mono 800); palette red `#F93001`, pink `#F8C4C3`, white, black.

Reuse the parts: [`template/compositions/`](template/compositions/) (hook stamp, counters/tip, clock, ratio
panel, ambush funnel, montage, payoff, captions), [`template/index.example.html`](template/index.example.html)
(single-frame crops, B&W punchline hit, camera moves, SFX lanes) and
[`template/build.example.py`](template/build.example.py) (how cuts, captions, hidden-caption windows and the
hit were generated). Change the words, numbers and timings to the new video; keep the look and the rules.
Sound effects: `template/sfx/` (local only, copied by `use.sh`).

### 0.1 Lessons from Abdullah's notes (each one cost a redo)

- A style is a **toolkit, not a template**: decide layout per segment from the footage; split screen only
  when two people really trade turns.
- An edit with no graphics and no effects looks "too plain"; one with only effects and no captions style
  looks generic. The baseline mixes both.
- Never open on illustrations / AI drawings; open on the speaker.
- Graphics placement: over a face → move off the face; not over anything → keep its natural spot.
  Text never runs out of its panel.
- "AP Arabic" (Simplified Arabic) is right for the reference titles, but looks weak in graphics: use
  Hacen Saudi Arabia XL there.
- Music: ask; voice + effects alone was preferred here. Start any bed low (`data-volume` ≈ 0.2).
- Check every graphic on a full-size snapshot before rendering; render to `~/Downloads` when asked.

---

## 1. How to decide (the style is a toolkit, not a template)

The references show **what the style looks like**, not one layout to copy onto every video. Fixed for
every video: the caption rules (§3), fonts, colours, grade direction (§6), music mood (§7). Everything else (layout, titles, keyword cards, strobe, glitch, CRT frame) is a **tool you pick
from the footage**, segment by segment. Never use a tool just because a reference had it.

### Step 1: write down the footage facts (before any edit)

| Fact | How to get it |
| --- | --- |
| Output canvas | the request / platform; "short", "reel", "شورت" → 1080×1920; otherwise the source's aspect |
| People on screen, cameras | 1 fps contact sheet of the source |
| **Who speaks, per segment** | `hyperframes transcribe --engine heygen --speakers`, or watch the lips. A person who only listens is **not** a speaker |
| Source resolution vs canvas | `ffprobe`; how much any crop must be enlarged (§1.3) |

### Step 2: pick the layout per segment from those facts

| What happens in the segment | Layout |
| --- | --- |
| **One person talks** (others silent, absent or only listening) | **Single frame on the speaker.** 9:16 from a wide shot: one crop that follows the speaker, face in the upper 40 % of the frame. Landscape: the wide shot as it is |
| **Two people really trade turns** (both speak in it, turns ≤ ~10 s, and both faces matter) | 16:9: the wide two-shot. 9:16: **split** (§4.2) is allowed. A conversation with one main speaker is still "one person talks" |
| A real reaction from a listener (laugh, shock) during one-speaker talk | optional hard cut to the listener for ≤ 1.5 s, then back. Not a split |
| Selfie / phone footage | single frame; the CRT "tape" frame (§4.3) only if the user asks for it or the video is a calm list |
| The source's own illustrations / b-roll | keep them full-frame for their own time; they are the source's content, not added b-roll |

### Step 3: pick the devices (each optional, each with a trigger)

| Device | Use only when | Section |
| --- | --- | --- |
| Cold-open hook (2–4 s) | every short; **open on the speaker on camera**, never on illustrations / AI drawings (Abdullah 2026-12-03). Hit it hard: punch-in + shake + boom on the key verb, then the speaker's own words stamped as blocks (pink block, white «not/وليس», red block crossed out) with a stamp sound each and a 2-frame negative flash | §4.1 step 1 |
| Red hook title | the hook is one blunt phrase worth shouting | §4.1 step 2 |
| Pink top title | the clip answers one question / topic | §4.1 step 2 |
| Chapter keyword cut-away | the talk names items of a list or switches topic | §4.1 step 4 |
| Negative strobe | right after a red hook title, never alone | §5.1 |
| Punchline hit (B&W + red word) | one word the speaker throws as a punchline or callback (e.g. «busted», «فشل»); max one per video | §4.4 |
| Glitch | only into a split | §5.2 |
| Explainer motion graphics (numbers counting, countdown, A-vs-B ratio, map pin, route arrows, end card) | the speaker says a number, time, place, comparison or plan the viewer should see; restyle to this palette (red `#F93001` blocks with white text, pink `#F8C4C3` blocks with black text, black panels); font **Hacen Saudi Arabia XL** for every graphic (Abdullah: "AP Arabic" looked weak in graphics), JetBrains Mono 800 for timers; placement decided per graphic from what is under it: **over a face → move it off the face** (in 9:16 usually under the chin, y ≥ 1100 px); **no face and nothing it hides → keep its natural spot** (e.g. centred on an illustration). Check every graphic on a snapshot; text never runs out of its panel, no other brand's shapes; captions off while one shows; a whoosh/tick under it | Abdullah 2026-12-03: an edit without them looks too plain |
| CRT tape frame | the user asks for it, or calm list from phone footage | §4.3 |

### Step 4: say the plan before building

Three lines to the user: the layout per segment and why (who speaks), the devices picked and their
trigger, and anything the footage cannot do (e.g. "1080p wide → 9:16 means 1.78× enlargement").
Wait for an OK when the user is around; otherwise build it and put the plan at the top of the handoff.

### 1.3 Picture quality (never ship a soft video silently)

- Enlargement = canvas pixels ÷ source pixels inside the crop. ≤ 1.0× is clean; up to 1.3× is fine;
  above 1.5× looks soft. A 9:16 single-frame crop of a 1920×1080 source is **1.78×**: ask for the
  4K / original camera file first; if there is none, say so in the plan.
- Prefer the crop with the smallest enlargement that still frames the speaker well; never zoom in
  further for "energy".
- Check sharpness on a full-size snapshot (`hyperframes snapshot --at <t>`, look at 100 %), not on the
  Studio preview (it plays a low-res proxy).
- Grade lightly (§6): saturation and contrast changes beyond ±0.25 make compressed web footage muddy.

## 2. What each reference gave us (measured 2026-12-03)

| Reel | Taken from it | Measured |
| --- | --- | --- |
| DgVnOF8ixu2 «صناعة هجص» (1440×1080, 23.976 fps, 57.6 s) | music + mood, title font/colour/placement, caption placement | one hook shot 0–3.21 s, then one take to the end; red title `#F93001`; captions centred at 53 % of height; negative strobe at the hook cut |
| DgAOGOfMQef «ازاي تحدد شريك حياتك» (1916×1078, 50 fps, 59.7 s) — sent twice | music + mood (main reference), font/colour/placement | pink `#F8C4C3` top title 0–1.3 s; chapter keyword on a cut-away shot (cuts at 1.74/2.46, 20.82/21.66, 26.54/27.80); captions low-centre |
| Df45CUyTRW- **vibes** (1080×1920, 50 fps, 67.4 s) | background + vibes, split layout, scale of host vs guest | full-frame guest hook 0–2.0 s → glitch 2.00–2.36 s → split to the end; host top 1080×960, guest bottom 1080×960; caption on the seam |
| Df4b0eis4qm «القايمة» (1080×1920, 29.97 fps, 35.2 s) | music + mood | one take; black canvas, CRT window 805×615 at (140, 655), scan-line title; darkest and calmest of the four |

All four: **captions only white, 1–2 words, hard on/off, synced to the word**; no logos, no emojis,
no stickers, no progress bars, no zooms in the edit except the cut-aways.

---

## 3. Captions (every format)

**Pacing (the most important rule).**
- Spoken captions (every layout except the tape frame): **1–2 words per caption**, 3 only when the 3 words are said in under 0.6 s.
  Tape: 2–4 words (a short phrase).
- Each caption **appears on its first word's start and is replaced on the next caption's first
  word**. Median hold in the references 0.44–0.56 s; never hold one caption over 1.2 s; never
  show one under 0.2 s (merge with its neighbour instead).
- **Hard cut in and out**: `tl.set` opacity 1 / 0. No fade, no pop, no slide, no per-word colour.
- Speech pause ≥ 0.3 s → the caption goes away (screen clean) until the next word.
- Break captions at natural phrase edges. Never split a name or a number from its word.
- Write the words **as said** (Egyptian spelling, the reference writes «الي», «اخرج», «day one» in
  Latin when said in English). Keep English words in Latin script.
- No caption while a title or chapter keyword is on screen **in podcast 4:3 hook**; in podcast
  16:9 the caption keeps running under the keyword (the reference does this).

**Look.** White `#FFFFFF`, no box, no outline, soft shadow only (in `adham.css`). Never coloured,
never gradient, never highlighted words. RTL, centred, one line (`white-space: nowrap`; if a
caption does not fit in 80 % of the width, split it into two captions, never into two lines).

### 3.1 Fonts (identified, not guessed)

- **Simplified Arabic Bold** is the style's main face: every caption in podcast and tape, the red hook
  title, the white kicker, the pink title, the chapter keyword and the tape title. Identified by
  pixel-matching crops of the reels against ~170 fonts; the glyphs match letter for letter. The editor adds
  a faux bold, rebuilt here as `-webkit-text-stroke` 0.03–0.04em in the text colour.
- It is a Monotype/Windows font, so it is **not in git**. `styles/use.sh` runs `fonts/local.sh`, which copies
  `fonts/local/simpbdo.ttf` (drop your licensed copy there; it is git-ignored) or, if that is missing,
  macOS **Arial Bold**, whose Arabic glyphs are the same design, into the project as
  `assets/fonts/ap-arabic-bold.ttf`. CSS name: `"AP Arabic"`.
- Never write a system font name (`Arial`, `Times New Roman`) in a composition: HyperFrames swaps
  system names for a bundled Latin font and the Arabic falls back. Always use `"AP Arabic"`.
- **Vibes caption**: the real face is an italic Arabic display font that is **not identified yet** (not in
  macOS, Google Fonts, or 15 Hacen fonts). Use Hacen Saudi Arabia XL + skewX(−12°) until it is found;
  then replace the family in `.ap-cap--vibes` only.

**Placement (from `adham.css`, checked by overlaying on the original frames):**

| Format | Class | Font | Size | Where |
| --- | --- | --- | --- | --- |
| podcast 4:3, people stand/sit at the sides | `.ap-cap--podcast-center` | AP Arabic + faux bold 0.035em, word-spacing −0.15em | 130 px | centred, ink centre at 53 % of H, in the empty space between the two people |
| podcast 16:9, people on a sofa | `.ap-cap--podcast-low` | AP Arabic + faux bold 0.03em | 140 px | centred, ink bottom ≈ 94 % of H |
| vertical split | `.ap-cap--vibes` | Hacen Saudi Arabia XL, skewX(−12°) (closest match, see §3.1) | 100 px | centred **on the seam** (ink 913–994 px) |
| vertical single frame | `.ap-cap--vertical` | same as split | 100 px | centred, top at `--cap-top` (default 1130 px): ≥ 120 px under the speaker's chin, bottom ≤ 1248 px; set `--cap-top` per video from a snapshot |
| tape | `.ap-cap--tape` | AP Arabic, no faux bold | 58 px | inside the CRT window, ink at 1196–1249 px |

Before choosing podcast centre vs low: look at a 1 fps contact sheet. Centre only when the middle
of the frame is empty wall/sky for the whole video; otherwise low. Never over a face.

---

## 4. Recipes for the tools (HyperFrames)

Project layout for all formats: `index.html` (root) + `compositions/titles.html`,
`compositions/captions.html` (`data-track-kind="captions"`, every caption group inside it),
`assets/adham.css`, `assets/fonts/`. Link the CSS in every composition (`<link rel="stylesheet" href="assets/adham.css">`
inside the `<template>`). The source video plays with its own sound (`data-has-audio="true"`) or
muted with the voice as a separate `<audio>`; music is its own `<audio id="music">`.

### 4.1 Hook, titles and keyword cut-aways (any layout; each only with its §1 trigger)

1. **Cold-open hook, 2–4 s.** Pick the punchiest 2–4 s sentence of the talk (ask the user if it is
   not obvious) and put it first. The reference's hook is a line from later in the talk.
2. **Title on the hook** — two kinds, pick by the video:
   - **Red hook title** (one blunt idea, e.g. «صناعة هجص»): `.ap-title--red` with `.ap-kicker` (small
     white word) + `.ap-main` (giant red word stretched with **7 tatweel** «ـ» before its last letter: «هجـــــــص»). The kicker appears
     when its word is spoken, the main word on its own word start (≈ 0.2–0.5 s later). Hold until
     the hook ends. Captions are off while it shows. Ends with the **negative strobe** (§5.1).
   - **Pink top title** (a question/topic, e.g. «ازاي تحدد شريك حياتك»): `.ap-title--pink`, on from
     0.0 s to 1.2 s, fade out 0.15 s. Captions run under it.
3. **Body: one long take.** No punch-in zooms, no b-roll, no stickers. The edit is the talk.
4. **Chapter keywords** (only when the talk lists items or changes topic, e.g. «4 حاجات»: القبول،
   الدين، الضراء): hard cut to a **second camera angle / tighter crop of the same moment** for
   0.7–1.3 s, the keyword in `.ap-keyword` (pink, 700 px, centred) **for exactly that shot**, then
   cut back. Keyword = one word from the speech, the moment it is said, written with one tatweel
   after «ال» like the reference («الـدين», «الـقبول»). Max one per 15 s.
   No second camera → crop the same video to 130 % (scale on the video wrapper, `tl.set`, no
   animation) for the keyword shot.
5. End on the last word + 0.3 s. No end card, no logo, no "follow".

### 4.2 Split (only when two people trade turns, see §1 step 2)

1. **Hook 0–2.0 s**: one full-frame 1080×1920 shot of the person saying the hook line (crop from
   their camera, face in the upper half).
2. **Glitch 2.00–2.36 s** into the split: registry `glitch` transition (`hyperframes add glitch`),
   or the media treatment `digitalGlitch` (recommended values from `hyperframes media-treatment
   --capability digitalGlitch`) on both videos for those 0.36 s only.
3. **Split while both talk**: `.ap-split-top` = the person who mostly listens/reacts, 1080×960 at y 0;
   `.ap-split-bottom` = the person who mostly talks, 1080×960 at y 960 (in the reference: host on top,
   talking guest below). Hard seam, no border, no gap. Both are crops of 16:9 cameras
   (`object-fit: cover`).
   - **Scale**: host framed medium (head ≈ 18–22 % of the panel height, head + torso + knees
     visible, head in the top third of the panel). Guest framed **tighter** (head ≈ 25–30 % of the
     panel, head + torso, face in the upper half of the panel). The guest is the one we want to
     read; the host reacts.
   - Keep each face's eyes at least 120 px away from the seam so the caption never touches a face.
   - Inside one split stretch nobody swaps panels. When the talk becomes one-speaker again, go back to the single frame (hard cut).
4. **Caption on the seam** (`.ap-cap--vibes`), 1–2 words. In a vertical single frame use `.ap-cap--vertical` (below the chin, see §3).
5. Room "vibes": keep the room's practical lights (lamps, neon) visible in the crops; don't crop
   them out to tighten. Warm, a bit dark (§6).

### 4.3 CRT tape frame (only with its §1 trigger)

1. Canvas black. CRT window `.ap-crt` (805×615 at 140, 655, radius 34 px, inner vignette). The
   video inside, `object-fit: cover`, desaturated (§6), media treatment `filmArtifacts` 0.3 +
   `scanlines` light.
2. Title above the window for the whole video: `.ap-title--tape`, line 1 = the series/topic
   («القايمة»), line 2 = the speaker's name. Ask the user for both; never invent them.
3. Caption inside the window, 2–4 words (`.ap-cap--tape`).
4. One take, no cuts.

### 4.4 Punchline hit (approved by Abdullah 2026-12-03)

From the punchline word's start `t0` to the end of that shot (≈ 0.6–1.2 s):
1. Picture goes **black & white**: full-frame `<div>` `#808080` with `mix-blend-mode: saturation`.
2. Negative strobe on the hit: a white `mix-blend-mode: difference` overlay on for single frames at
   `t0`, `t0+2f`, `t0+4f` (f = 1/fps), and once more on a repeated punchline word.
3. The word itself big in red `#F93001`, `"AP Arabic"` 700, 230 px, faux bold 0.04em, centred under the
   chin (Latin words stay Latin: «BUSTED.»). Captions are off for that window.
4. Music cuts out for the window and comes back on the next shot; one stamp hit (`thick-stamp`) on each
   punchline word, the only sound effect the style allows.
5. Hard cut back to colour on the next shot. Overlays live in the root composition (a blend mode inside a
   sub-composition host does not reach the video).

---

## 5. Transitions (only these)

### 5.1 Negative strobe (podcast hook → body)

At the hook's last frame `t0` (frame period `f = 1/fps`): three single inverted-and-grey frames,
one normal frame between each: negative at `t0`, `t0+2f`, `t0+4f`; the cut to the body shot sits
at `t0+2f`. Build it as one full-frame overlay `<div id="neg">` (white,
`mix-blend-mode: difference`) plus one grey `<div>` (`#808080`, `mix-blend-mode: saturation`),
both switched with `tl.set` (opacity 1 on the negative frames, 0 otherwise). The title disappears
at `t0+2f`. Reference: `reference/podcast-negative-strobe-strip.jpg`.

### 5.2 Glitch (into a split only)

§4.2 step 2. Reference: `reference/vibes-glitch-open-strip.jpg`.

### 5.3 Everything else is a hard cut

No crossfades, no whips, no zoom transitions, no flashes besides §5.1.

---

## 6. Grade

Keep the footage's own light. Measure, then nudge with `hyperframes media-treatment` (never CSS
filters):

1. `hyperframes measure look <source>` → compare with frame.md → `look`.
2. Golden-hour exterior → target `podcast_golden` (warm 42, saturation ~0.40). Indoor / evening →
   `podcast_moody` / `vibes` (luma ~57–69, contrast ~36–41, warmth ~17, saturation ~0.32–0.36).
3. Start from the preset `muted-editorial` for indoor or `warm-daylight` for golden hour, then
   tune `adjust` until `measure look` lands within ±10 % of the target. Show the user
   `hyperframes grade-compare` before applying.
4. Tape: preset `mono-fade` at 0.6 or saturation −0.6, warmth slight, `filmArtifacts` 0.3.
5. Never: teal-orange LUTs, crushed blacks, glow, sharpening halos, heavy grain on podcast.

---

## 7. Music and mood

**Mood**: calm, close, honest — two friends talking late, not a show. Nothing hypes; the words do
the work. Loud moments come only from the title red/pink and the strobe.

**What the references play** (from HyperFrames' audio classifier, not from listening — the user
should confirm by ear):

| Reel | Bed character (classifier tags) |
| --- | --- |
| «صناعة هجص» | light plucked strings + soft keys + light percussion |
| «شريك حياتك» | ambient synth pad, singing-bowl tones, soft brass, sparse percussion |
| vibes | mallets / marimba / glockenspiel + keys, chill |
| «القايمة» | low drone, dark ambient |

**Rules**
- Music is optional per video: ask, or follow the user. Abdullah removed it entirely on the car-story short (2026-12-03) and kept only the punchline stamps; voice + effects alone is a valid mix.
- Instrumental only, no vocals, no drops, no build-ups. Slow to mid tempo. Soft keys, mallets,
  plucked strings, pads. Podcast/vibes = lighter (keys, mallets, plucks); tape = darker drone.
- The bed starts at 0.0 s and runs under the whole video; fade out the last 1.5 s.
- Level: start the bed lower than you think (in HyperFrames `data-volume` ≈ 0.2 for a −12 LUFS track; Abdullah found 0.3 too loud). Voice median ≈ −16.5 dBFS RMS; music alone in the pauses −20 to −23 dBFS RMS (a real bed,
  4–6 dB under the voice, audible in every pause). Duck 3 dB under dense speech if words get lost.
- Final mix −14 LUFS integrated, true peak ≤ −1 dBTP: `hyperframes normalize-audio`, then
  `hyperframes audio <render> --only loudness` to verify.
- Music source: a track the user supplies or a licensed library; local MusicGen if installed
  (`setup.sh --with-music`) with a prompt built from the table above. **Never rip the music from
  the reference reels.**
- No sound effects (no whooshes, no risers, no dings), except the stamp on a punchline hit (§4.4)
  and a short glitch hit on §5.2 if the user asks.

---

## 8. Prompt for the HyperFrames agent (paste into the desktop app)

```text
Edit this video in the "Adham personal" style.
Before anything else, read STYLE.md and frame.md in this project completely, and use assets/adham.css as is.
Start from the approved baseline (STYLE.md §0): look at reference/template/baseline-sheet.jpg and reuse reference/template/compositions, changing only words, numbers and timings.
First do STYLE.md §1 steps 1–4: list who speaks per segment, pick layout and devices from the footage, and tell me the plan.
Never use split screen unless two people really trade turns in that segment.
Rules that must all hold: white captions only, 1–2 words each (tape 2–4), hard on/off on the word, no fades;
caption placement and sizes exactly as STYLE.md §3; titles and keywords only as §4; only the transitions in §5;
fonts only "AP Arabic" and (vibes) Hacen Saudi Arabia XL from assets/fonts, never a system font name;
grade per §6 through media-treatment, never CSS filters; music bed per §7 at the levels given.
Do not add anything STYLE.md does not list (no logos, stickers, emojis). Motion graphics, punch-ins and sound effects only with their §1 step 3 trigger.
When done, run the QA checklist in STYLE.md §9, report every line as PASS/FAIL with evidence, fix every FAIL and run it again.
```

---

## 9. QA checklist (run before saying done; every line PASS with evidence)

- [ ] `hyperframes check --json`: no errors.
- [ ] Canvas from §1 step 1; fps = source fps rounded (30 for 29.97); root duration = video length.
- [ ] Every caption ≤ 2 words (tape ≤ 4); none held > 1.2 s or < 0.2 s (`hyperframes timeline --json`).
- [ ] Captions start within ±1 frame of their first word and match the transcript word for word.
- [ ] No caption visible during a pause ≥ 0.3 s.
- [ ] Captions are white `#FFFFFF`, one line, centred, using the `adham.css` class for the format.
- [ ] Every Arabic text uses `"AP Arabic"` (vibes caption: Hacen Saudi Arabia XL); `assets/fonts/ap-arabic-bold.ttf` exists; no system font names in any composition.
- [ ] `hyperframes snapshot` at 6 caption moments: no caption over a face, all inside 80 % title-safe.
- [ ] Titles/keywords: only those in §4, colours `#F93001` / `#F8C4C3` exact, each on screen only in its window.
- [ ] Layout matches §1 step 2 per segment: split only where two people trade turns; single frame on the speaker otherwise.
- [ ] Enlargement of every crop stated; nothing above 1.5× without the user being told (§1.3); sharpness checked on a full-size snapshot.
- [ ] Every device used has its trigger from §1 step 3 written in the plan.
- [ ] Transitions: only §5 (`hyperframes measure cuts <render>` lists nothing else).
- [ ] `hyperframes measure look <render>` within ±10 % of the format target (§6).
- [ ] `hyperframes audio <render> --only loudness`: −14 LUFS ±1, true peak ≤ −1 dBTP; music audible in pauses.
- [ ] No logo, sticker or emoji; every graphic / punch-in / SFX has its §1 step 3 trigger; the video opens on the speaker on camera.

## 10. Measured vs guessed

Measured: canvas, fps, cut times, colours (pixel means), text boxes (sizes and positions, checked by
overlaying `adham.css` on the original frames), look numbers, loudness, caption hold times, the main font
(Simplified Arabic Bold, pixel-matched).
Guessed: the vibes caption font (closest match only), the faux-bold amount (±0.01em), the music genre
(from classifier tags, nobody listened), host/guest head-size ratios (read from frames, ±5 %).
