#!/usr/bin/env python3
"""Print every click the analyzer finds in a preview, one bar per line.

    python3 tools/clicks.py previews/eddies.wav

The analyzer's report prints only the first eight. Positions are bar and
step as the report gives them (song bars; notes arrive up to half a step
early or late against the grid, see instruments.md).
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import analyze  # noqa: E402


def main():
    path = sys.argv[1]
    side = analyze.sidecar(path) or {}
    keys = ("bpm", "steps_per_beat", "beats_per_bar", "offset", "first_bar", "sections")
    kw = {}
    if "bpm" in side:
        kw["bpm"] = side["bpm"]
    if "song_start" in side:
        kw["offset"] = side["song_start"]
    if "first_bar" in side:
        kw["first_bar"] = side["first_bar"]
    try:
        m = analyze.measure(path, **kw)
    except TypeError:
        print("side file keys:", json.dumps(side)[:400], "accepted:", keys)
        raise
    by_bar = {}
    for c in m["clicks"]:
        by_bar.setdefault(c["bar"], []).append(c["step"])
    for b in sorted(by_bar):
        print(f"bar {b:3d}: " + " ".join(f"{s:5.2f}" for s in by_bar[b]))
    print(len(m["clicks"]), "clicks")


if __name__ == "__main__":
    main()
