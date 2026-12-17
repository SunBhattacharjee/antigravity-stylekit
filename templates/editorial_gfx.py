"""Windowed / event-only HyperFrames 1920x1080 transparent overlay HTML generator for vlog-4-v2 (v2).

New v2 editorial components:
- `chapter` (`style="lower_third"`): sleek bottom-left live-footage lower-third chapter card
  (replaces full-screen blurred freeze-frame holds).
- `sad_cancel`: subtle dark vignette + animated melancholy rain streaks + warm-paper
  "INTERNAL MONOLOGUE / RIP Morning Coffee" card for the funny coffee-cancel beat.
- `todo_card`: animated evening checklist card with SVG checkmark stroke draw-in
  ("Bike battery — DONE", "Tuition — DONE") and pulsing "Food — IN PROGRESS" badge.
- `study_note`: clean top-right study session focus card for the desk montage.
"""

from __future__ import annotations

import html
import json
import subprocess
from pathlib import Path

from sections import FPS, HEIGHT, PALETTE, SECTIONS, WIDTH, compute_section_timeline

PROJECT_DIR = Path(__file__).resolve().parents[2]
GFX_DIR = PROJECT_DIR / "src" / "graphics"
SCRATCH_DIR = PROJECT_DIR / "assets" / "scratch"
SECS_DIR = SCRATCH_DIR / "sections"
MANIFEST_PATH = SCRATCH_DIR / "overlay_windows.json"


def section_actual_dur(sec: dict) -> float:
    mkv = SECS_DIR / f"{sec['id']}.mkv"
    if mkv.exists():
        p = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(mkv)],
            capture_output=True, text=True, check=True,
        )
        return round(float(json.loads(p.stdout)["format"]["duration"]), 4)
    return compute_section_timeline(sec)[1]


def build_font_css() -> str:
    return """
@font-face {
  font-family: 'Newsreader';
  src: url('fonts/Newsreader.ttf') format('truetype');
  font-weight: 200 800;
  font-style: normal;
  font-display: block;
}
@font-face {
  font-family: 'DMSans';
  src: url('fonts/DMSans.ttf') format('truetype');
  font-weight: 200 800;
  font-style: normal;
  font-display: block;
}
@font-face {
  font-family: 'HankenGrotesk';
  src: url('fonts/HankenGrotesk.ttf') format('truetype');
  font-weight: 300 800;
  font-style: normal;
  font-display: block;
}
@font-face {
  font-family: 'AnekBangla';
  src: url('fonts/AnekBangla.ttf') format('truetype');
  font-weight: 300 800;
  font-style: normal;
  font-display: block;
}
@font-face {
  font-family: 'HindSiliguri';
  src: url('fonts/HindSiliguri-Medium.ttf') format('truetype');
  font-weight: 500;
  font-style: normal;
  font-display: block;
}
@font-face {
  font-family: 'HindSiliguri';
  src: url('fonts/HindSiliguri-SemiBold.ttf') format('truetype');
  font-weight: 600;
  font-style: normal;
  font-display: block;
}
@font-face {
  font-family: 'HindSiliguri';
  src: url('fonts/HindSiliguri-Bold.ttf') format('truetype');
  font-weight: 700;
  font-style: normal;
  font-display: block;
}
"""


