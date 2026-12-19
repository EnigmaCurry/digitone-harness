"""Slack Water, section 2: `current` (16 bars, song bars 13-28, 0:24 to 0:56).

The current starts. By design: the thud grows a front edge and then four
beats, and the tick figure learned in `sluice` stops starting where it is
expected: it is now a 12-step cell against the 16-step bar and comes round
to the bar line only every third bar.

Shape: build for eight bars, then hold for eight.

  bars 1-4    the slip.     Thud on steps 0, 8, 10 (step 8 is new and soft).
                            The cell restarts at step 12 of bar 1: the first
                            tick where none has ever been. Pad P1 x3, then P2
                            (bar 4) with the held G4 and A4 struck again.
  bars 5-8    the kick.     Beats 2 and 4 enter under the others and rise to
                            full strength by bar 8; the pitch drop, the drive
                            and the shorter decay arrive on one line each
                            over bars 1-8. Second dark bar (8), F in the bass.
  bars 9-16   the groove.   Nothing new. Two ticks left out, two ghost ticks,
                            two ghost kicks; the swells in the dark bars (12,
                            16) a little larger. Bar 16: the kick leaves out
                            beat 4 (the hole `eddies` bar 3 will answer).

Cycles and where they meet:
  - tick cell, 12 steps, from step 0, never reset: 21 whole cells and the
    first 4 steps of the 22nd. It starts on a downbeat in bars 1, 4, 7, 10,
    13, 16 (cells 0, 4, 8, ...); those G4s are leaned on a little.
  - kick, 16 steps, the anchor.
  - harmony, 4 bars: P1 P1 P1 P2, bass step 10 G G G F.
  The cell and the harmony coincide in bars 4 and 16 only.

Slow lines across the section (automation):
  - track 1 `lfo1_depth` 64 -> 76, `drive` 20 -> 70, `amp_decay` 80 -> 66,
    bars 1-8, then at rest (thud to kick: `common.KICK_ON` but for `drive`,
    whose last 20 are kept for `turn`).
  - track 2 process A, 0 -> 1/3, the whole section, ending on its last step
    so that `eddies` continues the same lines (`common.tick_line`: one
    curve over the 32 bars, with no corner at the boundary).
  - track 2 `reverb_send` 10 -> 18 and fx `reverb_decay` 62 -> 70, the whole
    section: the room a little wetter (process D). `reverb_mix` is already
    100 in `common.py`, so "reverb mix up slightly" is done with these two.
  - track 3 `filter_freq` 70 -> 78, the whole section.
  - the swell peaks in the dark bars: 58, 63, 67, 71 (85 is kept for later).
  - velocities: ticks 0.86 -> 1.0 of the motif's over bars 1-7; the thud's
    step 0 from 110 down to 98 over bars 1-5 as beats are added; beats 2
    and 4 from 72 to 88 over bars 5-8.

Track 4 is silent for fifteen bars and three beats, on purpose. In the hole
the kick leaves on beat 4 of bar 16 it sounds once, still the far voice of
`sluice` (`VOICE_FAR`, centre, all reverb): D5, short and quiet. That is
the note, over the same dark chord and F, with which it comes back at
mid-distance and from the right on the downbeat of `eddies` bar 3. Added by
the transitions stage, so that the return in `eddies` is an approach and
not a new entrance.
"""
import common as c

CELL = c.TIDE_CELL                  # 12 steps
DARK_BARS = (4, 8, 12, 16)          # P2 bars, F in the bass

# How far the pad's G4 and A4, struck again at bar 4, ring into `eddies`, in
# steps: to one step before beat 4 of `eddies` bar 2, where `eddies` strikes
# them again (a beat before its first dark bar, so that the old pair's
# release is over when that bar's new notes arrive). `eddies` must not
# strike G4 or A4 on track 3 before then.
HELD_INTO_EDDIES = 16 + 12 - 1      # changed by the `eddies` stage: was 2 * 16 - 1 (see its RESTRIKE)

# Variations of single cells (cell 0 starts at bar 1 step 0, cell i at step
# 12 i). Bars 1-8 are cells 0 to 10 and are left complete: the slip has to be
# learned before anything is taken from it.
DROPPED = {13: 1,      # cell 13 (bar 10 step 12): no Bb4, the echo of the G4 stands in for it
           18: 0}      # cell 18 (bar 14 step 8): no G4, the kick's beat 3 is heard bare
GHOSTS = {10: 36,      # a ghost D5 on cell step 11, where the D5's echo falls, one step
          17: 40}      # before the next cell begins (bar 9 step 3, bar 14 step 7)

# Ghost kicks: G1 on step 14, short and soft (bar: velocity). Step 14 is
# where the bass's second C will sound in `turn`.
GHOST_KICKS = {11: 52, 14: 58}

# Track 4's one note: (bar, step, pitch, length, velocity). It ends one step
# before the boundary; its release (0.3 s) and the reverb carry it across.
# `eddies` moves the voice to mid-distance only from its bar 1 step 8, when
# this note's release is over.
FAR_D = (16, 12, "D5", 3, 60)

# Track 1 `drive` at the end of the build (thud 20, full kick 90).
KICK_DRIVE = 70


