---
name: editorial-vlog-edit
description: >-
  Edit a 16:9 Bengali/English lifestyle vlog end-to-end from a raw footage folder
  (or upgrade an existing vlog project) in Sun's warm editorial style using ffmpeg,
  HyperFrames, copyright-free YouTube BGM cached in bgm-library/, synthesized subtle
  SFX, and v2 version control. Use when the user points to a raw vlog folder (e.g.
  vlog-4/), asks to edit or polish a vlog, or wants the 6-reference editorial look
  (Ali Abdaal, Nick Saraev, Vaibhav Sisinty, Brian Ruiz, Claude Duet, Marko).
---

# Editorial Vlog Edit (16:9 Long-Form)

End-to-end single-invoke workflow that turns a raw footage folder into a finished, verified 16:9 editorial vlog with code-driven ffmpeg edits, HyperFrames motion graphics, copyright-free BGM, tactile SFX, and `v2.video` delivery — architected for **fast (~8–12 min) turnaround** and **zero lip-sync drift**.

## Input
- **Required:** Path to a raw footage folder (e.g., `<WORKSPACE>/vlog-4/`) **or** an existing `vlog-*-v2/` project folder.
- **Optional:** 1-line story vibe/title, target duration (default `8–14 min`), or extra YouTube reference links.

---

## Fast-Path Performance & Environment Rules (Read First)

Follow these rules from Step 0 to cut total runtime by **3×–5×** and avoid known Mac/sandbox pitfalls:

1. **Parallelize ffmpeg I/O (`ThreadPoolExecutor(max_workers=4)`):** Never transcode ingest proxies or cut clips in a sequential `for` loop. On Apple Silicon, 4 parallel workers cut wall-clock time by ~3×.
2. **Draft-first rough cut, single 1080p master pass:**
   - Support `--draft` (`640×360`, `15fps`, `libx264 -preset ultrafast -crf 24`) in `cut.py` to build all rough-cut sections in **< 60s**. Watch/listen to the draft sections and lock every spoken boundary, audio-safety trim, and caption timestamp *before* rendering any 1080p footage or HyperFrames graphics.
   - Hash each clip's parameters `(file, in_s, out_s, type, preset, room_gain, punch, draft)` into its intermediate filename (`assets/scratch/clips/<hash>.mkv`) so tweaking 1–2 clips never re-cuts unchanged clips.
3. **Windowed / Event-Only HyperFrames Overlays (Biggest Speedup):**
   - **Never** render a full-length 1–2 minute `1920×1080` ProRes 4444 `.mov` when most frames are empty/transparent.
   - Instead, render **only the short `1.5–6s` bursts** where an animated card actually appears (opening/closing slates, chapter cards, `01..06` step cards, `FACT CHECK` coral strikethroughs, callouts, location stamps) into `assets/scratch/ov/<event_id>.mov` (or PNG for static captions) and composite them onto the section with ffmpeg `-itsoffset <t0>` + `overlay=enable='between(t,t0,t1)':eof_action=pass`.
   - This reduces Chrome rendering from ~15,000+ frames down to ~1,500–2,500 frames (~45–90s total) and makes single-caption fixes take seconds instead of minutes.
4. **Hardware vs. Software Encoding & Local Binaries:**
   - macOS sandbox blocks Apple VideoToolbox (`kIOSurfaceMethodSetCoreVideoBridgedKeys`) and HyperFrames' local `127.0.0.1` headless-Chrome server (`net::ERR_ACCESS_DENIED`).
   - Run lightweight prep, `ffprobe`, `hyperframes lint`, and `--draft` cuts inside the sandbox (`libx264 -preset ultrafast`).
   - Run HyperFrames `snapshot` / `render` with `BypassSandbox: true`, using the locally cached `hyperframes` binary (locate via `find ~/.npm/_npx -name hyperframes -type f` — avoid `npx -y hyperframes` which fails offline).
   - For the single final 1080p cut/composite/export pass, prefer `h264_videotoolbox -b:v 18M` (with `BypassSandbox: true` when approved) for ~5× faster encodes, falling back to `libx264 -preset veryfast -crf 16` if sandboxed.
