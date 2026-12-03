---
style: adham-personal
name: Adham personal
source: 4 Instagram reels by Adham_Vlogcast, analysed 2026-12-03 (links in reference/SOURCES.md)
measured_with: hyperframes measure (cuts, look, events), ffmpeg pixel sampling, Chrome overlay check against the original frames
formats:
  podcast: { canvas: [1920, 1080], alt_canvas: [1440, 1080], fps: 30 }   # two people talking, landscape (4:3 allowed)
  vibes:   { canvas: [1080, 1920], fps: 30 }                            # short, host top / guest bottom split
  tape:    { canvas: [1080, 1920], fps: 30 }                            # one person to camera inside a CRT window on black
colors:
  caption: "#FFFFFF"       # every caption, every format
  hook_red: "#F93001"      # podcast hook title (measured mean #F93001)
  title_pink: "#F8C4C3"    # podcast top title + chapter keyword (measured mean #F8C4C3)
  tape_title: "#E5E5E5"    # tape title, scan-line textured
  ground: "#000000"        # tape canvas
  shadow: "rgba(0,0,0,0.55)"
fonts:
  main:   # identified 2026-12-03 by pixel-matching the reels against ~170 fonts (all macOS Arabic, all Google Arabic, Hacen family)
    family: "AP Arabic"                     # CSS name used by adham.css
    real_font: Simplified Arabic Bold (Monotype / Windows, file simpbdo.ttf)
    used_for: [captions podcast + tape, red hook title, white kicker, pink title, chapter keyword, tape title]
    faux_bold: "-webkit-text-stroke 0.03–0.04em in the text colour (the editor's Bold toggle); none on tape captions"
    file: assets/fonts/ap-arabic-bold.ttf   # put there by fonts/local.sh: fonts/local/simpbdo.ttf if you own it, else macOS Arial Bold (same Arabic design)
  vibes_caption:
    family: "Hacen Saudi Arabia XL"
    file: fonts/HacenSaudiArabia-XL.ttf
    transform: "skewX(-12deg)"
    status: CLOSEST MATCH ONLY. The real face is an italic Arabic display font not found yet
look:   # hyperframes measure look on the references (0–255 luma, 0–1 saturation)
  podcast_golden: { luma: 110, contrast: 56, saturation: 0.40, warmth: 42 }   # rooftop sunset
  podcast_moody:  { luma: 57,  contrast: 36, saturation: 0.36, warmth: 17 }   # dark room, practical lights
  vibes:          { luma: 69,  contrast: 41, saturation: 0.32, warmth: 17 }
  tape:           { window_saturation: low, warmth: slight, ground: pure black }
audio:
  final_mix: { integrated_lufs: -14, true_peak_dbtp: -1 }
  voice_rms_median_dbfs: -16.5
  music_floor_in_pauses_dbfs: [-23, -20]    # music is a real bed, 4–6 dB under the voice median
---

# Adham personal — tokens

Numbers only. The rules, recipes and checks live in [`STYLE.md`](STYLE.md); the ready CSS in [`adham.css`](adham.css).
