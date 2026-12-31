#!/usr/bin/env python3
"""Make a quiet original background score with numpy. No samples, no licences, no cost.

    python3 pipeline/make_score.py SCORE.json OUTPUT.wav

SCORE.json:
{"total": 540.0, "seed": 7,
 "sections": [{"start": 0.0, "mood": "fog", "wind": 0.6}, {"start": 27.2, "mood": "warm"}],
 "silences": [[277.5, 279.5]]}

Moods: fog, warm, tense, grief, hope (history) and lullaby (bedtime). "wind" is 0-1.
The same seed always gives the same music; change it for each video so no two sound alike.
"silences" are moments where the music dips to a low bed, still audible. It never goes to zero.
The track is meant to sit about 20 dB under the voice; assemble_shots.py does that mix.
"""
import json
import sys
import wave
from pathlib import Path

import numpy as np

SR = 44100
# Chords as MIDI notes, then: seconds per chord, chance of a bell note per second, brightness
MOODS = {
    "fog": ([[38, 45, 50, 53], [34, 41, 50, 53], [31, 38, 46, 50], [33, 40, 45, 48]], 9.0, 0.16, 1.9),
    "warm": ([[41, 48, 57, 60], [36, 43, 52, 55], [38, 45, 53, 57], [34, 41, 50, 57]], 7.5, 0.34, 1.7),
    "tense": ([[38, 45, 50, 51], [38, 44, 50, 53], [36, 43, 48, 51], [38, 45, 48, 52]], 8.0, 0.10, 1.6),
    "grief": ([[38, 45, 53], [31, 38, 46, 53], [34, 41, 50], [33, 40, 49, 55]], 10.0, 0.18, 2.1),
    "hope": ([[34, 41, 50, 53, 60], [41, 48, 57, 60], [36, 43, 52, 62], [38, 45, 53, 57]], 7.0, 0.42, 1.6),
    "lullaby": ([[48, 55, 60, 64], [45, 52, 60, 64], [41, 48, 57, 60], [43, 50, 59, 62]], 6.0, 0.55, 2.2),
}


DIP = 0.35      # music level inside a "silences" window: about 9 dB down, never silent


def dip_gain(n, silences):
    gain = np.ones(n, np.float32)
    t = np.arange(n) / SR
    for a, b in silences:
        ramp = np.clip(np.maximum((a - t) / 0.5, (t - b) / 1.5), 0, 1)
        gain *= (DIP + (1 - DIP) * ramp).astype(np.float32)
    return gain


def hz(note):
    return 440.0 * 2 ** ((note - 69) / 12)


def swell(n, up, down):
    env = np.ones(n, np.float32)
    a, b = min(int(up * SR), n // 2), min(int(down * SR), n // 2)
    env[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    env[n - b:] = np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return env


def pad(note, n, bright, rng):
    """One soft sustained note: a few detuned partials that breathe slowly."""
    t = np.arange(n, dtype=np.float32) / SR
    out = np.zeros((n, 2), np.float32)
    for ch in (0, 1):
        for k in range(1, 7):
            f = hz(note) * k * (1 + rng.uniform(-0.0016, 0.0016))
            if f > 3200:
                break
            breathe = 1 + 0.35 * np.sin(2 * np.pi * rng.uniform(0.05, 0.16) * t + rng.uniform(0, 6.28))
            out[:, ch] += (np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28)) * breathe / k ** bright).astype(np.float32)
    return out


