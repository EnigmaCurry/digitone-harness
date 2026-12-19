"""Slack Water, section 3: `eddies` (20 bars, song bars 29-48, 0:56 to 1:36).

The current at its strongest, full of small whirlpools. By design: three
cycles turn against each other (the 12-step tick cell, the 16-step kick, a
20-step accent pattern), a voice answers from the right in falling
fragments that grow from one note to four, the dark chord takes half of
every phrase and then all of it, and somewhere in here the ticks have become
a tune without a moment at which they changed.

Shape: build for 16 bars, then a 4-bar extension in which it dissolves.

  bars 1-4    the answer.   Kick with beat 4 back, rising a little. Bass G,
                            Bb (new), F, F. Pad P1 P1 P2 P2. Track 4 returns
                            after 16 bars away (but for one far D5
                            on `current`'s last beat): D5 on the downbeat of
                            bar 3, and its echoes 3 and 6 steps later.
  bars 5-8    two notes.    Bar 6 step 0 is the only place where cell, bar
                            and accent cycle all start together: D5, C5
                            there. C5 alone in the second dark bar (8).
  bars 9-12   three notes.  Nothing from track 4 for two bars; then D5 C5 A4
                            in bar 11, whose D5 is the tick cell's own D5
                            (the tick leaves it out and track 4 plays it).
  bars 13-16  the answer    "Ebb" complete in bars 13-14. From bar 15 it is
              whole.        said again at half speed and runs on into bar 17.
  bars 17-20  the eddy      The harmony does not turn back: Eb for six bars
              lets go.      in all (15-20), the longest in the piece, with
                            a swell that does not close until the end. The
                            kick softens, loses beats 2 and 4 (bar 19), then
                            everything but the downbeat (bar 20). The tune
                            is left with its echoes. Track 4 takes the
                            tune's last D5 (bar 20 step 12) and holds it
                            across the boundary.

Cycles and where they meet (local steps; the section is 320 steps):
  - tick cell, 12 steps, inherited 4 steps into cell 21, never reset. Cells
    22 to 47 start at 8 + 12k. They start on a downbeat in bars 3, 6, 9, 12,
    15, 18 (cells 24, 28, ... 44); those G4s are leaned on, as in `current`.
    Cell 47 ends on the section's last step: `slack` starts on phase 0.
  - kick, 16 steps, the anchor: the same four beats in every bar to bar 18.
  - accents, 20 steps (five beats), from step 0: 16 cycles. A cell starts
    together with an accent cycle at steps 20, 80, 140, 200, 260.
  - all three start together at step 80 (bar 6) and next at step 320, which
    is `slack` bar 1.
  - harmony, 4 bars: P1 P1 P2 P2, bass step 10 G Bb F F, four times; the
    fifth time it stays on P2 and F.

Slow lines across the section (automation):
  - track 2 process A, 1/3 -> 1, bars 1-16, the second half of the curve
    `current` began (`common.tick_line`; no corner at the boundary);
    complete at bar 17 step 0.
  - track 2 `pan` 64 -> 54 (bars 3-16); track 4 `pan` 72 from its entry.
  - track 2 `delay_send` 20 -> 30 (bars 5-16) -> 48 (bars 17-20);
    `reverb_send` 18 -> 30 (whole section).
  - track 3 `filter_freq` 78 -> 85 (bars 1-16); `chorus_send` 0 -> 20 (bars
    5-16); `a_level`: one line, a two-bar swell in each dark pair with
    peaks 70, 73, 76, a resting value that creeps from 45 to 50, and from
    bar 15 a swell that only half closes, peaks at 82 in bar 19 and is back
    at 45 on the last steps.
  - fx `delay_feedback` 30 -> 45 (bars 1-16); `reverb_decay` 70 -> 80 and
    `reverb_lowpass` 60 -> 68 (whole section).
  - velocities: kick 98/88/94/88 -> 106/96/102/96 over bars 1-6 (still 6 to
    8 below `common.kick`, kept for `turn`), falling again from bar 17; the
    accent pattern's depth 0.3 -> 1 over bars 1-8; the tune's own
    velocities 1.0 -> 0.84 of the motif's over bars 5-16 (`TICK_EASE`);
    track 4 at about 0.8 of the motif file's, the half-speed "ebb" at 0.72.

Track 1's sound is not automated here: `slack` and `turn` find it as
`current` left it (`lfo1_depth` 76, `drive` 70, `amp_decay` 66).
"""
import common as c

