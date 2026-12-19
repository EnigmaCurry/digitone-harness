"""Helper for palette experiments: one condition per bar.

    rows(sec, track, first_bar, [dict, dict, ...], phrase)

Each dict of settings is applied 3 steps before its bar, then `phrase` is
played in that bar. Leave bar 1 of a recording empty: settings sent at step 0
can arrive after a note at step 0.
"""


def rows(sec, track, first_bar, conds, phrase):
    for i, c in enumerate(conds):
        b = sec.bar(first_bar + i)
        for k, v in c.items():
            sec.set(track, k, v, at=b - 3)
        if phrase:
            sec.notes(track, phrase, at=b)
    return first_bar + len(conds)
