#!/usr/bin/env python3
"""Like tools/voices.py, but with envelope values given on the command line
instead of each track's starting ones (the build's estimate does not follow
automation).

    python3 compositions/slack-water/tools/voices_real.py LIMIT FIRST_BAR LAST_BAR T1DECAY T2DECAY T2REL T3REL T4REL

For `turn`: 66 46 22 32 25. Tracks are printed counted from 0.
"""
import os
import sys
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", ".."))
import song  # noqa: E402


def main():
    limit, first, last, d1, d2, r2, r3, r4 = (int(x) for x in sys.argv[1:9])
    env = [(d1, 15, 0), (d2, r2, 0), (127, r3, 127), (127, r4, 127)]   # decay, release, sustain
    with open(os.path.join(HERE, "..", "song.toml"), "rb") as f:
        data = tomllib.load(f)
    _, events, _ = song.build(data)
    step_dur = 60 / data.get("bpm", 120) / data.get("steps_per_beat", 4)
    changes, started = [], {}
    for t, order, msg in events:
        ch, key = msg[0] & 0x0F, (msg[0] & 0x0F, msg[1])
        if order == song.ON:
            started[key] = t
        elif order == song.OFF and key in started and ch < 4:
            start = started.pop(key)
            decay, release, sustain = env[ch]
            end = t + release * song.RELEASE_SECONDS
            if sustain == 0:
                end = min(end, start + decay * song.DECAY_SECONDS)
            changes += [(start, 1, ch), (max(end, start), -1, ch)]
    count, per = 0, {}
    for t, d, ch in sorted(changes, key=lambda c: (c[0], c[1])):
        count += d
        per[ch] = per.get(ch, 0) + d
        st = t / step_dur
        b = int(st // 16) + 1
        if d > 0 and count >= limit and first <= b <= last:
            print(f"bar {b} step {st % 16:5.2f}: {count}  {dict(sorted(per.items()))}")


if __name__ == "__main__":
    main()