CELL = c.TIDE_CELL                  # 12 steps
FIRST_CELL = 21                     # the cell the section starts inside (4 steps in)
ACCENT_CYCLE = 20                   # steps: five beats
# Velocity offset for a tick, by the beat of the five-beat cycle it falls in.
# The first beat is leaned on, the fourth a little, the last is the softest.
ACCENTS = (14, -10, -2, 8, -16)

# Bass note on step 10 by position in the four-bar cycle; bars 17-19 stay on F.
LOW = ("G1", "Bb1", "F1", "F1")
DARK_PAIRS = (3, 7, 11)             # first bar of each two-bar P2 pair; the fourth (15) runs to bar 20

# How far the pad's G4 and A4, struck again in bar 2, ring into `slack`, in
# steps: to the end of its bar 9, since arrangement.md releases the pad on
# beat 1 of `slack` bar 10. `slack` must not strike G4 or A4 on track 3
# before then; to change where they end, change this.
HELD_INTO_SLACK = 9 * 16
# Where in bar 2 the pair is struck again (`current`'s pair ends one step
# before; see HELD_INTO_EDDIES there). Beat 4, so that the slow attack
# (about a second, measured) is full by the downbeat of the first dark bar.
RESTRIKE = 16 + 12

# Variations of single cells. Cell n starts at local step 8 + 12 (n - 22).
DROPPED = {26: 1,      # bar 4 step 11: no Bb4, its place is taken by the echo of the G4
           31: 0,      # bar 8 step 4: no G4, the kick's beat 2 is heard bare
           34: 3,      # bar 11 step 0: no D5 from the ticks; track 4 plays that D5
           38: 1}      # bar 13 step 11: no Bb4
GHOSTS = {29: 38,      # a ghost D5 on cell step 11, one step before the next cell
          36: 42}      # (bar 7 step 7, bar 12 step 11)

# Track 4, "ebb" growing from one note to four: (bar, phrase, velocity scale).
# `common.EBB` with its first two notes shortened (D5 4 -> 3 steps, C5 6 -> 3):
# the onsets are the motif file's (0, 4, 10, 16), but each note has let go
# before the next begins, so track 4 holds one voice, not two, and the gap
# after the C5 (steps 7-10) is filled by its echoes at 7 and 10. This
# matters at step 10, where track 1 already has two voices (the kick of
# step 8 and the bass note).
EBB = [(0, "D5", 3, 96), (4, "C5", 3, 84), (10, "A4", 6, 88), (16, "G4", 8, 92)]
ANSWERS = [
    (3, c.thin(EBB, [0]), 0.78),                    # one note; the delay says it twice more (steps 3, 6)
    (6, c.thin(EBB, [0, 1]), 0.80),                 # D5 C5, where all three cycles meet
    (8, c.shift(c.thin(EBB, [1]), -4), 0.78),       # the C5 again, alone, on the downbeat, over the F
    (11, c.thin(EBB, [0, 1, 2]), 0.80),             # D5 C5 A4; the D5 is the one the ticks left out
    (13, EBB, 0.78),                                # the whole answer
    # again at half speed, the notes a little detached: 48 steps, so it
    # runs past the 16 bars and its G4 fills bar 17
    # (and softer: its long notes and their echoes add up; see TICK_EASE)
    (15, c.scale(c.stretch(EBB, 2), length=0.85), 0.72),
]
# The tune's velocities as a share of the motif's, reached at bar 17 on one
# line from bar 5 (1.0, as `current` left them). Measured on the first take
# with the motif's velocities throughout, track 4 about 14% louder and the
# pad a little brighter: bars 13-17 at RMS -18.4 to -17.3 dBFS, the level
# planned for `turn`. A tuned tick carries far more level than a noise tick
# of the same peak, so as process A completes the same playing gets louder;
# the playing is eased to keep the build at about 1.5 dB over `current`.
# `turn` has these velocities to give back.
TICK_EASE = 0.84