def build_base_css() -> str:
    return f"""
{build_font_css()}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: {WIDTH}px;
  height: {HEIGHT}px;
  background: transparent !important;
  overflow: hidden;
  -webkit-font-smoothing: antialiased;
}}
#root {{
  position: relative;
  width: {WIDTH}px;
  height: {HEIGHT}px;
  background: transparent;
  font-family: 'DMSans', 'AnekBangla', 'HindSiliguri', sans-serif;
}}

/* Caption pill */
.cap-wrap {{
  position: absolute;
  left: 50%;
  bottom: 62px;
  transform: translateX(-50%);
  max-width: 1180px;
  opacity: 0;
  pointer-events: none;
}}
.cap-pill {{
  background: rgba(25, 23, 21, 0.84);
  color: {PALETTE['paper']};
  border: 1px solid rgba(250, 247, 242, 0.14);
  border-radius: 14px;
  padding: 13px 30px;
  font-family: 'DMSans', 'AnekBangla', 'HindSiliguri', sans-serif;
  font-size: 30px;
  font-weight: 500;
  line-height: 1.42;
  text-align: center;
  box-shadow: 0 14px 34px rgba(15, 13, 11, 0.30);
  white-space: normal;
}}

/* Callout punch card */
.callout-wrap {{
  position: absolute;
  left: 50%;
  bottom: 78px;
  transform: translateX(-50%);
  max-width: 1220px;
  opacity: 0;
}}
.callout-card {{
  background: rgba(250, 247, 242, 0.96);
  color: {PALETTE['ink']};
  border-left: 5px solid {PALETTE['accent']};
  border-radius: 12px;
  padding: 15px 30px;
  font-family: 'DMSans', 'AnekBangla', 'HindSiliguri', sans-serif;
  font-size: 32px;
  font-weight: 700;
  line-height: 1.35;
  box-shadow: 0 18px 42px rgba(15, 13, 11, 0.26);
  white-space: normal;
  text-align: center;
}}

/* Top-right Fact Check / Editorial Coral Strikethrough Card */
.fc-card {{
  position: absolute;
  top: 56px;
  right: 64px;
  max-width: 540px;
  background: rgba(250, 247, 242, 0.96);
  color: {PALETTE['ink']};
  border: 1px solid {PALETTE['rule']};
  border-radius: 14px;
  padding: 18px 26px;
  box-shadow: 0 18px 44px rgba(15, 13, 11, 0.22);
  opacity: 0;
}}
.fc-badge {{
  font-family: 'HankenGrotesk', 'DMSans', sans-serif;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: {PALETTE['accent']};
  margin-bottom: 6px;
}}
.fc-strike-row {{
  position: relative;
  display: inline-block;
  font-family: 'DMSans', 'AnekBangla', 'HindSiliguri', sans-serif;
  font-size: 25px;
  font-weight: 600;
  color: {PALETTE['ink_muted']};
  white-space: nowrap;
}}
.fc-strike-bar {{
  position: absolute;
  left: -4px;
  right: -4px;
  top: 56%;
  height: 3px;
  background: {PALETTE['strike']};
  border-radius: 2px;
  transform: scaleX(0);
  transform-origin: left center;
}}
.fc-note {{
  font-family: 'Newsreader', 'DMSans', serif;
  font-size: 24px;
  font-weight: 500;
  color: {PALETTE['ink']};
  margin-top: 6px;
}}

/* Top-left Step Marker */
.step-card {{
  position: absolute;
  top: 56px;
  left: 64px;
  display: flex;
  align-items: center;
  gap: 16px;
  background: rgba(250, 247, 242, 0.96);
  color: {PALETTE['ink']};
  border: 1px solid {PALETTE['rule']};
  border-radius: 13px;
  padding: 14px 24px;
  box-shadow: 0 14px 36px rgba(15, 13, 11, 0.18);
  opacity: 0;
}}
.step-num {{
  font-family: 'Newsreader', serif;
  font-size: 38px;
  font-weight: 600;
  line-height: 1;
  color: {PALETTE['accent']};
}}
.step-meta {{
  display: flex;
  flex-direction: column;
  gap: 2px;
}}
.step-label {{
  font-family: 'HankenGrotesk', 'DMSans', sans-serif;
  font-size: 16px;
  font-weight: 700;
  letter-spacing: 0.10em;
  text-transform: uppercase;
  color: {PALETTE['ink']};
}}
.step-sub {{
  font-family: 'DMSans', sans-serif;
  font-size: 16px;
  font-weight: 400;
  color: {PALETTE['ink_muted']};
}}

/* Top-right Study Session Editorial Note Card */
.study-card {{
  position: absolute;
  top: 56px;
  right: 64px;
  max-width: 500px;
  background: rgba(250, 247, 242, 0.95);
  color: {PALETTE['ink']};
  border: 1px solid {PALETTE['rule']};
  border-left: 4px solid {PALETTE['accent']};
  border-radius: 12px;
  padding: 16px 24px;
  box-shadow: 0 16px 38px rgba(15, 13, 11, 0.20);
  opacity: 0;
}}
.study-title {{
  font-family: 'Newsreader', serif;
  font-size: 27px;
  font-weight: 600;
  color: {PALETTE['ink']};
  line-height: 1.2;
}}
.study-sub {{
  font-family: 'DMSans', sans-serif;
  font-size: 16px;
  color: {PALETTE['ink_muted']};
  margin-top: 4px;
}}

/* Top-left Location Stamp */
.loc-wrap {{
  position: absolute;
  top: 56px;
  left: 64px;
  background: rgba(25, 23, 21, 0.74);
  border: 1px solid rgba(250, 247, 242, 0.14);
  border-left: 4px solid {PALETTE['accent']};
  border-radius: 0 10px 10px 0;
  padding: 10px 20px 10px 16px;
  box-shadow: 0 12px 28px rgba(15, 13, 11, 0.24);
  opacity: 0;
}}
.loc-kicker {{
  font-family: 'HankenGrotesk', 'DMSans', sans-serif;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: {PALETTE['accent']};
  margin-bottom: 2px;
}}
.loc-place {{
  font-family: 'Newsreader', serif;
  font-size: 27px;
  font-weight: 500;
  color: {PALETTE['paper']};
}}

/* Bottom-left Lower-Third Editorial Chapter Card (over live footage, no full-screen blur) */
.lt-wrap {{
  position: absolute;
  left: 64px;
  bottom: 74px;
  background: rgba(25, 23, 21, 0.80);
  border: 1px solid rgba(250, 247, 242, 0.14);
  border-left: 5px solid {PALETTE['accent']};
  border-radius: 0 14px 14px 0;
  padding: 20px 34px 20px 26px;
  box-shadow: 0 18px 46px rgba(10, 9, 8, 0.34);
  max-width: 760px;
  opacity: 0;
}}
.lt-kicker {{
  font-family: 'HankenGrotesk', 'DMSans', sans-serif;
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: {PALETTE['accent']};
  margin-bottom: 6px;
}}
.lt-title {{
  font-family: 'Newsreader', serif;
  font-size: 44px;
  font-weight: 500;
  line-height: 1.1;
  letter-spacing: -0.015em;
  color: {PALETTE['paper']};
}}
.lt-rule {{
  width: 56px;
  height: 2.5px;
  background: {PALETTE['accent']};
  margin: 11px 0 9px;
  transform: scaleX(0);
  transform-origin: left center;
}}
.lt-sub {{
  font-family: 'DMSans', sans-serif;
  font-size: 18px;
  font-weight: 400;
  color: rgba(250, 247, 242, 0.82);
}}

/* Sad-inside Coffee Cancel Gag Overlay */
.sad-vig {{
  position: absolute;
  inset: 0;
  background: radial-gradient(ellipse at center, rgba(15, 13, 12, 0.0) 38%, rgba(12, 11, 10, 0.68) 100%);
  opacity: 0;
  pointer-events: none;
}}
.sad-rain {{
  position: absolute;
  inset: 0;
  overflow: hidden;
  opacity: 0;
  pointer-events: none;
}}
.rain-line {{
  position: absolute;
  width: 2px;
  height: 76px;
  background: linear-gradient(to bottom, rgba(250, 247, 242, 0), rgba(250, 247, 242, 0.42), rgba(250, 247, 242, 0));
  border-radius: 2px;
}}
.sad-card {{
  position: absolute;
  top: 64px;
  right: 64px;
  background: rgba(25, 23, 21, 0.88);
  color: {PALETTE['paper']};
  border: 1px solid rgba(250, 247, 242, 0.22);
  border-left: 4px solid {PALETTE['accent']};
  border-radius: 12px;
  padding: 18px 28px;
  box-shadow: 0 22px 48px rgba(0, 0, 0, 0.42);
  opacity: 0;
}}
.sad-badge {{
  font-family: 'HankenGrotesk', 'DMSans', sans-serif;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: {PALETTE['accent']};
  margin-bottom: 6px;
}}
.sad-title {{
  font-family: 'Newsreader', serif;
  font-size: 32px;
  font-weight: 500;
  color: {PALETTE['paper']};
}}
.sad-sub {{
  font-family: 'DMSans', sans-serif;
  font-size: 17px;
  font-style: italic;
  color: rgba(250, 247, 242, 0.72);
  margin-top: 4px;
}}

/* Animated Evening To-Do Checklist Card (Top-Right) */
.todo-card {{
  position: absolute;
  top: 56px;
  right: 64px;
  width: 410px;
  background: rgba(250, 247, 242, 0.96);
  color: {PALETTE['ink']};
  border: 1px solid {PALETTE['rule']};
  border-radius: 16px;
  padding: 20px 26px 22px;
  box-shadow: 0 20px 50px rgba(15, 13, 11, 0.30);
  opacity: 0;
}}
.todo-head {{
  font-family: 'HankenGrotesk', 'DMSans', sans-serif;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: {PALETTE['accent']};
  padding-bottom: 12px;
  margin-bottom: 12px;
  border-bottom: 1px solid {PALETTE['rule']};
}}
.todo-row {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 9px 0;
  opacity: 0;
}}
.todo-left {{
  display: flex;
  align-items: center;
  gap: 13px;
}}
.todo-box {{
  width: 26px;
  height: 26px;
  border-radius: 7px;
  border: 2px solid {PALETTE['accent']};
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(217, 119, 87, 0.08);
  flex-shrink: 0;
}}
.todo-box-prog {{
  border-color: #C88A2B;
  background: rgba(200, 138, 43, 0.14);
}}
.todo-dot {{
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #C88A2B;
}}
.todo-label {{
  font-family: 'DMSans', sans-serif;
  font-size: 22px;
  font-weight: 600;
  color: {PALETTE['ink']};
}}
.todo-pill-done {{
  font-family: 'HankenGrotesk', sans-serif;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.10em;
  text-transform: uppercase;
  color: #2E6F4E;
  background: rgba(46, 111, 78, 0.12);
  padding: 4px 10px;
  border-radius: 999px;
}}
.todo-pill-prog {{
  font-family: 'HankenGrotesk', sans-serif;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.10em;
  text-transform: uppercase;
  color: #9C6314;
  background: rgba(200, 138, 43, 0.18);
  padding: 4px 10px;
  border-radius: 999px;
}}

/* Centered Full-Frame Paper Card (Opening Title) */
.slate-wrap {{
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
}}

/* Minimal Faded Black Outro (No Card, Matching Newsreader + DMSans Fonts) */
.black-outro-bg {{
  position: absolute;
  inset: 0;
  background: #000000;
  opacity: 0;
}}
.black-outro-text {{
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 0 120px;
}}
.black-outro-line1 {{
  font-family: 'Newsreader', serif;
  font-size: 56px;
  font-weight: 500;
  line-height: 1.18;
  letter-spacing: -0.015em;
  color: {PALETTE['paper']};
  opacity: 0;
}}
.black-outro-line2 {{
  font-family: 'DMSans', sans-serif;
  font-size: 26px;
  font-weight: 400;
  color: rgba(250, 247, 242, 0.80);
  margin-top: 16px;
  letter-spacing: 0.01em;
  opacity: 0;
}}

/* Top-right Home Gym Gear List Card */
.gear-card {{
  position: absolute;
  top: 56px;
  right: 64px;
  width: 420px;
  background: rgba(250, 247, 242, 0.96);
  color: {PALETTE['ink']};
  border: 1px solid {PALETTE['rule']};
  border-radius: 16px;
  padding: 20px 26px 22px;
  box-shadow: 0 20px 48px rgba(15, 13, 11, 0.24);
  opacity: 0;
}}
.gear-head {{
  font-family: 'HankenGrotesk', 'DMSans', sans-serif;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: {PALETTE['accent']};
  padding-bottom: 11px;
  margin-bottom: 12px;
  border-bottom: 1px solid {PALETTE['rule']};
}}
.gear-row {{
  display: flex;
  align-items: flex-start;
  gap: 14px;
  padding: 8px 0;
  opacity: 0;
}}
.gear-num {{
  font-family: 'Newsreader', serif;
  font-size: 28px;
  font-weight: 600;
  line-height: 1.05;
  color: {PALETTE['accent']};
  min-width: 34px;
}}
.gear-name {{
  font-family: 'DMSans', sans-serif;
  font-size: 22px;
  font-weight: 700;
  color: {PALETTE['ink']};
  line-height: 1.2;
}}
.gear-sub {{
  font-family: 'DMSans', sans-serif;
  font-size: 15px;
  color: {PALETTE['ink_muted']};
  margin-top: 2px;
}}

/* FIFA Brazil vs Japan Matchup Card + Animated Football Behind Head */
.fifa-card {{
  position: absolute;
  top: 56px;
  left: 64px;
  background: rgba(25, 23, 21, 0.84);
  border: 1px solid rgba(250, 247, 242, 0.16);
  border-left: 4px solid {PALETTE['accent']};
  border-radius: 0 14px 14px 0;
  padding: 16px 26px 18px;
  box-shadow: 0 18px 46px rgba(10, 9, 8, 0.34);
  opacity: 0;
}}
.fifa-badge {{
  font-family: 'HankenGrotesk', 'DMSans', sans-serif;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: {PALETTE['accent']};
  margin-bottom: 10px;
}}
.fifa-teams {{
  display: flex;
  align-items: center;
  gap: 16px;
}}
.fifa-side {{
  display: flex;
  align-items: center;
  gap: 10px;
  opacity: 0;
}}
.fifa-code {{
  font-family: 'Newsreader', serif;
  font-size: 32px;
  font-weight: 600;
  color: {PALETTE['paper']};
  letter-spacing: 0.02em;
}}
.fifa-vs {{
  font-family: 'HankenGrotesk', sans-serif;
  font-size: 13px;
  font-weight: 800;
  letter-spacing: 0.12em;
  color: {PALETTE['paper']};
  background: {PALETTE['accent']};
  padding: 4px 10px;
  border-radius: 999px;
  opacity: 0;
}}
.fifa-flag {{
  width: 48px;
  height: 32px;
  border-radius: 4px;
  overflow: hidden;
  box-shadow: 0 3px 10px rgba(0, 0, 0, 0.32);
  flex-shrink: 0;
}}
.fifa-stage {{
  position: absolute;
  inset: 0;
  pointer-events: none;
}}
.slate-card {{
  background: rgba(250, 247, 242, 0.97);
  color: {PALETTE['ink']};
  border: 1px solid {PALETTE['rule']};
  border-radius: 18px;
  padding: 46px 72px;
  text-align: center;
  max-width: 1340px;
  box-shadow: 0 28px 68px rgba(15, 13, 11, 0.34);
}}
.slate-kicker {{
  font-family: 'HankenGrotesk', 'DMSans', sans-serif;
  font-size: 15px;
  font-weight: 700;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: {PALETTE['accent']};
  margin-bottom: 12px;
}}
.slate-title {{
  font-family: 'Newsreader', serif;
  font-size: 62px;
  font-weight: 500;
  line-height: 1.12;
  letter-spacing: -0.02em;
  color: {PALETTE['ink']};
}}
.slate-rule {{
  width: 68px;
  height: 3px;
  background: {PALETTE['accent']};
  margin: 18px auto 16px;
  transform: scaleX(0);
  transform-origin: center center;
}}
.slate-sub {{
  font-family: 'DMSans', sans-serif;
  font-size: 21px;
  font-weight: 400;
  color: {PALETTE['ink_muted']};
}}
"""


