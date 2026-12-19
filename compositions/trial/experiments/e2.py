"""Which algorithm gives a clean X output and a noisy Y output at once?
Bars 1-12: algorithms 0-7, three conditions each, half a bar per condition.
Bars 13-14: one short track 4 note and its echoes (delay_mix 100, then 127).
Bars 15-16: pad P1."""

CONDS = [
    dict(mix=0, a_level=0, b_level=127, feedback=127),     # X: clean?
    dict(mix=127, a_level=0, b_level=127, feedback=127),   # Y: noise?
    dict(mix=127, a_level=0, b_level=0, feedback=0),       # Y bare
]


def compose(sec, s):
    sec.set(2, "amp_decay", 127, at=0)
    sec.set(2, "amp_sustain", 127, at=0)
    sec.set(2, "filter_base", 0, at=0)
    i = 0
    for alg in range(8):
        for c in CONDS:
            at = i * 8
            if i:
                sec.set(2, "algorithm", alg, at=at - 2)
                for k, v in c.items():
                    sec.set(2, k, v, at=at - 2)
            else:
                for k, v in c.items():
                    sec.set(2, k, v, at=0)
            sec.note(2, at, "G4", 5)
            i += 1
    sec.set(4, "amp_release", 8, at=0)
    sec.note(4, sec.bar(13), "D5", 1)
    sec.set("fx", "delay_mix", 127, at=sec.bar(14) - 2)
    sec.note(4, sec.bar(14), "D5", 1)
    sec.note(3, sec.bar(15), ["D4", "G4", "A4"], 24)
