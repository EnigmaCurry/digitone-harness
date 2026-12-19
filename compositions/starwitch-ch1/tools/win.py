#!/usr/bin/env python3
"""Measure windows of a preview recording, bar by bar, the way the stage is judged.

    tools/win.py previews/audition.wav [A-B ...] [--step N]

Each window is a range of bars of the recording's own score, counted from 1
(`5-8`), or with fractions (`5.5-6`); with no ranges, every bar. Printed per
window, in dBFS as recorded: peak, the level of everything (`all`), below
300 Hz (`low`), the speech band 300 Hz to 3.4 kHz (`speech`, the same
filter the "under voice" check uses), above 3.4 kHz (`air`), and left minus
right. `under` is how far the speech band would lie below the narrator's
speech (-26.1 dBFS) with the music mixed at -12 dB; the stage needs 6.

Needs ffmpeg, like narration.py.
"""
import array
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", ".."))
import analyze  # noqa: E402
import narration  # noqa: E402

VOICE, UNDERLAY = -26.1, -12
RATE = 48000


def samples(path, start, seconds, filt=None, stereo=False):
    args = ["-ss", f"{max(0.0, start):.3f}", "-t", f"{seconds:.3f}", "-i", path]
    if filt:
        args += ["-af", filt]
    raw = narration.ffmpeg(args + ["-vn", "-ac", "2" if stereo else "1", "-ar", str(RATE), "-f", "s16le", "-"],
                           capture=True)
    return array.array("h", raw[:len(raw) // 2 * 2])


def db(data):
    if not len(data):
        return -99.0
    p = sum(x * x for x in data) / len(data) / 32768 ** 2
    return 10 * math.log10(p) if p > 0 else -99.0


def main():
    args = [a for a in sys.argv[1:]]
    path = args.pop(0)
    side = analyze.sidecar(path) or {}
    bar = 60 / side.get("bpm", 120) * side.get("beats_per_bar", 2)
    if "bar_seconds" in side:
        bar = side["bar_seconds"]
    off = side.get("song_start", 0.0)
    first = side.get("first_bar", 1)
    spans = []
    for a in args:
        lo, hi = a.split("-")
        spans.append((float(lo), float(hi)))
    if not spans:
        spans = [(b, b) for b in range(first, first + side.get("bars", 16))]
    lo_f, hi_f = narration.BAND
    print(f"{'bars':>11} {'peak':>6} {'all':>6} {'low':>6} {'speech':>6} {'air':>6} {'L-R':>5} {'under':>6}")
    for a, b in spans:
        t0 = off + (a - first) * bar
        n = (b - a + 1) * bar if b == int(b) else (b - a) * bar
        st = samples(path, t0, n, stereo=True)
        left, right = st[0::2], st[1::2]
        peak = max((abs(x) for x in st), default=0)
        peak = 20 * math.log10(peak / 32768) if peak else -99.0
        full = db(samples(path, t0, n))
        low = db(samples(path, t0, n, f"lowpass=f={lo_f}:p=2"))
        sp = db(samples(path, t0, n, f"highpass=f={lo_f}:p=2,lowpass=f={hi_f}:p=2"))
        air = db(samples(path, t0, n, f"highpass=f={hi_f}:p=2"))
        under = VOICE - (sp + UNDERLAY)
        print(f"{a:5g}-{b:<5g} {peak:6.1f} {full:6.1f} {low:6.1f} {sp:6.1f} {air:6.1f} {db(left) - db(right):5.1f} {under:6.1f}")


if __name__ == "__main__":
    main()