def collect_section_events(sec: dict, sec_dur: float) -> list[dict]:
    placed, _ = compute_section_timeline(sec)
    events: list[dict] = []

    if sec.get("chapter"):
        ch = sec["chapter"]
        ch_dur = float(ch["dur"])
        is_lt = ch.get("style", "slate") == "lower_third"
        events.append({
            "kind": "chapter_lt" if is_lt else "chapter",
            "t0": 0.15 if is_lt else 0.0,
            "t1": round((0.15 + ch_dur) if is_lt else ch_dur, 4),
            "payload": ch,
        })

    for card_key in ("opening_title", "outro_card"):
        if sec.get(card_key):
            cfg = sec[card_key]
            c_dur = float(cfg["dur"])
            t0 = max(0.0, round(sec_dur - c_dur, 4))
            events.append({
                "kind": card_key,
                "t0": t0,
                "t1": round(sec_dur, 4),
                "payload": cfg,
            })

    for c in placed:
        cs = c["sec_start"]
        ce = c["sec_end"]

        if c.get("loc_stamp"):
            kicker, place = c["loc_stamp"]
            t0 = round(cs + 0.25, 4)
            t1 = round(min(ce - 0.15, t0 + 3.0), 4)
            if t1 - t0 >= 0.9:
                events.append({
                    "kind": "loc_stamp",
                    "t0": t0,
                    "t1": t1,
                    "payload": {"kicker": kicker, "place": place},
                })

        for item in c.get("captions", []):
            rel_s, rel_e, payload, kind = item
            t0 = round(cs + float(rel_s), 4)
            t1 = round(min(ce, cs + float(rel_e)), 4)
            if t1 - t0 < 0.35:
                continue
            events.append({
                "kind": kind,
                "t0": t0,
                "t1": t1,
                "payload": payload,
            })

    events.sort(key=lambda e: (e["t0"], e["t1"]))
    return events


