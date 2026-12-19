#!/usr/bin/env python3
"""Level of named pitches in a window of a preview, step by step.

    python3 tools/partials.py previews/estuary.wav BAR STEP NSTEPS PITCH [PITCH ...]

BAR is a song bar. For each step of the window, prints the level of each
pitch (one Goertzel bin over that step, Hann window, dB relative to full
scale for a sine) and the window's RMS in dBFS. Positions use the side
file's `song_start`, which is about half a step late (see progress.md).
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import analyze  # noqa: E402

NAMES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def freq(name):
    n = NAMES[name[0]] + (name[1:-1].count("#") - name[1:-1].count("b")) + 12 * (int(name[-1]) + 1)
    return 440.0 * 2 ** ((n - 69) / 12)


def level(x, rate, f):
    n = len(x)
    re = im = wsum = 0.0
    for i, v in enumerate(x):
        w = 0.5 - 0.5 * math.cos(2 * math.pi * i / n)
        a = 2 * math.pi * f * i / rate
        re += v * w * math.cos(a)
        im += v * w * math.sin(a)
        wsum += w
    return 20 * math.log10(max(2 * math.hypot(re, im) / wsum, 1e-9))


def main():
    path, bar, st, count = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    pitches = sys.argv[5:]
    rate, left, right = analyze.read(path)
    peak = max(max(map(abs, left)), max(map(abs, right)), 1)
    full = 32768.0 if peak <= 32768 else float(2 ** 31) if peak > 1 << 23 else float(1 << 23)
    if peak <= 1.0:
        full = 1.0
    mono = [(a + b) / 2 / full for a, b in zip(left, right)]
    side = analyze.sidecar(path) or {}
    step = 60 / side.get("bpm", 120) / 4
    t0 = side.get("song_start", 0.0) + ((bar - side.get("first_bar", 1)) * 16 + st) * step
    print("bar.step     rms  " + "  ".join(f"{p:>6}" for p in pitches))
    for k in range(count):
        a = int((t0 + k * step) * rate)
        x = mono[a:a + int(step * rate)]
        if not x:
            break
        rms = 20 * math.log10(max(math.sqrt(sum(v * v for v in x) / len(x)), 1e-9))
        pos = st + k
        print(f"{bar + int(pos // 16):>3}.{pos % 16:<5g} {rms:6.1f}  " + "  ".join(f"{level(x, rate, freq(p)):6.1f}" for p in pitches))


if __name__ == "__main__":
    main()