# Track 4's `amp_release` here (40 in `common.py`): shorter, so that a note
# has really gone before the next one starts. The reverb carries the tail.
VOICE_RELEASE = 25
# The last note: D5 at bar 20 step 12, in unison with the tune's last D5,
# held 4 steps here and through `slack` bars 1-2.
LAST_D_INTO_SLACK = 2 * 16
# Its velocity (76 until the transitions stage). Measured with 76: `slack`
# bar 1 had more mid band (20.2) than any bar of the dissolve before it
# (17.5 to 18.3) and leaned 1.0 dB right: with the kick gone, this one held
# note made the first bar of the stillness as loud as the last bar of the
# current. Ten less is about 1.8 dB.
LAST_D_VELOCITY = 66
VOICE_SET = 8                       # local step at which track 4 becomes the mid voice (see compose)


def rise(x, first, last, lo, hi):
    """A value that goes from `lo` at `first` to `hi` at `last` and stays."""
    f = min(1.0, max(0.0, (x - first) / (last - first)))
    return lo + (hi - lo) * f


def compose(sec, s):
    bar = sec.bar
    rng = s.rng("eddies")

    # ---- track 1: the kick, the anchor. Four beats and the limp on step 10
    # in every bar to bar 18; nothing else, so that it can be leaned on while
    # the other cycles turn. Beat 4, missing in `current` bar 16, is back in
    # bar 1. Velocities rise by 8 on one line over bars 1-6 and come down
    # again from bar 17.
    for b in range(1, 21):
        up = rise(b, 1, 6, 0, 8) - rise(b, 16, 19, 0, 10)
        v1, v2, v3 = round(98 + up), round(88 + up), round(94 + up)
        low = LOW[(b - 1) % 4] if b <= 16 else "F1"
        if low == "Bb1":            # the new note: a step longer than the G it replaces, but
            # softer. Measured: at velocity 90 the low band of the Bb bars
            # was 1.6 dB above their neighbours (59 Hz carries more than 49).
            limp = (10, low, 3, 74)
        elif low == "F1":           # first F of a pair leaned on, the second lighter
            first = b % 4 == 3 or b >= 17
            limp = (10, low, 4 if first else 2, 90 if first else 84)
        else:
            limp = (10, low, 2, 82)
        if b <= 18:
            hits = [(0, "G1", 2, v1), (4, "G1", 2, v2), (8, "G1", 2, v3), limp, (12, "G1", 2, v2)]
        elif b == 19:               # beats 1 and 3, and the last bass note: F, long, into the hole
            hits = [(0, "G1", 2, v1), (8, "G1", 2, v3), (10, "F1", 5, 84)]
        else:                       # bar 20: the downbeat only. The last kick before `turn`.
            hits = [(0, "G1", 3, v1)]
        sec.notes(1, hits, at=bar(b))

    # ---- track 2: the 12-step cell, continued from 4 steps into cell 21
    # (its G4 and Bb4 were played by `current`), with the 20-step accent
    # cycle laid over it from step 0.
    def cell(i, phrase):
        n = FIRST_CELL + i
        at = -4 + CELL * i                               # local step of this cell's first onset
        out = []
        # the tune eases as it gains pitch (see TICK_EASE)
        level = rise(at, bar(5), bar(17), 1.0, TICK_EASE)
        for k, (st, p, ln, v) in enumerate(c.scale(phrase, velocity=level)):
            if at + st < 0 or DROPPED.get(n) == k:
                continue
            beat = ((at + st) % ACCENT_CYCLE) // 4       # which of the five beats
            depth = rise(at + st, 0, bar(9), 0.3, 1.0)   # the accents come in over bars 1-8
            v += round(ACCENTS[beat] * depth)
            if k == 0 and n % 4 == 0:
                v += 8                                   # cell and bar line meet: lean on the G4
            v += rng.choice((-2, 0, 0, 2))
            if at + st >= bar(20) and k == 3:
                ln = 3                                   # bar 20: the D5s are let ring
            out.append((st, p, ln, max(1, min(127, v))))
        if n in GHOSTS:
            out.append((11, "D5", 1, GHOSTS[n]))
        return out

    sec.repeat(2, c.TIDE4, every=CELL, start=-4, vary=cell)

    # process A, the rest of the way: the same lines `current` began, to the
    # tuned mallet at bar 17 step 0
    c.tick_line(sec, 0.5, 1, 0, bar(17))
    # the first widening: the tune drifts a little left, from track 4's entry
    sec.ramp(2, "pan", to=54, start=bar(3), end=bar(17))
    # echoes: a little more through the build, then much more as the kick
    # falls away, so the tune trails them into `slack`
    sec.curve(2, "delay_send", [(bar(5), None), (bar(17), 30), (sec.steps - 1, 48)])
    sec.ramp(2, "reverb_send", to=30, start=0, end=sec.steps - 1)

    # ---- track 3: the pad. P1 P1 P2 P2 three times; the fourth time the
    # Eb4 struck at bar 15 is not taken back: one note, six bars long,
    # released one step before `slack`.
    # The first D4 lets go at bar 2 step 8, a beat before the held pair is
    # struck again: its release is over by then, which keeps the restrike to
    # 7 voices by the build's estimate (two held notes releasing, two struck,
    # kick, bass note, tick).
    step = 0
    for i, (name, bars) in enumerate([("P1", 2), ("P2", 2)] * 3 + [("P1", 2), ("P2", 6)]):
        n = bars * 16
        sec.note(3, step, c.MOVING[name], (RESTRIKE - 4) if i == 0 else n - 1, 90)
        step += n
    # G4 and A4: struck once more and held to the end and into `slack`.
    sec.note(3, RESTRIKE, c.HELD, (sec.steps - RESTRIKE) + HELD_INTO_SLACK, 88)

    sec.ramp(3, "filter_freq", to=85, start=0, end=bar(17))
    sec.ramp(3, "chorus_send", to=20, start=bar(5), end=bar(17))
    # FM depth, one line for the whole section. A two-bar swell inside each
    # dark pair; the resting value creeps up; the fourth swell only half
    # closes (bar 17), opens further than any before it (82; 85 is kept for
    # `turn`) while the kick thins, and closes on the last steps.
    pts = [(0, None)]
    for d, peak in zip(DARK_PAIRS, (70, 73, 76)):
        rest = rise(d, 1, 15, c.SWELL_BASE, 50)
        pts += [(bar(d) + 2, rest), (bar(d + 1), peak), (bar(d + 2) - 2, rise(d + 2, 1, 15, c.SWELL_BASE, 50))]
    pts += [(bar(15) + 2, 50), (bar(16), 76), (bar(17) + 8, 64),
            (bar(19) + 4, 82), (sec.steps - 2, c.SWELL_BASE)]
    sec.curve(3, "a_level", pts)

    # ---- track 4: the far voice at mid-distance, a little to the right.
    # Its sound is moved at once, in silence, but not on step 0: the far D5
    # of `current` bar 16 (ending one step before the boundary) is still
    # releasing there. By VOICE_SET only its reverb is left.
    for name, value in dict(c.VOICE_MID, pan=72, amp_release=VOICE_RELEASE).items():
        sec.set(4, name, value, at=VOICE_SET)
    for b, phrase, level in ANSWERS:
        sec.notes(4, c.scale(phrase, velocity=level), at=bar(b))
    sec.note(4, bar(20) + 12, "D5", 4 + LAST_D_INTO_SLACK, LAST_D_VELOCITY)

    # ---- the room: echoes last longer, the reverb is a little longer and
    # brighter. All three are at rest by the last step.
    sec.ramp("fx", "delay_feedback", to=45, start=0, end=bar(17))
    sec.ramp("fx", "reverb_decay", to=80, start=0, end=sec.steps - 1)
    sec.ramp("fx", "reverb_lowpass", to=68, start=0, end=sec.steps - 1)