def group_events_into_windows(events: list[dict], sec_dur: float, merge_gap: float = 0.65) -> list[dict]:
    if not events:
        return []
    windows: list[dict] = []
    for ev in events:
        w0 = max(0.0, round(ev["t0"] - 0.05, 3))
        w1 = min(sec_dur, round(ev["t1"] + 0.05, 3))
        if windows and w0 <= windows[-1]["t1"] + merge_gap and (w1 - windows[-1]["t0"]) <= 12.0:
            windows[-1]["t1"] = max(windows[-1]["t1"], w1)
            windows[-1]["events"].append(ev)
        else:
            windows.append({"t0": w0, "t1": w1, "events": [ev]})
    for w in windows:
        dur_frames = max(12, int(round((w["t1"] - w["t0"]) * FPS)))
        w["dur"] = round(dur_frames / float(FPS), 4)
        w["t1"] = round(min(sec_dur, w["t0"] + w["dur"]), 4)
    return windows


def build_window_html(comp_id: str, w: dict) -> str:
    w0 = w["t0"]
    w_dur = w["dur"]
    dom_parts: list[str] = []
    anim_calls: list[str] = []
    elem_counter = 0

    def next_id(prefix: str) -> str:
        nonlocal elem_counter
        elem_counter += 1
        return f"{prefix}_{elem_counter:02d}"

    def add_fade_inout(el_id: str, lt0: float, lt1: float, y_enter: int = 12, scale_enter: float = 0.98) -> None:
        dur = max(0.4, lt1 - lt0)
        fade_in = min(0.28, dur * 0.25)
        fade_out = min(0.24, dur * 0.25)
        out_t = max(lt0 + fade_in, lt1 - fade_out)
        anim_calls.append(
            f"tl.fromTo('#{el_id}', {{opacity: 0, y: {y_enter}, scale: {scale_enter}}}, "
            f"{{opacity: 1, y: 0, scale: 1, duration: {fade_in:.3f}, ease: 'power3.out'}}, {lt0:.3f});"
        )
        anim_calls.append(
            f"tl.fromTo('#{el_id}', {{opacity: 1, y: 0}}, "
            f"{{opacity: 0, y: -6, duration: {fade_out:.3f}, ease: 'power2.in', immediateRender: false}}, {out_t:.3f});"
        )

    for ev in w["events"]:
        kind = ev["kind"]
        payload = ev["payload"]
        lt0 = max(0.0, round(ev["t0"] - w0, 4))
        lt1 = min(w_dur, round(ev["t1"] - w0, 4))

        if kind == "chapter_lt":
            sid = next_id("lt")
            dom_parts.append(f"""
            <div class="lt-wrap" id="{sid}">
              <div class="lt-kicker">{html.escape(payload['num'])}</div>
              <div class="lt-title">{html.escape(payload['title'])}</div>
              <div class="lt-rule" id="{sid}_rule"></div>
              <div class="lt-sub">{html.escape(payload['subtitle'])}</div>
            </div>""")
            anim_calls.append(
                f"tl.fromTo('#{sid}', {{opacity: 0, x: -24}}, {{opacity: 1, x: 0, duration: 0.34, ease: 'power3.out'}}, {lt0:.3f});"
            )
            anim_calls.append(
                f"tl.fromTo('#{sid}_rule', {{scaleX: 0}}, {{scaleX: 1, duration: 0.42, ease: 'power2.out'}}, {lt0 + 0.16:.3f});"
            )
            anim_calls.append(
                f"tl.fromTo('#{sid}', {{opacity: 1, x: 0}}, {{opacity: 0, x: -12, duration: 0.32, ease: 'power2.in', immediateRender: false}}, {max(lt0 + 0.5, lt1 - 0.34):.3f});"
            )

        elif kind == "chapter":
            sid = next_id("ch")
            dom_parts.append(f"""
            <div class="slate-wrap" id="{sid}">
              <div class="slate-card">
                <div class="slate-kicker">{html.escape(payload['num'])}</div>
                <div class="slate-title">{html.escape(payload['title'])}</div>
                <div class="slate-rule" id="{sid}_rule"></div>
                <div class="slate-sub">{html.escape(payload['subtitle'])}</div>
              </div>
            </div>""")
            anim_calls.append(f"tl.fromTo('#{sid}', {{opacity: 0, scale: 0.97}}, {{opacity: 1, scale: 1, duration: 0.24, ease: 'power3.out'}}, {lt0 + 0.04:.3f});")
            anim_calls.append(f"tl.fromTo('#{sid}_rule', {{scaleX: 0}}, {{scaleX: 1, duration: 0.35, ease: 'power2.out'}}, {lt0 + 0.15:.3f});")
            anim_calls.append(f"tl.fromTo('#{sid}', {{opacity: 1}}, {{opacity: 0, duration: 0.22, ease: 'power2.in', immediateRender: false}}, {max(lt0 + 0.4, lt1 - 0.24):.3f});")

        elif kind in ("opening_title", "outro_card"):
            sid = next_id(kind)
            if kind == "outro_card" and payload.get("style") == "fade_black":
                dom_parts.append(f"""
                <div class="black-outro-bg" id="{sid}_bg"></div>
                <div class="black-outro-text">
                  <div class="black-outro-line1" id="{sid}_l1">{html.escape(payload['headline'])}</div>
                  <div class="black-outro-line2" id="{sid}_l2">{html.escape(payload['sub'])}</div>
                </div>""")
                dur_o = max(1.5, lt1 - lt0)
                anim_calls.append(f"tl.fromTo('#{sid}_bg', {{opacity: 0}}, {{opacity: 1, duration: 0.48, ease: 'power2.inOut'}}, {lt0:.3f});")
                anim_calls.append(f"tl.fromTo('#{sid}_l1', {{opacity: 0, y: 12}}, {{opacity: 1, y: 0, duration: 0.65, ease: 'power3.out'}}, {lt0 + 0.55:.3f});")
                anim_calls.append(f"tl.fromTo('#{sid}_l2', {{opacity: 0, y: 10}}, {{opacity: 1, y: 0, duration: 0.60, ease: 'power3.out'}}, {lt0 + 0.95:.3f});")
                out_t = max(lt0 + 2.0, lt1 - 0.85)
                anim_calls.append(f"tl.fromTo('#{sid}_l1', {{opacity: 1}}, {{opacity: 0, duration: 0.72, ease: 'power2.in', immediateRender: false}}, {out_t:.3f});")
                anim_calls.append(f"tl.fromTo('#{sid}_l2', {{opacity: 1}}, {{opacity: 0, duration: 0.72, ease: 'power2.in', immediateRender: false}}, {out_t:.3f});")
            else:
                fade_out = 0.22 if kind == "opening_title" else 0.45
                dom_parts.append(f"""
                <div class="slate-wrap" id="{sid}">
                  <div class="slate-card">
                    <div class="slate-kicker">{html.escape(payload['kicker'])}</div>
                    <div class="slate-title">{html.escape(payload['headline'])}</div>
                    <div class="slate-rule" id="{sid}_rule"></div>
                    <div class="slate-sub">{html.escape(payload['sub'])}</div>
                  </div>
                </div>""")
                anim_calls.append(f"tl.fromTo('#{sid}', {{opacity: 0, y: 14, scale: 0.97}}, {{opacity: 1, y: 0, scale: 1, duration: 0.30, ease: 'power3.out'}}, {lt0 + 0.02:.3f});")
                anim_calls.append(f"tl.fromTo('#{sid}_rule', {{scaleX: 0}}, {{scaleX: 1, duration: 0.40, ease: 'power2.out'}}, {lt0 + 0.16:.3f});")
                anim_calls.append(f"tl.fromTo('#{sid}', {{opacity: 1}}, {{opacity: 0, duration: {fade_out:.3f}, ease: 'power2.in', immediateRender: false}}, {max(lt0 + 0.4, lt1 - fade_out - 0.03):.3f});")

        elif kind == "loc_stamp":
            lid = next_id("loc")
            dom_parts.append(f"""
            <div class="loc-wrap" id="{lid}">
              <div class="loc-kicker">{html.escape(payload['kicker'])}</div>
              <div class="loc-place">{html.escape(payload['place'])}</div>
            </div>""")
            add_fade_inout(lid, lt0, lt1, y_enter=8, scale_enter=1.0)

        elif kind == "caption":
            eid = next_id("cap")
            dom_parts.append(f'<div class="cap-wrap" id="{eid}"><div class="cap-pill">{html.escape(str(payload))}</div></div>')
            add_fade_inout(eid, lt0, lt1, y_enter=10, scale_enter=0.99)

        elif kind == "callout":
            eid = next_id("call")
            dom_parts.append(f'<div class="callout-wrap" id="{eid}"><div class="callout-card">{html.escape(str(payload))}</div></div>')
            add_fade_inout(eid, lt0, lt1, y_enter=18, scale_enter=0.95)

        elif kind == "step":
            eid = next_id("step")
            dom_parts.append(f"""
            <div class="step-card" id="{eid}">
              <div class="step-num">{html.escape(payload['num'])}</div>
              <div class="step-meta">
                <div class="step-label">{html.escape(payload['label'])}</div>
                <div class="step-sub">{html.escape(payload['sub'])}</div>
              </div>
            </div>""")
            add_fade_inout(eid, lt0, lt1, y_enter=10, scale_enter=0.97)

        elif kind == "study_note":
            eid = next_id("study")
            dom_parts.append(f"""
            <div class="study-card" id="{eid}">
              <div class="fc-badge">{html.escape(payload['badge'])}</div>
              <div class="study-title">{html.escape(payload['title'])}</div>
              <div class="study-sub">{html.escape(payload['sub'])}</div>
            </div>""")
            add_fade_inout(eid, lt0, lt1, y_enter=10, scale_enter=0.97)

        elif kind == "fact_check":
            eid = next_id("fc")
            dom_parts.append(f"""
            <div class="fc-card" id="{eid}">
              <div class="fc-badge">{html.escape(payload['badge'])}</div>
              <div class="fc-strike-row">
                <span>{html.escape(payload['strike'])}</span>
                <div class="fc-strike-bar" id="{eid}_bar"></div>
              </div>
              <div class="fc-note">→ {html.escape(payload['note'])}</div>
            </div>""")
            add_fade_inout(eid, lt0, lt1, y_enter=12, scale_enter=0.96)
            anim_calls.append(
                f"tl.fromTo('#{eid}_bar', {{scaleX: 0}}, {{scaleX: 1, duration: 0.32, ease: 'power2.out'}}, {lt0 + 0.22:.3f});"
            )

        elif kind == "sad_cancel":
            eid = next_id("sad")
            rain_xs = [160, 340, 520, 740, 980, 1220, 1460, 1690, 260, 620, 1100, 1580]
            rain_divs = "".join(
                f'<div class="rain-line" id="{eid}_r{ri}" style="left:{rx}px; top:{-90 - (ri % 4) * 140}px;"></div>'
                for ri, rx in enumerate(rain_xs)
            )
            dom_parts.append(f"""
            <div class="sad-vig" id="{eid}_vig"></div>
            <div class="sad-rain" id="{eid}_rain">{rain_divs}</div>
            <div class="sad-card" id="{eid}_card">
              <div class="sad-badge">{html.escape(payload['badge'])}</div>
              <div class="sad-title">{html.escape(payload['title'])}</div>
              <div class="sad-sub">{html.escape(payload['sub'])}</div>
            </div>""")
            dur_s = max(0.6, lt1 - lt0)
            out_t = max(lt0 + 0.25, lt1 - 0.18)
            anim_calls.append(f"tl.fromTo('#{eid}_vig', {{opacity: 0}}, {{opacity: 1, duration: 0.18, ease: 'power2.out'}}, {lt0:.3f});")
            anim_calls.append(f"tl.fromTo('#{eid}_vig', {{opacity: 1}}, {{opacity: 0, duration: 0.16, ease: 'power2.in', immediateRender: false}}, {out_t:.3f});")
            anim_calls.append(f"tl.fromTo('#{eid}_rain', {{opacity: 0}}, {{opacity: 0.85, duration: 0.20}}, {lt0:.3f});")
            anim_calls.append(f"tl.fromTo('#{eid}_rain', {{opacity: 0.85}}, {{opacity: 0, duration: 0.16, immediateRender: false}}, {out_t:.3f});")
            for ri in range(len(rain_xs)):
                anim_calls.append(
                    f"tl.fromTo('#{eid}_r{ri}', {{y: 0}}, {{y: {1220 + (ri % 3) * 140}, duration: {dur_s:.3f}, ease: 'none'}}, {lt0:.3f});"
                )
            anim_calls.append(
                f"tl.fromTo('#{eid}_card', {{opacity: 0, y: 12, scale: 0.96}}, {{opacity: 1, y: 0, scale: 1, duration: 0.24, ease: 'power3.out'}}, {lt0 + 0.04:.3f});"
            )
            anim_calls.append(
                f"tl.fromTo('#{eid}_card', {{opacity: 1, y: 0}}, {{opacity: 0, y: -6, duration: 0.16, ease: 'power2.in', immediateRender: false}}, {out_t:.3f});"
            )

        elif kind == "todo_card":
            eid = next_id("todo")
            rows_html = []
            for ri, it in enumerate(payload["items"]):
                rid = f"{eid}_row{ri}"
                if it["status"] == "done":
                    box = (
                        f'<div class="todo-box">'
                        f'<svg width="16" height="16" viewBox="0 0 16 16" fill="none">'
                        f'<path id="{rid}_chk" d="M2.5 8.5L6.3 12.2L13.5 4.2" stroke="{PALETTE["accent"]}" '
                        f'stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" '
                        f'stroke-dasharray="22" stroke-dashoffset="22" /></svg></div>'
                    )
                    pill = '<span class="todo-pill-done">DONE</span>'
                else:
                    box = f'<div class="todo-box todo-box-prog"><div class="todo-dot" id="{rid}_dot"></div></div>'
                    pill = '<span class="todo-pill-prog">IN PROGRESS</span>'
                rows_html.append(f"""
                <div class="todo-row" id="{rid}">
                  <div class="todo-left">
                    {box}
                    <span class="todo-label">{html.escape(it['label'])}</span>
                  </div>
                  {pill}
                </div>""")

            dom_parts.append(f"""
            <div class="todo-card" id="{eid}">
              <div class="todo-head">{html.escape(payload['badge'])}</div>
              {"".join(rows_html)}
            </div>""")
            add_fade_inout(eid, lt0, lt1, y_enter=14, scale_enter=0.96)
            for ri, it in enumerate(payload["items"]):
                rid = f"{eid}_row{ri}"
                rt = lt0 + float(it.get("delay", 0.35 * (ri + 1)))
                anim_calls.append(
                    f"tl.fromTo('#{rid}', {{opacity: 0, x: -10}}, {{opacity: 1, x: 0, duration: 0.24, ease: 'power2.out'}}, {rt - 0.15:.3f});"
                )
                if it["status"] == "done":
                    anim_calls.append(
                        f"tl.fromTo('#{rid}_chk', {{strokeDashoffset: 22}}, {{strokeDashoffset: 0, duration: 0.32, ease: 'power2.out'}}, {rt:.3f});"
                    )
                else:
                    anim_calls.append(
                        f"tl.fromTo('#{rid}_dot', {{scale: 0.75, opacity: 0.55}}, {{scale: 1.25, opacity: 1, duration: 0.45, repeat: 6, yoyo: true, ease: 'sine.inOut'}}, {rt:.3f});"
                    )

        elif kind == "gear_list":
            eid = next_id("gear")
            rows_html = []
            for ri, it in enumerate(payload["items"]):
                rid = f"{eid}_row{ri}"
                rows_html.append(f"""
                <div class="gear-row" id="{rid}">
                  <div class="gear-num">{html.escape(it['num'])}</div>
                  <div>
                    <div class="gear-name">{html.escape(it['name'])}</div>
                    <div class="gear-sub">{html.escape(it['sub'])}</div>
                  </div>
                </div>""")
            dom_parts.append(f"""
            <div class="gear-card" id="{eid}">
              <div class="gear-head">{html.escape(payload['badge'])}</div>
              {"".join(rows_html)}
            </div>""")
            add_fade_inout(eid, lt0, lt1, y_enter=12, scale_enter=0.97)
            for ri, it in enumerate(payload["items"]):
                rid = f"{eid}_row{ri}"
                rt = lt0 + float(it.get("delay", 0.3))
                anim_calls.append(
                    f"tl.fromTo('#{rid}', {{opacity: 0, x: -12}}, {{opacity: 1, x: 0, duration: 0.30, ease: 'power3.out'}}, {rt:.3f});"
                )

        elif kind == "fifa_match":
            eid = next_id("fifa")
            # Brazil & Japan inline crisp SVG flags + masked football arcing behind Sun's head!
            bra_svg = (
                '<svg class="fifa-flag" viewBox="0 0 48 32">'
                '<rect width="48" height="32" fill="#009C3B"/>'
                '<polygon points="24,4 43,16 24,28 5,16" fill="#FFDF00"/>'
                '<circle cx="24" cy="16" r="7" fill="#002776"/>'
                '<path d="M17.5 14.5 Q24 12.2 30.8 17.0" stroke="#FFFFFF" stroke-width="1.4" fill="none"/>'
                '</svg>'
            )
            jpn_svg = (
                '<svg class="fifa-flag" viewBox="0 0 48 32">'
                '<rect width="48" height="32" fill="#FFFFFF"/>'
                '<circle cx="24" cy="16" r="8.2" fill="#BC002D"/>'
                '</svg>'
            )
            # Soft-feathered head-occlusion mask calibrated to Sun's head position in IMG_8248 (cx=1030, cy=505)
            ball_svg = f"""
            <svg class="fifa-stage" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}">
              <defs>
                <filter id="{eid}_blur"><feGaussianBlur stdDeviation="6"/></filter>
                <mask id="{eid}_headmask">
                  <rect width="{WIDTH}" height="{HEIGHT}" fill="white"/>
                  <ellipse cx="1060" cy="465" rx="250" ry="315" fill="black" filter="url(#{eid}_blur)"/>
                  <rect x="740" y="745" width="940" height="360" rx="90" fill="black" filter="url(#{eid}_blur)"/>
                </mask>
                <filter id="{eid}_bshadow" x="-30%" y="-30%" width="160%" height="160%">
                  <feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#100E0C" flood-opacity="0.34"/>
                </filter>
              </defs>
              <g mask="url(#{eid}_headmask)">
                <path id="{eid}_arc" d="M -80 540 Q 980 310 2020 430" fill="none"
                      stroke="rgba(250,247,242,0.50)" stroke-width="4" stroke-dasharray="14 14" stroke-linecap="round" opacity="0"/>
                <g id="{eid}_ball_pos" transform="translate(-100, 540)" opacity="0">
                  <g id="{eid}_ball_spin" filter="url(#{eid}_bshadow)">
                    <circle cx="0" cy="0" r="46" fill="#FAF7F2" stroke="#191715" stroke-width="3.5"/>
                    <polygon points="0,-16 15,-5 9,13 -9,13 -15,-5" fill="#191715"/>
                    <polygon points="0,-46 11,-34 -11,-34" fill="#191715"/>
                    <polygon points="44,-14 31,-14 35,3" fill="#191715"/>
                    <polygon points="-44,-14 -31,-14 -35,3" fill="#191715"/>
                    <polygon points="27,37 15,28 32,19" fill="#191715"/>
                    <polygon points="-27,37 -15,28 -32,19" fill="#191715"/>
                    <line x1="0" y1="-16" x2="0" y2="-34" stroke="#191715" stroke-width="2.5"/>
                    <line x1="15" y1="-5" x2="31" y2="-14" stroke="#191715" stroke-width="2.5"/>
                    <line x1="-15" y1="-5" x2="-31" y2="-14" stroke="#191715" stroke-width="2.5"/>
                    <line x1="9" y1="13" x2="15" y2="28" stroke="#191715" stroke-width="2.5"/>
                    <line x1="-9" y1="13" x2="-15" y2="28" stroke="#191715" stroke-width="2.5"/>
                  </g>
                </g>
              </g>
            </svg>"""
            dom_parts.append(f"""
            {ball_svg}
            <div class="fifa-card" id="{eid}">
              <div class="fifa-badge">{html.escape(payload['badge'])}</div>
              <div class="fifa-teams">
                <div class="fifa-side" id="{eid}_bra">{bra_svg}<span class="fifa-code">{html.escape(payload['team_a'])}</span></div>
                <div class="fifa-vs" id="{eid}_vs">VS</div>
                <div class="fifa-side" id="{eid}_jpn"><span class="fifa-code">{html.escape(payload['team_b'])}</span>{jpn_svg}</div>
              </div>
            </div>""")
            add_fade_inout(eid, lt0, lt1, y_enter=12, scale_enter=0.97)
            anim_calls.append(f"tl.fromTo('#{eid}_bra', {{opacity: 0, x: -16}}, {{opacity: 1, x: 0, duration: 0.34, ease: 'power3.out'}}, {lt0 + 0.16:.3f});")
            anim_calls.append(f"tl.fromTo('#{eid}_vs', {{opacity: 0, scale: 0.6}}, {{opacity: 1, scale: 1, duration: 0.28, ease: 'back.out(1.7)'}}, {lt0 + 0.55:.3f});")
            anim_calls.append(f"tl.fromTo('#{eid}_jpn', {{opacity: 0, x: 16}}, {{opacity: 1, x: 0, duration: 0.34, ease: 'power3.out'}}, {lt0 + 0.85:.3f});")
            # Kick football along quadratic arc behind Sun's head (lt0+1.65 .. lt0+3.95)
            bt0 = lt0 + 1.65
            bdur = 2.30
            anim_calls.append(f"tl.fromTo('#{eid}_arc', {{opacity: 0}}, {{opacity: 0.85, duration: 0.35}}, {bt0:.3f});")
            anim_calls.append(f"tl.fromTo('#{eid}_arc', {{opacity: 0.85}}, {{opacity: 0, duration: 0.45, immediateRender: false}}, {bt0 + bdur - 0.35:.3f});")
            anim_calls.append(f"tl.fromTo('#{eid}_ball_pos', {{opacity: 0}}, {{opacity: 1, duration: 0.12}}, {bt0:.3f});")
            anim_calls.append(f"tl.fromTo('#{eid}_ball_pos', {{x: -100}}, {{x: 2020, duration: {bdur:.3f}, ease: 'power1.inOut'}}, {bt0:.3f});")
            anim_calls.append(f"tl.fromTo('#{eid}_ball_pos', {{y: 540}}, {{y: 395, duration: {bdur * 0.48:.3f}, ease: 'sine.out'}}, {bt0:.3f});")
            anim_calls.append(f"tl.fromTo('#{eid}_ball_pos', {{y: 395}}, {{y: 440, duration: {bdur * 0.52:.3f}, ease: 'sine.in', immediateRender: false}}, {bt0 + bdur * 0.48:.3f});")
            anim_calls.append(f"tl.fromTo('#{eid}_ball_spin', {{rotation: 0, svgOrigin: '0 0'}}, {{rotation: 780, svgOrigin: '0 0', duration: {bdur:.3f}, ease: 'none'}}, {bt0:.3f});")
            anim_calls.append(f"tl.fromTo('#{eid}_ball_pos', {{opacity: 1}}, {{opacity: 0, duration: 0.15, immediateRender: false}}, {bt0 + bdur - 0.15:.3f});")

    anim_calls.append(f"tl.to({{}}, {{duration: 0.01}}, {max(0.05, w_dur - 0.01):.4f});")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>{html.escape(comp_id)}</title>