def rise(x, first, last, lo, hi):
    """A value that climbs from `lo` at `first` to `hi` at `last` and stays."""
    f = min(1.0, max(0.0, (x - first) / (last - first)))
    return lo + (hi - lo) * f


def compose(sec, s):
    bar = sec.bar
    rng = s.rng("current")

    # ---- track 1: thud into kick. The limp on step 10 stays in every bar.
    # As the beats multiply each one gets lighter: step 0 comes down from the
    # 110 of `sluice` to 98 by bar 5. Measured on the first take, with the
    # kick at its `common.kick` velocities (112, 104, 110) and `drive` 90:
    # bars 9-16 at RMS -19.6 and peaks up to -6.9 dBFS, the level kept for
    # `turn`. These velocities are about 14 lower; `eddies` and `turn` have
    # that to add.
    for b in range(1, 17):
        dark = b in DARK_BARS
        low = "F1" if dark else "G1"
        if dark:                    # the F is leaned on, as in `sluice`
            limp = (10, low, 4 if b in (4, 16) else 2, 90)
        elif b + 1 in DARK_BARS:    # the bar before the bass moves: the limp draws back
            limp = (10, low, 2, 74)
        else:
            limp = (10, low, 2 if b >= 5 else 3, 82)
        if b <= 4:
            # bars 1-4: the thud gains one beat (step 8), soft, growing
            hits = [(0, "G1", 3, round(rise(b, 1, 5, 110, 98))),
                    (8, "G1", 2, round(rise(b, 1, 4, 76, 92))), limp]
        else:
            # from bar 5: four beats. Beats 2 and 4 come in under 1 and 3
            # and stay a little under them.
            off = round(rise(b, 5, 8, 72, 88))
            hits = [(0, "G1", 2, 98), (4, "G1", 2, off), (8, "G1", 2, 94), limp, (12, "G1", 2, off)]
            if b == 16:             # the announcement: no beat 4. The F rings into the hole.
                hits = hits[:-1]
        if b in GHOST_KICKS:
            hits.append((14, "G1", 1, GHOST_KICKS[b]))
        sec.notes(1, hits, at=bar(b))

    # the sound: thud to kick on one line per parameter, bars 1-8. Slow, so
    # that `drive` does not lift a ringing tail (instruments.md, track 1).
    # `drive` stops at KICK_DRIVE: the 90 of `common.KICK_ON` is kept for `turn`.
    for name, value in dict(c.KICK_ON, drive=KICK_DRIVE).items():
        sec.ramp(1, name, to=value, start=0, end=bar(9))

    # ---- track 2: the 12-step cell, from step 0, never reset.
    def cell(i, phrase):
        level = rise(i, 0, 8, 0.86, 1.0)                 # `sluice` ended at 0.82
        out = []
        for k, (st, p, ln, v) in enumerate(c.scale(phrase, velocity=level)):
            if DROPPED.get(i) == k:
                continue
            if k == 0 and i % 4 == 0:
                v += 8                                   # cell and bar line meet: lean on the G4
            elif k != 3:
                v += rng.choice((-4, -2, 0, 0, 2, 3))    # the D5 keeps its lead, untouched
            out.append((st, p, ln, min(127, v)))
        if i in GHOSTS:
            out.append((11, "D5", 1, GHOSTS[i]))
        return out

    sec.repeat(2, c.TIDE4, every=CELL, vary=cell)        # the last cell is cut at the boundary: G4, Bb4

    # process A, first third: one line per parameter, ending on the last step
    # (the first half of one curve over 32 bars: see `common.tick_line`. It
    # still ends at a third of the way, `tick_at(1/3)`, on the boundary.)
    c.tick_line(sec, 0, 0.5, 0, sec.steps)
    # the room, a little wetter
    sec.ramp(2, "reverb_send", to=18, start=0, end=sec.steps - 1)
    sec.ramp("fx", "reverb_decay", to=70, start=0, end=sec.steps - 1)

    # ---- track 3: the pad. Four-bar breath D D D Eb, four times.
    # The first D4 lets go four steps early (bar 3 step 12): its release is
    # over before the restrike at bar 4, which keeps that moment to 7 voices
    # (two held notes releasing, three struck, kick, tick) instead of 8.
    sec.note(3, 0, "D4", bar(4) - 4, 90)
    c.breath(sec, [("P2", 1)] + [("P1", 3), ("P2", 1)] * 3, at=bar(4), velocity=90)
    # G4 and A4 from `sluice` end at step 47. They are struck again once, at
    # the first dark bar, under the Eb's entry and its swell, and held to the
    # end of the section and into `eddies` bar 2.
    sec.note(3, bar(4), c.HELD, (sec.steps - bar(4)) + HELD_INTO_EDDIES, 88)
    sec.ramp(3, "filter_freq", to=78, start=0, end=sec.steps - 1)
    # a swell inside each dark bar, each a little larger; back at rest one
    # step before the bar ends, so the last leaves `a_level` free for `eddies`
    for b, peak in zip(DARK_BARS, (58, 63, 67, 71)):
        c.swell(sec, bar(b) + 1, 14, peak=peak)

    # ---- track 4: the far voice, once, in the hole of bar 16.
    b, st, pitch, length, vel = FAR_D
    sec.note(4, bar(b) + st, pitch, length, vel)
