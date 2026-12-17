"""Synthesize warm, organic, < 1.6 kHz tactile SFX into assets/generated/sfx/."""
import math
import os
import random
import struct
import wave
from pathlib import Path

SR = 48000
PROJECT_DIR = Path(__file__).resolve().parents[2]


def write_wav(path: str, samples: list[float]) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    peak = max((abs(s) for s in samples), default=1.0)
    scale = 0.88 / peak if peak > 0.88 else 1.0
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        buf = bytearray()
        for s in samples:
            v = max(-32767, min(32767, int(s * scale * 32767.0)))
            buf.extend(struct.pack("<h", v))
        wf.writeframes(bytes(buf))


def one_pole_lpf(samples: list[float], cutoff_hz: float) -> list[float]:
    rc = 1.0 / (2.0 * math.pi * cutoff_hz)
    dt = 1.0 / SR
    alpha = dt / (rc + dt)
    out = []
    y = 0.0
    for x in samples:
        y = y + alpha * (x - y)
        out.append(y)
    return out


def gen_wood_pop(path: str) -> None:
    """Soft muted wooden tap/pop (< 950 Hz), ~120ms."""
    dur = 0.12
    n = int(SR * dur)
    out = []
    phase = 0.0
    for i in range(n):
        t = i / SR
        freq = 210.0 + 350.0 * math.exp(-t / 0.018)
        phase += 2.0 * math.pi * freq / SR
        env = math.exp(-t / 0.022) * (1.0 - math.exp(-t / 0.002))
        body = math.sin(phase) + 0.35 * math.sin(phase * 1.48)
        out.append(body * env * 0.8)
    out = one_pole_lpf(one_pole_lpf(out, 1100.0), 1100.0)
    write_wav(path, out)


def gen_brush(path: str) -> None:
    """Warm marker/felt brush swoosh (< 1.4 kHz), ~260ms."""
    dur = 0.26
    n = int(SR * dur)
    rng = random.Random(42)
    raw = []
    for i in range(n):
        t = i / SR
        env = math.sin(math.pi * min(1.0, t / dur)) ** 1.6
        noise = rng.uniform(-1.0, 1.0)
        tone = 0.25 * math.sin(2.0 * math.pi * (340.0 + 180.0 * (t / dur)) * t)
        raw.append((noise * 0.65 + tone) * env)
    lpf = one_pole_lpf(one_pole_lpf(raw, 1150.0), 1150.0)
    slow = one_pole_lpf(lpf, 160.0)
    out = [(a - b) * 0.9 for a, b in zip(lpf, slow)]
    write_wav(path, out)


def gen_swell(path: str) -> None:
    """Warm soft air/sub-chord swell (< 900 Hz), ~780ms."""
    dur = 0.78
    n = int(SR * dur)
    rng = random.Random(7)
    raw = []
    for i in range(n):
        t = i / SR
        x = t / dur
        env = (math.sin(math.pi * x) ** 1.8) * math.exp(-max(0.0, x - 0.55) * 2.2)
        pad = (
            0.55 * math.sin(2.0 * math.pi * 196.0 * t)
            + 0.35 * math.sin(2.0 * math.pi * 293.66 * t)
            + 0.18 * math.sin(2.0 * math.pi * 392.0 * t)
            + 0.22 * rng.uniform(-1.0, 1.0)
        )
        raw.append(pad * env)
    out = one_pole_lpf(one_pole_lpf(raw, 850.0), 850.0)
    write_wav(path, out)


def gen_ping(path: str) -> None:
    """Gentle warm marimba/bell highlight (< 1.4 kHz, never shrill), ~280ms."""
    dur = 0.28
    n = int(SR * dur)
    out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-t / 0.065) * (1.0 - math.exp(-t / 0.003))
        sig = (
            0.65 * math.sin(2.0 * math.pi * 523.25 * t)
            + 0.35 * math.sin(2.0 * math.pi * 392.0 * t)
            + 0.15 * math.sin(2.0 * math.pi * 1046.5 * t) * math.exp(-t / 0.025)
        )
        out.append(sig * env)
    out = one_pole_lpf(out, 1300.0)
    write_wav(path, out)


def gen_sad_chord(path: str) -> None:
    """Comedic warm melancholy descending minor Rhodes sigh (< 1.1 kHz), ~1.65s."""
    dur = 1.65
    n = int(SR * dur)
    out = []
    # Gentle descending lament: E4 -> Eb4 -> D4 -> C4 over warm A2+C3 minor bed
    notes = [
        (0.00, 0.38, 329.63),  # E4
        (0.36, 0.38, 311.13),  # Eb4
        (0.72, 0.40, 293.66),  # D4
        (1.08, 0.57, 261.63),  # C4 (slightly droopy vibrato)
    ]
    for i in range(n):
        t = i / SR
        sig = 0.0
        # Soft low A minor pad underneath
        pad_env = (1.0 - math.exp(-t / 0.08)) * math.exp(-max(0.0, t - 0.9) / 0.38)
        sig += 0.28 * pad_env * (
            math.sin(2.0 * math.pi * 110.0 * t)
            + 0.65 * math.sin(2.0 * math.pi * 130.81 * t)
            + 0.45 * math.sin(2.0 * math.pi * 164.81 * t)
        )
        for st, nd, freq in notes:
            if st <= t < st + nd:
                lt = t - st
                env = (1.0 - math.exp(-lt / 0.015)) * math.exp(-lt / (nd * 0.65))
                # Subtle mournful pitch droop on the final note
                droop = 1.0 - 0.028 * (lt / nd) if freq < 270 else 1.0
                f = freq * droop
                tone = (
                    0.75 * math.sin(2.0 * math.pi * f * lt)
                    + 0.25 * math.sin(2.0 * math.pi * f * 2.0 * lt) * math.exp(-lt / 0.09)
                )
                sig += 0.55 * env * tone
        out.append(sig)
    out = one_pole_lpf(one_pole_lpf(out, 1050.0), 1050.0)
    write_wav(path, out)


def generate_all(out_dir: str | None = None) -> None:
    target = out_dir or str(PROJECT_DIR / "assets" / "generated" / "sfx")
    os.makedirs(target, exist_ok=True)
    gen_wood_pop(os.path.join(target, "wood_pop.wav"))
    gen_brush(os.path.join(target, "brush.wav"))
    gen_swell(os.path.join(target, "swell.wav"))
    gen_ping(os.path.join(target, "ping.wav"))
    gen_sad_chord(os.path.join(target, "sad_chord.wav"))
    print("Generated tactile SFX (< 1.6 kHz) in", target)


if __name__ == "__main__":
    generate_all()
