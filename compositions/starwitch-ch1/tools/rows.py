"""The voice's level in each row of the outline, and the window the music's
speech band (300 Hz to 3.4 kHz, as recorded) must fall in there: between 6
and 22 dB under the voice once the music is turned by the mix's gain.

    python3 compositions/starwitch-ch1/tools/rows.py      (from the repository's top directory)
"""
import json
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "..", "..", ".."))
import narration          # noqa: E402
import cues as cuesheet   # noqa: E402

v = json.load(open(os.path.join(here, "..", "narration.json")))
sheet = json.load(open(os.path.join(here, "..", "cues.json")))
gain = json.load(open(os.path.join(here, "..", "state.json"))).get("underlay_db", -12)
print(f"{'row':>13s}  energy  speaks  voice   band as recorded must be")
for c in cuesheet.rows(sheet):
    share, said = narration.span(v, c["start"], c["end"])
    e = c["energy"]
    et = f"{e[0]:g}" if e[0] == e[1] else f"{e[0]:g}-{e[1]:g}"
    if share >= 0.3:
        print(f"{cuesheet.clock(c['start']):>6}-{cuesheet.clock(c['end']):>6}  {et:>6}  {share:6.2f}  {said:5.1f}   "
              f"{said - 22 - gain:5.1f} to {said - 6 - gain:5.1f}")
    else:
        print(f"{cuesheet.clock(c['start']):>6}-{cuesheet.clock(c['end']):>6}  {et:>6}  {share:6.2f}  silent  (not checked)")
