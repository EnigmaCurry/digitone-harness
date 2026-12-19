#!/usr/bin/env python3
"""Look at the samples around one position in a preview, to judge a listed click.

    python3 tools/near.py previews/eddies.wav BAR STEP

BAR and STEP as the analyzer's click list gives them (song bar, step). Prints
the largest sample-to-sample jump within 6 ms of that position, the samples
around it, and level and mean jump in 5 ms blocks from 30 ms before to 40 ms
after. A fault (a cut-off voice, a parameter step) is a single jump with
nothing new after it; a note's onset is a jump followed by a higher level.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import analyze  # noqa: E402


def main():
    path, bar, st = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rate, left, right = analyze.read(path)
    mono = [(a + b) / 2 for a, b in zip(left, right)]
    side = analyze.sidecar(path) or {}
    step = 60 / side.get("bpm", 120) / 4
    t = side.get("song_start", 0.0) + ((bar - side.get("first_bar", 1)) * 16 + st) * step
    i0 = int(t * rate)
    w = rate * 6 // 1000
    best = max(range(i0 - w, i0 + w), key=lambda i: abs(mono[i] - mono[i - 1]))
    print("rate", rate, "largest jump", round(abs(mono[best] - mono[best - 1])), "at sample", best)
    print("mono ", [round(x) for x in mono[best - 10: best + 12]])
    print("left ", [round(x) for x in left[best - 4: best + 6]])
    print("right", [round(x) for x in right[best - 4: best + 6]])
    n = rate * 5 // 1000
    print("block(5ms)  rms  mean-jump  max-jump")
    for k in range(-6, 8):
        seg = mono[best + k * n: best + (k + 1) * n]
        d = [abs(seg[j] - seg[j - 1]) for j in range(1, len(seg))]
        print(f"{k:5d} {round(math.sqrt(sum(x * x for x in seg) / len(seg))):8d} {round(sum(d) / len(d)):7d} {round(max(d)):7d}")


if __name__ == "__main__":
    main()
