"""Print the MIDI events of a song file between two steps (to compare what is sent).

    python3 compositions/starwitch-ch1/tools/events.py SONG.toml FROM TO [CHANNEL]
"""
import os
import sys
import tomllib

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import song  # noqa: E402

data = tomllib.load(open(sys.argv[1], "rb"))
lo, hi = float(sys.argv[2]), float(sys.argv[3])
only = int(sys.argv[4]) if len(sys.argv) > 4 else None
setup, events, total = song.build(data)
step = 60 / data["bpm"] / data.get("steps_per_beat", 4)
for t, kind, msg in events:
    st = t / step
    if lo <= st < hi and (only is None or (msg[0] & 0x0F) == only):
        print(f"{st:9.3f}  {kind}  {' '.join(f'{b:3d}' for b in msg)}")
