#!/usr/bin/env python3
"""List where the build's voice estimate reaches a limit, with the count per track.

    tools/voices.py [LIMIT] [FIRST_BAR LAST_BAR]

Reads compositions/slack-water/song.toml (run `./compose.py build slack-water` first) and
uses the same estimate as `song.voice_load`: each note holds a voice until
its release has mostly faded, by the track's *starting* envelope values.
Bars are song bars, counted from 1. Tracks are printed as channel numbers
counted from 0 (track 1 is 0).
"""
import os
import sys
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", ".."))
import params  # noqa: E402
import song  # noqa: E402


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else song.VOICES
    first = int(sys.argv[2]) if len(sys.argv) > 3 else 1
    last = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 6
    with open(os.path.join(HERE, "..", "song.toml"), "rb") as f:
        data = tomllib.load(f)
    _, events, _ = song.build(data)
    step_dur = 60 / data.get("bpm", 120) / data.get("steps_per_beat", 4)
    sounds = {}
    for key, track in data.get("track", {}).items():
        ch = track.get("channel", int(key)) - 1
        sounds[ch] = params.INIT | track.get("sound", {})
    changes, started = [], {}
    for t, order, msg in events:
        ch, key = msg[0] & 0x0F, (msg[0] & 0x0F, msg[1])
        if order == song.ON:
            started[key] = t
        elif order == song.OFF and key in started:
            start, sound = started.pop(key), sounds[ch]
            end = t + sound["amp_release"] * song.RELEASE_SECONDS
            if sound["amp_sustain"] == 0:
                end = min(end, start + sound["amp_decay"] * song.DECAY_SECONDS)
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
