# Antigravity Stylekit

Self-contained warm editorial motion graphics, video/audio FX, and tactile SFX catalog for Bengali/English lifestyle vlogs — built for fast, consistent edits with zero guesswork.

Open **`index.html`** in any browser (or via GitHub Pages) to preview every animated overlay, listen to all synthesized SFX live, and use the **Shot Brief Builder** to pick Design IDs and copy a prompt for your next edit.

## What's Included

```text
antigravity-stylekit/
├── index.html                           # Interactive HTML/CSS/JS catalog (100% offline, live Web Audio SFX)
├── assets/
│   ├── fonts/                           # Local variable & static .ttf fonts (Newsreader, DM Sans, Hanken Grotesk, Anek Bangla, Hind Siliguri, Figtree, Noto Serif Bengali)
│   ├── sfx/                             # Synthesized warm < 1.6 kHz tactile SFX (.wav, 48 kHz)
│   └── vendor/gsap.min.js               # Offline GSAP runtime for HyperFrames compositions
├── scripts/
│   └── generate_sfx.py                  # Python script to regenerate/customize all 5 tactile SFX
└── templates/
    ├── editorial_gfx.py                 # Full 1920x1080 HyperFrames HTML/GSAP component generator
    └── editorial-vlog-edit-SKILL.md     # Portable workflow & learned editorial defaults
```

## Color Palette

| Token | Hex | Role |
|---|---|---|
| Warm Paper | `#FAF7F2` | Editorial cards, text on dark surfaces |
| Charcoal Ink | `#191715` | Primary dark glass pills & card text |
| Muted Ink | `#5E5852` | Subtitles, secondary notes |
| Terracotta Accent | `#D97757` | Eyebrows, rules, numerals, borders |
| Coral Strike | `#C94F3D` | Fact-check animated strikethrough bar |
| Warm Hairline | `#E4DDD3` | Subtle card borders & dividers |

## Design ID Quick Reference

### Motion Graphics (`MG-01` – `MG-13`)
| ID | Name | Code Key | Best For |
|---|---|---|---|
| `MG-01` | Opening Title Slate | `opening_title` | Cold-open payoff / main vlog title reveal |
| `MG-02` | **Lower-Third Chapter Card** ★ | `chapter_lt` | **Default for chapters** — glides over live footage (no freeze/blur) |
| `MG-03` | Story Caption Pill | `caption` | Bengali/English punchlines & deadpan asides |
| `MG-04` | Warm Paper Callout Punch | `callout` | High-impact hooks & key statements |
| `MG-05` | Fact Check · Coral Strikethrough | `fact_check` | Self-deprecating contradictions & comedic reality checks |
| `MG-06` | Sad Internal Monologue + Rain | `sad_cancel` | Funny fails / cancelled plans (pair with `FX-01` + `SFX-05`) |
| `MG-07` | Animated Checkmark Checklist | `todo_card` | Errands, daily goals (`DONE` SVG checkmarks + `IN PROGRESS` pulse) |
| `MG-08` | Numbered Gear / Item List | `gear_list` | Items bought, packed, or recommended (sequential reveal) |
| `MG-09` | Matchup Flags + Behind-Head Motion | `fifa_match` | Sports matches / versus moments with SVG head-occlusion mask |
| `MG-10` | Focus / Study Editorial Note | `study_note` | Desk / coding / study B-roll montages |
| `MG-11` | Location / Time Stamp | `loc_stamp` | Time-of-day & scene location tags |
| `MG-12` | **Minimal Fade-to-Black Outro** ★ | `outro_fade_black` | **Default for endings** — pure black, matching fonts, no box/card |
| `MG-13` | Ritual / Step Marker Pill | `step` | Sequential numbered routine steps (`01`, `02`, ...) |

### Video & Audio FX (`FX-01` – `FX-05`)
| ID | Name | Code Key | Purpose |
|---|---|---|---|
| `FX-01` | Dramatic B&W Desaturation Beat | `bw_beat` | Instant monochrome drop (`hue=s=0.06:b=-0.08`) for comedic beats |
| `FX-02` | 4K Optical Talking-Head Punch-In | `punch` | Crisp 12–18% zoom cut keeping continuous audio intact |
| `FX-03` | Portrait-in-16:9 Ambient Frame | `portrait_talk` / `portrait_broll` | Vertical phone clips over blurred ambient fill with 6px paper border |
| `FX-04` | Soft Cross-Dissolve Transition | `xfade` + `acrossfade` | Speech-safe `0.3s` paired video/audio dissolve |
| `FX-05` | **Gradual Outro Music Fade** ★ | `fade_out: 5.1s qsin` | Smooth 5.1s quadratic-sine music fade synced with `MG-12` |

### Tactile SFX (`SFX-01` – `SFX-05`, all `< 1.6 kHz`)
| ID | File | Duration | Purpose |
|---|---|---|---|
| `SFX-01` | `assets/sfx/wood_pop.wav` | 120 ms | Soft wooden tap for captions, list items, checklists, flags |
| `SFX-02` | `assets/sfx/brush.wav` | 260 ms | Warm felt swoosh for strikethroughs, flying props, lower-thirds |
| `SFX-03` | `assets/sfx/swell.wav` | 780 ms | Gentle sub-chord air swell for opening title & act shifts |
| `SFX-04` | `assets/sfx/ping.wav` | 280 ms | Warm marimba highlight for completed checklist ticks & callouts |
| `SFX-05` | `assets/sfx/sad_chord.wav` | 1.65 s | Comedic descending minor Rhodes chord (`E4→Eb4→D4→C4`) |

## Usage

1. Open `index.html` locally (or via GitHub Pages).
2. Filter or preview animations & sounds.
3. Click **`+ Pick`** on any designs you want, add a short purpose note, and click **`Copy Prompt`** in the bottom **Shot Brief Builder**.
4. Paste the brief directly into your edit request.