5. **Known FFmpeg / HyperFrames Gotchas:**
   - Homebrew `ffmpeg` on this machine has **no `drawtext` filter** and Python has **no `PIL`** — do all text/titles/captions via HyperFrames (or ASS subtitles if needed).
   - Path `<EXT_DRIVE>/` has an apostrophe — always use relative paths inside concat files with `cwd=PROJECT_DIR`.
   - Always pass `settb=1/30` on every video stream and after `concat` before any `xfade` (prevents `1/1000000` vs `1/1000` timebase crash).
   - Snap all clip durations, `xfade` durations (`0.2s`, `0.3s`, `0.5s`), and chapter holds (`1.5s`, `2.4s`) to exact `0.1s` (`3-frame`) multiples at `30fps` so `xfade` and `acrossfade` never drift by half-frames.
   - Keep intermediate clips/sections in `.mkv` with **uncompressed `pcm_s16le` 48 kHz stereo** audio (zero AAC encoder priming delay across edits) and encode AAC (`192k`) only once at final export.
   - **NEVER use 1-pass `loudnorm` per clip** (FFmpeg's single-pass `loudnorm` silently drops `50 ms` per clip, compounding into `>1.2s` lip-sync drift across 25+ clips) and **never** use decoupled `concat=n=2:v=1:a=0` + `concat=n=2:v=0:a=1` (always use paired `concat=n=2:v=1:a=1` + exact `apad,atrim=0:<dur>` per clip).
   - **Compensate `afftdn`'s fixed `+25 ms` FFT delay** via `atrim=start=0.025:end=<dur+0.025>` (reading `+0.25s` extra source tail).

---

## Step 0: Raw-Folder Ingest, Scaffold & Auto-BGM

1. **Probe raw footage (read-only):**
   Run `ffprobe` on every clip in the raw folder (ignoring `.takes` directories if starting fresh) to log filename, duration, resolution, display orientation (accounting for `rot`), fps, creation timestamp, and **audio stream channels + bitrate** (`ch=1` at `~70–75 kbps` AAC flags AirPods Bluetooth HFP mono recording which typically has **`+295 ms` raw audio lag** behind video lips; `ch=2` stereo built-in mic clips have `~0 ms` lag). Visually check proxy orientation too — landscape clips shot under iOS Portrait Orientation Lock report `rot=-90` and need `rotate="ccw"` (`transpose=2`). Never modify raw footage.
2. **Parallel lightweight proxies + optional Whisper timestamps:**
   - Transcode proxies (`640px` max side, `15fps`, `64k` mono AAC) into `assets/scratch/ingest/` using `4` parallel workers (splitting clips `> 200s` into 200s chunks so `read_file` stays lightweight).
   - Optionally run local `whisper-cli` on long talking-head clips (`> 60s`) to get quick sentence-boundary hints, **then still watch/listen to all proxies via `read_file`** to log:
     - Chronological story beats and emotional arc
     - Exact Bengali/English dialogue and deadpan humor (for accurate captions)
     - Strongest visual flashes for the cold open
     - Audio hazards (background room swears/alcohol chatter, TV/speaker songs, loud fans/traffic)
3. **Scaffold project (if starting from a raw folder):**
   Create `<WORKSPACE>/<raw-name>-v2/` with clean `v2`-compliant layout:
   - Standard dirs: `src/edit/` (`sections.py`, `sfx.py`, `cut.py`, `gfx.py`, `overlays.py`, `mix.py`, `verify_sync.py`), `src/graphics/`, `scripts/build/all.sh`, `assets/imported/fonts/`, `assets/generated/sfx/`, `assets/scratch/`, `out/`.
   - Copy raw `.ttf` fonts read-only from `../style-kits/fonts/` (`Newsreader.ttf`, `DMSans.ttf`, `HankenGrotesk.ttf`, `AnekBangla.ttf`, `HindSiliguri-*.ttf`) into `assets/imported/fonts/` (and mirror into `assets/scratch/gfx_fonts/` or `src/graphics/fonts/` if rendering standalone `.html` files — remove `._*` AppleDouble files and ignore scratch copies in `.v2ignore`).
   - Copy local `gsap.min.js` from the cached `hyperframes/dist/vendor/npm/gsap*/dist/gsap.min.js` into `src/graphics/gsap.min.js` for 100% offline animation.
   - Add `.gitignore` and `.v2ignore` excluding `assets/scratch/`, `out/master_1080p.mp4`, `.DS_Store`, `._*`, `__pycache__/`, `.hyperframes/`.
   - Create a clean `README.md` (`# <Title>` on line 1 for `v2.video`) and a valid minimal `index.html` (`data-duration="1" data-no-timeline`) at project root.
4. **Source & cache copyright-free BGM (`bgm-library/`):**
   - Check `<WORKSPACE>/bgm-library/catalog.json` first and reuse existing tracks (`Anything`, `Midnight Coffee` 5 subtracks, `Way Home`, etc.) before downloading anything new.
   - Measure integrated loudness (`ebur128`) and keep track calibration offsets so all BGM cues normalize to a uniform `-16 LUFS` reference before ducking.
   - If a new mood is needed, search YouTube strictly for **copyright-free / Creative Commons / no-copyright instrumental** tracks, verify license/attribution in the video description, download compact `.m4a` into `<WORKSPACE>/bgm-library/tracks/<slug>.m4a`, and append full attribution metadata to `bgm-library/catalog.json`.

---

## Step 1: Editorial Visual Design System

- **Palette:** Warm paper cream (`#FAF7F2`), soft charcoal ink (`#191715`), muted ink (`#5E5852`), signature terracotta accent (`#D97757`), coral red (`#C94F3D`, strikethroughs only), warm hairline rule (`#E4DDD3`).
- **Banned defaults:** Never use bright construction yellow (`#FFC629`), heavy `Archivo Black` boxes, spinning marquee backgrounds, or shrink 16:9 footage into a boxed card.
- **Typography:** Load local variable fonts offline via `@font-face` (`Newsreader` for editorial serif titles/chapters/step numbers; `DMSans` + `AnekBangla` + `HindSiliguri` for Bengali/English captions; `HankenGrotesk` for uppercase tracked eyebrows/kickers).
- **HyperFrames Contract Rules:**
  - Always use `gsap.fromTo()` (never `.from()`), and **always add `immediateRender: false` on every exit/second `fromTo()` targeting the same selector** so elements never flash visible at `t=0`.
  - Register `window.__timelines[id] = tl` matching `data-composition-id`.
  - Run `hyperframes lint <file.html>` (`0 errors, 0 warnings`) before snapshotting or rendering.
  - Keep `html, body { background: transparent !important; }` for alpha overlays.
- **Core Components (`1920×1080`) & Sun's Reusable Design Catalog (`vlog-motion-catalog.html`):**
  Always check `<WORKSPACE>/vlog-motion-catalog.html` when Sun references Design IDs (`MG-01`..`MG-13`, `FX-01`..`FX-05`, `SFX-01`..`SFX-05`) or pick proactively based on Sun's learned defaults below:
  - **Motion Graphics (`MG-01`..`MG-13`):**
    - `MG-01` **Opening Title Slate** (`opening_title`): Centered warm paper card (`rgba(250, 247, 242, 0.97)`, `max-width: 1340px`) over dimmed blur, terracotta rule (`scaleX: 0 -> 1`). Use for cold-open title reveal.
    - `MG-02` **Lower-Third Chapter Card** (`chapter_lt`, **DEFAULT for chapters**): Bottom-left dark frosted card (`rgba(25, 23, 21, 0.80)`, `5px` terracotta left edge) sliding over **live footage** right after a smooth fade — **never pause on a full-screen blurred freeze-frame box for chapters**.
    - `MG-03` **Story Caption Pill** (`caption`): Bottom-center dark charcoal glass pill (`rgba(25, 23, 21, 0.84)`, `#FAF7F2`, `max-width: 1180px`) for Bengali/English punchlines & playful deadpan asides (e.g. `"pretending to work :)"`).
    - `MG-04` **Warm Paper Callout Punch** (`callout`): Bottom-center cream card with `5px` terracotta left bar for hook statements or big takeaways.
    - `MG-05` **Fact Check / Coral Strikethrough** (`fact_check`): Top-right cream card with animated coral-red (`#C94F3D`) strikethrough bar (`top: 56%`, `white-space: nowrap`) + `Newsreader` punchline note.
    - `MG-06` **Sad Internal Monologue + Rain** (`sad_cancel`): Dark radial vignette + animated falling rain streaks + top-right dark card (`INTERNAL MONOLOGUE / RIP ...`), paired with `FX-01` B&W beat + `SFX-05` sad minor Rhodes chord for funny fails / cancelled plans.
    - `MG-07` **Animated Checkmark Checklist** (`todo_card`): Top-right cream card with SVG stroke-drawn checkmarks (`DONE` green pill) and pulsing amber dot (`IN PROGRESS` pill) whenever Sun recaps errands/tasks.
    - `MG-08` **Numbered Gear / Item List** (`gear_list`): Top-right cream list with serif terracotta numerals (`01`, `02`, ...) revealing each item sequentially right as Sun names things he bought, packed, or uses.
    - `MG-09` **Matchup Flags + Behind-Head Motion** (`fifa_match`): Top-left dark matchup badge with crisp inline SVG country flags + spinning SVG prop arcing along a dashed path **behind Sun's head** via a soft-feathered SVG `<mask>` (`stdDeviation="6"`) calibrated so the prop never touches hair/face.
    - `MG-10` **Focus / Study Editorial Note** (`study_note`): Top-right cream card with terracotta left border & serif headline to keep quiet desk/study B-roll montages intentional.
    - `MG-11` **Location / Time Stamp** (`loc_stamp`): Top-left dark frosted badge (`rgba(25, 23, 21, 0.74)`, `4px` terracotta left edge) for new scenes/times.
    - `MG-12` **Minimal Fade-to-Black Outro** (`outro_fade_black`, **DEFAULT for endings**): Pure `#000000` fade with **NO card/box/frame** — ONLY *"Thank you so much for watching."* (`Newsreader` 56px `#FAF7F2`) + *"See you in the next vlog."* (`DMSans` 26px), paired with `FX-05` gradual 5.1s quadratic-sine music fade-out.
    - `MG-13` **Ritual / Step Marker Pill** (`step`): Top-left cream pill with terracotta `Newsreader` numeral (`01`–`06`), uppercase `HankenGrotesk` label, and `DMSans` subtext.
  - **Video & Audio Editorial FX (`FX-01`..`FX-05`):**
    - `FX-01` **Dramatic B&W Desaturation Beat** (`bw_beat`): Instant `hue=s=0.06:b=-0.08` window for comedic/melancholic beats (pairs with `MG-06` + `SFX-05`).
    - `FX-02` **4K Optical Talking-Head Punch-In** (`punch`): `12–18%` crop zoom on 4K source keeping continuous audio intact.
    - `FX-03` **Portrait-in-16:9 Ambient Frame** (`portrait_talk` / `portrait_broll`): Vertical clip framed with `6px` `#FAF7F2` hairline border over `gblur=sigma=26,eq=brightness=-0.26:saturation=0.82` ambient fill (`scale=-2:1020,pad=iw+12:ih+12:6:6:color=#FAF7F2`).
    - `FX-04` **Soft Scene Transition** (`xfade` + `acrossfade`): `0.3s` fade/fadeblack paired with identical-duration audio crossfade — always protect spoken word endings (`+0.15–0.25s` tail) and ensure `>= 0.4s` pre-roll before next clip's first word.
    - `FX-05` **Gradual Outro Music Fade** (`fade_out: 5.1s`, `curve=qsin`): Long, gentle quadratic-sine music fade-out synced with `MG-12`.
  - **Synthesized Tactile SFX (`SFX-01`..`SFX-05`, all `< 1.6 kHz`, never shrill):**
    - `SFX-01` `wood_pop.wav` (120ms, `< 950 Hz`): Soft muted wooden tap for captions, list items (`MG-08`), checklist rows (`MG-07`), and flag reveals (`MG-09`).
    - `SFX-02` `brush.wav` (260ms, `< 1.4 kHz`): Warm felt swoosh for coral strikethroughs (`MG-05`), flying behind-head props (`MG-09`), and lower-third chapter glides (`MG-02`).
    - `SFX-03` `swell.wav` (780ms, `< 900 Hz`): Soft warm sub-chord swell for opening title (`MG-01`) and major scene shifts.
    - `SFX-04` `ping.wav` (280ms, `< 1.4 kHz`): Gentle marimba highlight for completed checklist ticks (`MG-07`) and key callouts (`MG-04`).
    - `SFX-05` `sad_chord.wav` (1.65s, `< 1.1 kHz`): Descending minor Rhodes lament (`E4 → Eb4 → D4 → C4` with subtle pitch droop) for comedic heartbreak beats (`MG-06` + `FX-01`).

---

## Sun's Learned Editorial Preferences (Apply Automatically on v1)

Distilled from Sun's `vlog-4` feedback so future vlogs require minimal back-and-forth:
1. **Chapters stay live:** Always use `MG-02` (Lower-Third Chapter Card over live footage after a soft `0.3s` fade) — never freeze/blur the whole frame into a chapter box.
2. **Outros fade cleanly to pure black:** Always use `MG-12` (no card/box — just *"Thank you so much for watching."* + *"See you in the next vlog."* in matching `Newsreader` + `DMSans` fonts) with `FX-05` (`5.1s` gradual `qsin` music fade-out).
3. **Visualize concrete mentions automatically:**
   - Things bought / packed / listed → `MG-08` (Numbered Item List) + `SFX-01`.
   - Errands / tasks done vs pending → `MG-07` (Animated SVG Checkmark Checklist) + `SFX-04`.
   - Sports match / versus / named event → `MG-09` (Flags/Matchup Card + creative depth-masked motion passing behind Sun's head) + `SFX-01`/`SFX-02`.
   - Funny disappointment / cancelled plan / relatable self-roast → `MG-06` + `FX-01` (B&W + rain) + `SFX-05` (sad Rhodes chord), or `MG-05` (coral strikethrough), or playful `MG-03` caption (`"pretending to work :)"`).
   - Quiet study / desk B-roll montage → layer `MG-10` (Study Note Card) + brief contextual beats so the montage never feels empty.
4. **Never clip expressive word endings:** Leave `+0.15–0.25s` breathing room after punchy closing words (e.g. *"আবার!"*) and check every `xfade` boundary so transitions never chew into the next clip's first syllable.
5. **Fix AirPods Bluetooth HFP lag on v1:** Any mono `~72 kbps` iPhone clip recorded over AirPods has ~`+295 ms` raw audio lag — measure and compensate in `RAW_AUDIO_LAG_S` before rendering `v1`.
6. **Music & SFX taste:** Keep warm chillhop/jazz/lo-fi BGM (`Anything`, `Midnight Coffee`, `Way Home`) cleanly ducked under dialogue, and keep SFX subtle, organic, and `< 1.6 kHz`.

---

## Step 2: Pacing, Cuts, Transitions & Locked A/V Sync

- **CFR-locked A/V pipeline (zero lip-sync drift):**
  - Trim and normalize video + audio **together in one ffmpeg pass** per clip (`-ss <in_s> -t <dur+0.25> -i <raw>`, `fps=30,setpts=PTS-STARTPTS` paired with `aresample=async=1:first_pts=0,aformat=sample_rates=48000:channel_layouts=stereo,asetpts=PTS-STARTPTS`, `-t <dur>`, `-fps_mode cfr -r 30`).
  - Compensate `afftdn`'s `+25.0 ms` FFT latency (`atrim=start=0.025:end=<dur+0.025>,asetpts=PTS-STARTPTS`) and lock exact audio duration to exact video frame duration (`apad,atrim=0:<dur>,asetpts=PTS-STARTPTS`) on **every** clip (talk and B-roll). Assert `|v_dur - a_dur| < 0.004s` on every cut clip and section.
  - Apply voice cleanup directly on talking clips (`type="talk"` / `"portrait_talk"`). On B-roll clips (`type="broll"` / `"portrait_broll"`), **never** apply upward gain/loudnorm; use `highpass=f=95,afftdn=nr=8,volume=<room_gain>` (`0.01–0.05` when background speaker/cafe songs are present; `0.12–0.30` for ambient foley).
  - For `12–18%` talking-head punch-ins on 4K source footage, split only video (`split=2` + `trim` + `concat=n=2:v=1:a=0`) while keeping the continuous cleaned audio stream intact (`[0:a]`) for optical 4K sharpness and zero audio pops.
  - Use **paired `concat=n=2:v=1:a=1`** for hard cuts (never separate `v=1:a=0` and `v=0:a=1` chains), and pair every `xfade` transition (`0.2s` / `0.3s` / `0.5s`, preceded by `settb=1/30`) with an identical-duration `acrossfade` in the same filtergraph.
- **Workflow order (fast loop):**
  1. Run `cut.py --draft` (`640×360 ultrafast`, parallel) → watch/listen to all draft sections via `read_file` → lock every speech cut, audio-safety duck, and caption timestamp in `sections.py`.
  2. Run `cut.py` (1080p master cut, parallel + hash-cached) once cuts are locked.

---

## Step 3: Voice Cleanup, Music & Tactile SFX

- **Voice presets (ffmpeg — ZERO per-clip `loudnorm`):**
  - *Noisy fan/bedroom (`fan`):* `highpass=f=120,equalizer=f=240:width_type=h:width=160:g=-5,afftdn=nr=14,acompressor=threshold=-20dB:ratio=3:attack=8:release=110`
  - *Roadside/street (`street`):* `highpass=f=140,equalizer=f=200:width_type=h:width=150:g=-6,afftdn=nr=12,acompressor=threshold=-18dB:ratio=3.5:attack=6:release=90`
  - *Indoor desk/room (`room`):* `highpass=f=95,afftdn=nr=9,acompressor=threshold=-20dB:ratio=2.8:attack=10:release=120`
  - **Zero-latency level normalization per clip:** Measure integrated loudness of the pre-filtered clip slice with `ebur128`, then append static `volume=<clamped(-16.0 - measured)>dB,alimiter=limit=-1.5dB:attack=5:release=50` followed by `atrim=start=0.025:end=<dur+0.025>,asetpts=PTS-STARTPTS,apad,atrim=0:<dur>,asetpts=PTS-STARTPTS`. (Never use 1-pass `loudnorm` per clip — it truncates `50 ms` per clip!)
- **Music ducking & calibration:**
  - Calibrate every BGM source track to `-16 LUFS` before applying cue offsets (`-16.5 dB` relative under dialogue, `-9` to `-11.5 dB` relative in B-roll/outros).
  - Sidechain-compress BGM keyed from a speech-band filtered voice bus (`highpass=f=220,lowpass=f=3200` → `sidechaincompress=threshold=0.045:ratio=3.5:attack=18:release=260`).
  - Always use `amix=inputs=3:normalize=0:duration=first`. For final master normalization to `-14.0 LUFS`, use a **2-step zero-latency pass**: render `pre_norm_audio.wav` → measure integrated LUFS via `ebur128` → apply exact static `volume=<-14.0 - pre_lufs>dB,alimiter=limit=-1.5dB:attack=5:release=50,apad,atrim=0:<total_dur>,asetpts=PTS-STARTPTS` so `master_audio.wav` matches video duration to `0.0000s`.
- **Tactile SFX (`< 1.6 kHz`, never shrill):** Synthesize `wood_pop.wav` (`SFX-01`), `brush.wav` (`SFX-02`), `swell.wav` (`SFX-03`), `ping.wav` (`SFX-04`), and `sad_chord.wav` (`SFX-05`) into `assets/generated/sfx/` and mix at `-17` to `-21 dB`.

---

## Step 4: Visual QA, Windowed Render, Watch Gate & Delivery

1. **Lint & snapshot hero overlays before rendering:**
   - Run `hyperframes lint` on generated HTML files (`0 errors, 0 warnings`).
   - Run `hyperframes snapshot <file.html> --at ... --no-end -o assets/scratch/snaps/...` (with `BypassSandbox: true`) on representative cards (location badge, Bengali caption, step card, coral strikethrough, title/outro slate) and inspect PNGs via `read_file` to confirm `Fonts: N loaded`, clean Bengali conjuncts, contrast, and zero clipping.
2. **Render windowed overlays & composite (disk-safe & fast):**
   - Render only active overlay windows (`1.5–6s` per card/event, or short section bursts) as ProRes 4444 alpha `.mov`, composite onto the section keeping `0:a` lossless PCM (`-c:a copy`), and delete temporary `.mov` files immediately after each section.
   - Skip already-composited unchanged sections (`--skip-existing`) when doing a targeted fix on one section.
3. **Mix, export & run automated A/V sync gate (`verify_sync.py`):**
   - Join composited sections (`fade` / `fadeblack` + `acrossfade`), mix BGM + SFX + zero-latency 2-step `-14.0 LUFS` static master gain, and export `out/master_1080p.mp4` (archival YouTube master) and `out/final.mp4` (`1280×720`, `30fps` CFR, `-movflags +faststart` for `v2.video` review).
   - If only audio needs fixing after video/overlays are verified exact, support `--remux-audio-only` in `mix.py` to rebuild the exact locked audio stem and remux onto `out/master_1080p.mp4` (`-c:v copy`) + re-export `out/final.mp4` in ~2–3 min.
   - **MANDATORY `verify_sync.py` gate (do not skip — `read_file` inspects video at 1 fps and will miss 0.5–1.3s lip-sync drift!):** Run `python3 src/edit/verify_sync.py` to assert:
     1. `|video_dur - audio_dur| < 0.05s` (ideally `0.0000s`) via `ffprobe` on both `out/master_1080p.mp4` and `out/final.mp4`.
     2. Waveform cross-correlation lag of **every talking clip** in `out/final.mp4` against raw footage is within **`±25 ms`** (`< 1 frame` at 30 fps, `0 failures`).
4. **Watch the full rendered cut via `read_file`:**
   - Slice `out/final.mp4` into ~2-min `640px/15fps/64k` chunks and watch/listen to **100%** via `read_file`.
   - Verify: accurate Bengali/English captions (no invented lines), zero unapproved swears/alcohol chatter, zero clashing room music, clean montage intent, and crisp overlay legibility.
5. **Clean scratch & deliver via `v2`:**
   - Delete `assets/scratch/`.
   - Ensure `.v2ignore` excludes `assets/scratch/` and `out/master_1080p.mp4` (keeping `out/final.mp4` as the tracked render).
   - Run `v2 init` (set `assemble` + `render` in `.v2/config.json`), `v2 save` (with `-m`, `--prompt`, viewer-friendly `--change` flags, `--render out/final.mp4`), and `v2 push` as **separate standalone commands** (using `BypassSandbox: true` on `v2 push` if sandbox blocks `login.json` / network).
   - Return the `v2.video` link plus paste-ready YouTube BGM attribution credits from `bgm-library/catalog.json`.
