"""Pauses in the narration: stretches of at least MIN seconds below the speaking threshold.

    python3 compositions/starwitch-ch1/tools/pauses.py [MIN seconds, default 1.5]
"""
import json
import os
import sys

d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "narration.json")))
L, hop, thr = d["levels"], d["window"], d["speaking_above"]
MIN = float(sys.argv[1]) if len(sys.argv) > 1 else 1.5
i, out = 0, []
while i < len(L):
    if L[i] < thr:
        j = i
        while j < len(L) and L[j] < thr:
            j += 1
        if (j - i) * hop >= MIN:
            out.append((i * hop, (j - i) * hop))
        i = j
    else:
        i += 1
for t, n in out:
    print(f"{int(t // 60)}:{t % 60:04.1f}  {n:.1f} s")