<style>
{build_base_css()}
</style>
<script src="gsap.min.js"></script>
</head>
<body>
  <div id="root" data-composition-id="{comp_id}" data-width="{WIDTH}" data-height="{HEIGHT}" data-fps="{FPS}" data-duration="{w_dur:.4f}">
    {"".join(dom_parts)}
  </div>
  <script>
    window.__timelines = window.__timelines || {{}};
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join("    " + line for line in anim_calls)}
    window.__timelines["{comp_id}"] = tl;
  </script>
</body>
</html>
"""


def main() -> None:
    GFX_DIR.mkdir(parents=True, exist_ok=True)
    SCRATCH_DIR.mkdir(parents=True, exist_ok=True)
    for old in GFX_DIR.glob("win_*.html"):
        old.unlink()

    manifest: dict[str, list[dict]] = {}
    total_win_dur = 0.0
    total_sec_dur = 0.0

    for sec in SECTIONS:
        sec_id = sec["id"]
        sec_dur = section_actual_dur(sec)
        total_sec_dur += sec_dur
        events = collect_section_events(sec, sec_dur)
        windows = group_events_into_windows(events, sec_dur)
        sec_entries: list[dict] = []

        for idx, w in enumerate(windows):
            comp_id = f"win_{sec_id}_{idx:02d}"
            html_name = f"{comp_id}.html"
            out_html = GFX_DIR / html_name
            out_html.write_text(build_window_html(comp_id, w), encoding="utf-8")
            kinds = sorted({ev["kind"] for ev in w["events"]})
            # Pick a hero frame timestamp where the most interesting event in this window is fully visible
            ev_pick = next((e for e in w["events"] if e["kind"] in ("todo_card", "sad_cancel", "chapter_lt", "study_note", "fact_check")), w["events"][0])
            hero_t = round(max(0.25, min(w["dur"] - 0.2, ((ev_pick["t0"] + ev_pick["t1"]) * 0.55) - w["t0"])), 2)
            sec_entries.append({
                "id": comp_id,
                "html": f"src/graphics/{html_name}",
                "t0": w["t0"],
                "t1": w["t1"],
                "dur": w["dur"],
                "kinds": kinds,
                "hero_t": hero_t,
            })
            total_win_dur += w["dur"]

        manifest[sec_id] = sec_entries
        print(f"GFX {sec_id:24s} sec={sec_dur:6.2f}s  windows={len(sec_entries):2d}  render_dur={sum(e['dur'] for e in sec_entries):5.2f}s")

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"TOTAL VIDEO={total_sec_dur:.1f}s -> ACTIVE HYPERFRAMES RENDER={total_win_dur:.1f}s ({total_win_dur/max(1,total_sec_dur)*100:.0f}% of timeline)")


if __name__ == "__main__":
    main()
