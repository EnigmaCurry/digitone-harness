"""Slack Water, section 1: `sluice` (12 bars, song bars 1-12, 0:00 to 0:24).

The enclosed room. By design: a sub thud with a limp (the "heartbeat"), dry
noise ticks that gather, onset by onset, into the bar-aligned 3+3+2 figure,
a dim pad from bar 3 whose lowest voice breathes D, Eb, D, Eb, and twice a
far E6 that contradicts the Eb.

Shape: accumulation in three phrases of four bars.

  bars 1-4    the room.     Thud alone, then one tick per bar, then two; the
                            pad's two held notes and its D arrive in bar 3.
  bars 5-8    the figure.   Three ticks, then (bar 7) all four, with the dark
                            chord and F in the bass under them and the first
                            lone E where the figure's fifth note belongs.
  bars 9-12   the lesson.   The complete figure six bars running (7 to 12),
                            the second lone E, the pad's first small swell.
                            Bars 11 and 12 are alike: `current` breaks the
                            figure only after it has been learned.

Slow lines across the whole section (automation and velocity):
  - track 2 `delay_send` 36 -> 20 over bars 1-7: while the ticks are sparse
    their echoes (3 and 6 steps later, the figure's first two gaps) sketch
    the figure; as the played ticks take those places the echoes step back.
  - track 3 `filter_freq` 62 -> 70 over bars 3-12 (a level rise as much as a
    brightening, by the palette's measurement).
  - the thud's velocity rises over bars 1-9, the ticks' over bars 2-9.

Left alone on purpose, for `current` to start from bar 1: track 1's
`lfo1_depth`, `drive`, `amp_decay`; track 2's `mix`, `filter_base`,
`amp_decay`, `amp_release`, `volume`; every effect parameter.

Step 12 of every bar is kept free of ticks: it is where the motif's fifth
note belongs (only the lone E sounds there), and it is where `current`'s
12-step cell will put its first unexpected tick.
"""
import common as c

# How far the pad's held G4 and A4 ring into `current`, in steps. They are
# struck once at bar 3 and end one step before `current` bar 4 (its first
# P2 bar), which is where arrangement.md allows a quiet restrike. To hold
# them longer, raise this; `current` must not strike G4 or A4 on track 3
# before they end.
HELD_INTO_CURRENT = 3 * 16 - 1

# Which onsets of TIDE4 (0: G4 at step 0, 1: Bb4 at 3, 2: A4 at 6, 3: D5 at
# 8) each bar plays. Bar 1 has none: the piece begins with the thud alone.
# Bar 6 leaves out its first tick, so the downbeat is heard once without it
# before the complete figure arrives.
TICKS = {
    1: [],
    2: [0],
    3: [0, 2], 4: [0, 2],
    5: [0, 1, 2], 6: [1, 2],
    7: [0, 1, 2, 3], 8: [0, 1, 2, 3], 9: [0, 1, 2, 3],
    10: [0, 1, 2, 3], 11: [0, 1, 2, 3], 12: [0, 1, 2, 3],
}

# Ghost ticks, (bar, step, pitch, velocity): each sits where an echo of the
# D5 tick (step 8) falls, 3 and 6 steps after it, so it thickens an echo
# instead of adding a new place in the bar. Never on step 12.
GHOSTS = [(8, 11, "D5", 38), (10, 14, "D5", 34)]

# Bass note on step 10: G under P1, F under the dark chord P2.
LOW = {7: "F1", 8: "F1", 11: "F1", 12: "F1"}


def rise(bar, first, last, lo, hi):
    """A value that climbs from `lo` at bar `first` to `hi` at bar `last` and stays."""
    f = min(1.0, max(0.0, (bar - first) / (last - first)))
    return lo + (hi - lo) * f


def compose(sec, s):
    bar = sec.bar
    rng = s.rng("sluice")
    c.pin_levels(sec, c.FIRST_HALF_VOLUME)     # 1.6 dB under full until `slack` (see common.py)

    # ---- track 1: the heartbeat, every bar, the anchor. Steps 0 and 10.
    # Velocity rises a little over bars 1-9 ("track 1 level rises slightly":
    # its volume is already at maximum, so the rise is in the playing). The
    # limp (step 10) is a touch shorter and softer in the bars before a
    # harmony change, longer under the F.
    for b in range(1, 13):
        low = LOW.get(b, "G1")
        hb = c.heartbeat(low, velocity=rise(b, 1, 9, 0.84, 1.0))
        if b in (6, 10):                       # the bar before the bass moves: the limp draws back
            hb = [hb[0], (10, low, 2, hb[1][3] - 8)]
        elif low == "F1":                      # the F is leaned on
            hb = [hb[0], (10, low, 4, hb[1][3])]
        sec.notes(1, hb, at=bar(b))

    # ---- track 2: ticks gathering into the figure (pure noise: process A at 0).
    # The echoes carry the figure first: delay send high while one tick per
    # bar is played, back to its standing value by the bar all four arrive.
    sec.curve(2, "delay_send", [(0, 36), (bar(3), 36), (bar(7), 20)])
    for b in range(1, 13):
        # Kept below the motif's written velocities so `current` has
        # something to grow into. Measured: velocity moves the noise tick's
        # level only a little (0.74-0.95 gave a section peak of -9.7 dBFS,
        # 0.62-0.82 gave -10.7; the high band fell 0.2 dB).
        level = rise(b, 2, 9, 0.62, 0.82)
        phrase = c.scale(c.thin(c.TIDE4, TICKS[b]), velocity=level)
        # small differences between repetitions; the D5 keeps its lead
        phrase = [(st, p, ln, v + (0 if st == 8 else rng.choice((-4, -2, 0, 0, 2, 3))))
                  for st, p, ln, v in phrase]
        sec.notes(2, phrase, at=bar(b))
    for b, st, pitch, vel in GHOSTS:
        sec.note(2, bar(b) + st, pitch, 1, vel)

    # ---- track 3: the pad, from bar 3.
    # G4 and A4 are struck once and held through the section and three bars
    # into `current`. Only the lowest voice moves.
    sec.note(3, bar(3), c.HELD, (sec.steps - bar(3)) + HELD_INTO_CURRENT, 90)
    #   bars 3-6 D (still) | 7-8 Eb (dark) | 9-10 D | 11-12 Eb
    c.breath(sec, [("P1", 4), ("P2", 2), ("P1", 2), ("P2", 2)], at=bar(3), velocity=90)
    # the filter opens a little, one line from the pad's entry to the last step
    sec.ramp(3, "filter_freq", to=70, start=bar(3), end=sec.steps - 1)
    # the first swell, small (peak 62 of the 85 kept for later), inside the
    # second Eb; it is back at rest before the boundary so `current` is free
    c.swell(sec, bar(11) + 2, 28, peak=62)

    # ---- track 4: the lone E, twice, at step 12 of the bars where the dark
    # chord arrives (7 and 11). With the four ticks before it, that bar is
    # the whole motif, shared between two tracks and not yet legible. The
    # first is fainter than the second.
    sec.notes(4, c.scale(c.LONE_E, velocity=0.9), at=bar(7))
    sec.notes(4, c.LONE_E, at=bar(11))
