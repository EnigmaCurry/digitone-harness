"""Slack Water, section 7: `estuary` (8 bars, song bars 99-106, 3:16 to 3:32).

The ending. By design: the opening again, changed. The same thud with its
limp, the same four ticks on steps 0, 3, 6, 8, the same far E6 on step 12.
In `sluice` the ticks were noise, the E contradicted an Eb in the pad, and
the bar was the motif without anyone being able to know it. Here the ticks
have pitch, the E is their fifth note, and the chord underneath (P4: G3 D4
A4 E5, the motif's notes without its Bb, in fifths) contains it.

Shape: things leave one at a time, and one thing comes back once.

  bar 1     the fall.      G1 under the bass's last C2 (the only cadence in
                           the bass). P4's lower three notes are struck with
                           it; its top note, E5, is struck two steps later,
                           under track 4's E5 from `open`, which ends on step
                           4: the voice's last note is taken into the chord.
  bars 2-4  still water.   Thud, limp, chord. Nothing else is played. The
                           limp draws back in bar 4, as it did in `sluice`
                           in the bar before something changed. In this
                           silence tracks 2 and 4 are moved back to where
                           they stood in the first minute.
  bar 5     the memory.    `sluice` bar 7 again: ticks G4 Bb4 A4 D5 on steps
                           0, 3, 6, 8 (tuned now), then E6, far, on step 12.
                           The whole motif, over two tracks and two octaves.
                           (`open` bar 4 was this shape with the tracks
                           exchanged.)
  bar 6     the E.         It is held through the bar, over a fainter thud
                           and the last, shortest limp.
  bar 7     the last thud. Step 0 only. The chord is let go at the end of
                           the bar.
  bar 8     the room.      Nothing is played.

Order of leaving: track 4's E5 (bar 1), the ticks (bar 5 step 8), the limp
(bar 6 step 10), the E6 (end of bar 6), the thud (bar 7 step 0), the chord
(end of bar 7).

Cycles. Everything is on the bar line, 16 steps, as in `sluice`. The
three-bar period that began as the slipping cell in `current` bar 1 (kept as
a lean in `turn` and as the shimmer's rotation in `open`) falls on bars 2
and 5 here: the one tick statement, bar 5, is in phase with it. Bar 2 is
left unmarked.

Slow lines (automation), each from where `open` left it:
  - track 3 `filter_freq` 72 -> 66 and `volume` 62 -> 48 over bars 2-7: the
    chord's fade. `reverb_send` 36 -> 56 over bars 1-6: as it dims it moves
    back into the room. `amp_release` 90 -> 120
    over bars 3-6, under the held chord, for the letting go in bar 7.
  - the thud's velocity falls bar by bar: 94 to 66 on step 0, 84 to 58 on
    step 10.
  - in silence, over bars 2-3: track 4 to `VOICE_FAR` at centre; track 2 back to
    the tuned mallet's own level and decay, at centre, with `sluice`'s
    `delay_send` (20).
  - the effects are not touched: delay feedback 40, width 104, reverb decay
    112, mix 106, lowpass 90. "Let the tail be plain."
"""
import common as c

# ---- track 1: the heartbeat. Per bar: velocity of step 0, then (length,
# velocity) of the limp on step 10, or None. G only. Bar 1 is at the level
# of `sluice` bar 1 (92 and 79 there); `open` bar 16 was 96.
HEART = {
    1: (94, (3, 84)),
    2: (91, (3, 80)),
    3: (87, (3, 76)),
    4: (83, (2, 64)),      # the limp draws back: the bar before the memory
    5: (80, (3, 72)),      # ... and is itself again under the ticks
    6: (74, (2, 58)),      # the last limp
    7: (66, None),         # the last thud
}

# ---- track 3: P4. The top note enters late, under track 4's E5.
# Each note has its own velocity, rising with pitch. Measured on the first
# take, with all four at about 80 and the filter at 72: G3 was the strongest
# partial of the chord, D4 and A4 some 10 dB below it and E5 19 dB below, so
# the "fifths" were one low note with a shadow. The dark filter takes more
# from the upper notes; velocity (loudness only) gives it back.
# (Second take, with 62, 76, 86, 94: D4 10, A4 6 and E5 15 dB below G3.)
P4_LOW = [(0, "G3", 62), (0, "D4", 84), (0, "A4", 84)]   # (step, pitch, velocity), bar 1
P4_TOP = (2, "E5", 100)            # track 4's E5 ends on step 4; the pad's attack takes about a second
PAD_END = 7 * 16                   # the end of bar 7

# ---- track 2: the figure of `sluice`, once, tuned and quiet. The D5 keeps
# its lead and is a step longer, as the last note of the tune was in
# `eddies` bar 20.
MEMORY_LEVEL = 0.6
# (`c.scale` returns pitches as MIDI numbers, so the D5 is found by its step.)
MEMORY_D5_STEP = 8
MEMORY = [(st, p, 3 if st == MEMORY_D5_STEP else ln, v) for st, p, ln, v in c.scale(c.TIDE4, velocity=MEMORY_LEVEL)]
assert [ln for _, _, ln, _ in MEMORY] == [2, 2, 2, 3], MEMORY

# ---- track 4: the lone E, where it stood in `sluice` bars 7 and 11 (step
# 12, velocity 62), but held to the end of the next bar: 20 steps, not 12.
LONE_E = [(st, p, 20, v) for st, p, _, v in c.LONE_E]


def compose(sec, s):
    bar = sec.bar

    # ---- track 1: thud and limp, each bar quieter; bar 7 the thud alone.
    for b, (vel, limp) in HEART.items():
        sec.note(1, bar(b), "G1", 3, vel)
        if limp:
            sec.note(1, bar(b) + 10, "G1", limp[0], limp[1])

    # ---- track 3: P4, struck once, held to the end of bar 7.
    for st, pitch, vel in P4_LOW + [P4_TOP]:
        sec.note(3, st, pitch, PAD_END - st, vel)
    # It dims and moves back into the room, one line each. The fade is
    # shared between the filter and `volume`, because the filter alone
    # would take the upper fifths away first (see P4_LOW).
    sec.ramp(3, "filter_freq", to=66, start=bar(2), end=bar(8) - 1)
    sec.ramp(3, "volume", to=48, start=bar(2), end=bar(8) - 1)
    sec.ramp(3, "reverb_send", to=56, start=0, end=bar(7))
    # the longest release the pad has had (about a second by the player's
    # estimate), moved while the chord is held
    sec.ramp(3, "amp_release", to=120, start=bar(3), end=bar(7))

    # ---- in silence, over bars 2-3: the two voices go back to where they began.
    # Track 4's E5 has ended (bar 1 step 4, release about 1.6 steps).
    for name, value in c.VOICE_FAR.items():
        sec.ramp(4, name, to=value, start=bar(2), end=bar(4))
    sec.ramp(4, "pan", to=64, start=bar(2), end=bar(4))
    # Track 2 has been silent since `open` bar 13.
    sec.ramp(2, "volume", to=c.TICK_TONE["volume"], start=bar(2), end=bar(4))
    sec.ramp(2, "amp_decay", to=c.TICK_TONE["amp_decay"], start=bar(2), end=bar(4))
    sec.ramp(2, "pan", to=64, start=bar(2), end=bar(4))
    sec.ramp(2, "delay_send", to=20, start=bar(2), end=bar(4))

    # ---- bar 5: the memory. Ticks on 0, 3, 6, 8; the E on 12.
    sec.notes(2, MEMORY, at=bar(5))
    sec.notes(4, LONE_E, at=bar(5))
