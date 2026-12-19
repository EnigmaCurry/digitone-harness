#!/usr/bin/env python3
"""Count the analyzer's "flat-topped runs" per bar of a preview recording.

    tools/flat.py previews/audition.wav

The analyzer counts 5 or more nearly equal samples above 6000 (-14.7 dBFS).
The crest of a clean sine below about 100 Hz does that too, so a loud sub
is reported as clipping. This shows which bars the runs are in.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import analyze  # noqa: E402

path = sys.argv[1]
rate, left, right = analyze.read(path)
side = analyze.sidecar(path) or {}
bar = int(rate * 60 / side.get("bpm", 120) * 4)
off = int(side.get("song_start", 0) * rate)
out = []
for i in range(off, len(left), bar):
    n = analyze.flat_tops(left[i:i + bar]) + analyze.flat_tops(right[i:i + bar])
    if n:
        out.append(f"bar {(i - off) // bar + 1}: {n}")
print(", ".join(out) or "no flat-topped runs")
