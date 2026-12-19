#!/usr/bin/env python3
"""Print the notes of song.toml between two song bars, and every automated
parameter's value at the start of a bar.

    python3 compositions/slack-water/tools/dump.py FIRST_BAR LAST_BAR [AT_BAR]

Notes are printed as bar.step pitch length velocity, per track. With AT_BAR,
the automation table gives each line's value at that bar's first step and
the step of its last breakpoint at or before it.
"""
import os
import sys
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))


def value_at(points, step):
    prev = points[0]
    for p in points:
        if p[0] > step:
            f = (step - prev[0]) / (p[0] - prev[0]) if p[0] != prev[0] else 1
            return prev[1] + (p[1] - prev[1]) * f, prev[0], p[0]
        prev = p
    return prev[1], prev[0], None


def main():
    first, last = int(sys.argv[1]), int(sys.argv[2])
    with open(os.path.join(HERE, "..", "song.toml"), "rb") as f:
        data = tomllib.load(f)
    lo, hi = (first - 1) * 16, last * 16
    for key, track in sorted(data.get("track", {}).items()):
        print(f"track {key}")
        for n in sorted(track.get("notes", []), key=lambda n: n[0]):
            if lo <= n[0] < hi:
                vel = n[3] if len(n) > 3 else 100
                print(f"  {int(n[0] // 16) + 1}.{n[0] % 16:g}  {n[1]}  len {n[2]:g}  vel {vel}")
    if len(sys.argv) > 3:
        at = (int(sys.argv[3]) - 1) * 16
        tables = [("fx", data.get("fx", {}).get("automation", {}))]
        tables += [(f"T{k}", t.get("automation", {})) for k, t in sorted(data.get("track", {}).items())]
        for name, table in tables:
            for param, points in sorted(table.items()):
                v, before, after = value_at(points, at)
                moving = f"moving until step {after:g}" if after is not None and before != after and \
                    value_at(points, after)[0] != v else "at rest"
                print(f"{name} {param}: {v:.2f}  (last point at step {before:g}; {moving})")


if __name__ == "__main__":
    main()