def bell(note, rng):
    n = int(4.5 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    tone = sum(np.sin(2 * np.pi * hz(note) * k * t) * a * np.exp(-t * d)
               for k, a, d in ((1, 1.0, 1.3), (2, 0.35, 2.2), (3.01, 0.12, 3.6)))
    tone *= np.minimum(t / 0.012, 1)
    pan = rng.uniform(0.3, 0.7)
    return np.stack([tone * (1 - pan), tone * pan], 1).astype(np.float32)


def slow_random(n, period, rng):
    """A smooth 0-1 curve that wanders, one new value every `period` seconds."""
    pts = rng.uniform(0, 1, int(n / SR / period) + 4)
    x = np.arange(n) / SR / period
    i = x.astype(int)
    f = (1 - np.cos((x - i) * np.pi)) / 2
    return (pts[i] * (1 - f) + pts[i + 1] * f).astype(np.float32)


def wind(n, rng):
    out = np.zeros((n, 2), np.float32)
    freqs = np.fft.rfftfreq(n, 1 / SR)
    for lo, hi, gain in ((140, 380, 1.0), (350, 800, 0.6), (700, 1500, 0.25)):
        centre, width = np.log((lo * hi) ** 0.5), np.log(hi / lo) / 2
        shape = np.exp(-((np.log(np.maximum(freqs, 1)) - centre) / width) ** 2)
        gusts = slow_random(n, 3.5, rng) ** 1.6
        for ch in (0, 1):
            band = np.fft.irfft(np.fft.rfft(rng.standard_normal(n)) * shape, n)
            out[:, ch] += (band / (np.abs(band).max() + 1e-9)).astype(np.float32) * gusts * gain
    return out


def reverb(x, rng, seconds=2.8, wet=0.38):
    m = int(seconds * SR)
    decay = np.exp(-np.arange(m) / SR * 2.4)
    size = 1 << (len(x) + m).bit_length()
    out = x.copy()
    for ch in (0, 1):
        ir = rng.standard_normal(m) * decay
        ir = np.convolve(ir, np.ones(12) / 12, "same")
        ir /= np.sqrt((ir ** 2).sum())
        tail = np.fft.irfft(np.fft.rfft(x[:, ch], size) * np.fft.rfft(ir, size), size)[:len(x)]
        out[:, ch] = x[:, ch] * (1 - wet) + tail.astype(np.float32) * wet
    return out


def build(spec):
    rng = np.random.default_rng(spec.get("seed", 1))
    n = int(spec["total"] * SR)
    music = np.zeros((n + 12 * SR, 2), np.float32)
    windy = np.zeros(n, np.float32)
    secs = spec["sections"]
    for s, end in zip(secs, [x["start"] for x in secs[1:]] + [spec["total"]]):
        chords, length, bells, bright = MOODS[s["mood"]]
        t, i = s["start"], 0
        while t < end - 0.5:
            span = min(length * rng.uniform(0.92, 1.1), end - t)
            count = int((span + 2.5) * SR)
            env = swell(count, 2.5, 2.8)[:, None]
            at = int(t * SR)
            for note in chords[i % len(chords)]:
                part = pad(note, count, bright, rng) * env * 0.10
                stop = min(at + count, len(music))
                music[at:stop] += part[:stop - at]
            for sec in np.arange(0.8, span, 1.0):
                if rng.random() < bells:
                    ring = bell(rng.choice(chords[i % len(chords)][1:]) + 24, rng) * rng.uniform(0.04, 0.09)
                    b = at + int((sec + rng.uniform(0, 0.6)) * SR)
                    stop = min(b + len(ring), len(music))
                    if stop > b:
                        music[b:stop] += ring[:stop - b]
            t += span
            i += 1
        a, b = int(s["start"] * SR), int(end * SR)
        windy[a:b] = s.get("wind", 0.0)
    smooth = 2 * SR
    windy = np.convolve(np.pad(windy, (smooth // 2, smooth // 2), "edge")[::50], np.ones(smooth // 50) / (smooth // 50), "same")
    windy = np.interp(np.arange(n), np.arange(len(windy)) * 50 - smooth // 2, windy).astype(np.float32)
    music = reverb(music[:n], rng)
    music /= np.abs(music).max() + 1e-9
    mix = music * 0.8
    if windy.max() > 0:
        mix = mix + wind(n, rng) * windy[:, None] * 0.55
    gain = dip_gain(n, spec.get("silences", []))
    mix *= gain[:, None]
    mix *= swell(n, 1.5, 3.5)[:, None]
    return mix / (np.abs(mix).max() + 1e-9) * 0.7


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    mix = build(json.loads(Path(sys.argv[1]).read_text()))
    with wave.open(sys.argv[2], "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype("<i2").tobytes())
    print(f"Wrote {sys.argv[2]} ({len(mix) / SR:.1f}s)")


if __name__ == "__main__":
    main()
