"""Where the trial needs most voices: bars in which the estimate reaches 7 or 8.
A working tool for this trial, run from the repository root; not part of the music."""
import sys
import tomllib

sys.path.insert(0, ".")
import params
import song

d = tomllib.load(open("extrapolations/slack-water/trials/3/trial.toml", "rb"))
_, events, _ = song.build(d)
sd = 60 / 120 / 4
sounds = dict((int(k) - 1, params.INIT | t.get("sound", dict())) for k, t in d["track"].items())
ch, st = [], dict()
for t, o, m in events:
    c, k = m[0] & 15, (m[0] & 15, m[1])
    if o == song.ON:
        st[k] = t
    elif o == song.OFF and k in st:
        a, s = st.pop(k), sounds[c]
        e = t + s["amp_release"] * song.RELEASE_SECONDS
        if s["amp_sustain"] == 0:
            e = min(e, a + s["amp_decay"] * song.DECAY_SECONDS)
        ch += [(a, 1), (max(e, a), -1)]
n = 0
seen = dict()
for t, dl in sorted(ch):
    n += dl
    if dl > 0 and n >= 7:
        b = int(t / sd // 16) + 1
        seen[b] = max(seen.get(b, 0), n)
print(seen)
