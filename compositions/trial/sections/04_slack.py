"""Slack Water, section 4: `slack` (10 bars, song bars 49-58, 1:36 to 1:56).

The current stands still. By design: no kick, no bass, no sixth degree. The
tune that the ticks turned into is alone for the first time, at half speed,
in a room that deepens and narrows around it, and it keeps stopping one note
short. Seven statements of the four-note motif; the seventh is cut off by
the section's end and finished by `turn`.

The half-speed cell is 24 steps (`stretch(TIDE4, 2)`: onsets 0, 6, 12, 16),
started at step 0, where the 12-step cell of `current` and `eddies` came
back to the bar line. It is never reset. It meets the bar line at bars 1, 4,
7 and 10.

  statement  local step   bars          what
  1          0            1 to 2.2      plain, at the level `eddies` left the
                                        tune (0.84 of the motif's). Its D5 is
                                        in unison with track 4's D5, held over
                                        from `eddies`.
  2          24           2.3 to 3      the same, a little softer. Track 4's
                                        D5 lets go at step 32, so this D5 (step
                                        40) is the first the tune says alone.
  3          48           4 to 5.2      on the bar line. G, Bb, A, and then no
                                        D: the rise is refused. 12 steps with
                                        nothing played; only the A's echoes
                                        (3, 6, 9 steps after it).
  4          72           5.3 to 6      plain again, its D5 held longer. Then
                                        track 4, far off, on step 12 of bar 6
                                        (where the lone E of `sluice` stood,
                                        and where the fifth note belongs): not
                                        E but A4, with its echoes 3 and 6
                                        steps later.
  5          96           7 to 8.2      on the bar line, an octave lower: G3
                                        Bb3 A3 D4. Its last note is the D4 the
                                        pad has been missing all section.
  6          120          8.3 to 9      back up, the quietest, and dragging:
                                        each note a little later than the grid
                                        (0, 1/4, 1/2, 1/2 step).
  7          144          10            on the bar line and exactly on the
                                        grid. The pad lets go as it starts.
                                        G4, Bb4, A4; the D5 belongs to step 16,
                                        which is `turn` bar 1 step 0, and is
                                        written there. Beat 4: one A4 and the
                                        room.

Shape: bars 1-3 the tune as it was, the room growing; bars 4-6 it falters
and is answered from far away; bars 7-9 it sinks and nearly stops; bar 10 it
starts again, alone, and is not allowed to finish.

Other tracks.
  - Track 1: nothing, and its sound is not touched (`lfo1_depth` 76, `drive`
    70, `amp_decay` 66, as `current` left it). `turn` finds it free.
  - Track 3: no notes written here. The G4 and A4 struck in `eddies` bar 2
    are P0, and they end at step 144 (bar 10 step 0), set by
    `HELD_INTO_SLACK` in `03_eddies.py`.
  - Track 4: the D5 from `eddies` (to step 32), then the one A4.

Slow lines (automation). Each starts from what `eddies` left; none crosses
the end of the section.
  - the room deepens, bars 1-4: fx `reverb_decay` 80 -> 96, `reverb_mix`
    100 -> 112; track 2 `reverb_send` 30 -> 58; and the tune rings longer,
    track 2 `amp_decay` 48 -> 62.
  - the pad recedes, bars 1-8: track 3 `filter_freq` 85 -> 77 and
    `reverb_send` 30 -> 50.
  - the width closes, bars 1-8: track 2 `pan` 54 -> 64, track 4 `pan`
    72 -> 64.
  - echoes: fx `delay_feedback` 45 -> 50 through bar 8, then down to 35 over
    bars 9-10; track 2 `delay_send` 48 -> 38 over bars 9-10. Both so that
    the downbeat of `turn` is clean.
  - track 4's held D5 fades under the tune: `volume` 84 -> 58 (bar 1 step 12) -> 40
    (bar 2 step 14). Then, while it is silent (bars 3-5), the voice moves back
    toward the far voice: `volume` 40 -> 77, `reverb_send` 90 -> 112.
  - velocities: statements at 0.84, 0.78, 0.74, 0.76, 0.80, 0.60, 0.70 of
    the motif's.
"""
import common as c

CELL = 2 * c.TIDE_CELL              # 24 steps: the four-note cell at half speed
TUNE = c.stretch(c.TIDE4, 2)        # onsets 0, 6, 12, 16; each note 4 steps

# One entry per statement: velocity as a share of the motif's, and what is
# done to it. `eddies` left the tune at 0.84.
LEVELS = (0.84, 0.78, 0.74, 0.76, 0.80, 0.60, 0.70)
REFUSED = 2                         # statement 3 (counted from 0): no D
LOW = 4                             # statement 5: an octave down
DRAGGED = 5                         # statement 6: behind the grid
DRAG = (0, 0.25, 0.5, 0.5)          # steps late, note by note
CUT = 6                             # statement 7: its D5 is `turn`'s first note

# Track 4's one answer: A4 on step 12 of bar 6, the place in the bar where
# the lone E stood in `sluice` and where the motif's fifth note belongs.
# Eight steps long, into bar 7, ending as statement 5 begins.
ANSWER = (6, 12, "A4", 8, 58)
# Track 4's `volume` under the D5 held over from `eddies` (84 there): at the
# fourth beat of bar 1 and just before the note ends (step 32). Level follows
# about the square of the value (instruments.md): 58 is -3.2 dB, 40 -6.4 dB.
D_FADE = (58, 40)


def compose(sec, s):
    bar = sec.bar

    # ---- track 2: the tune alone, at half speed. Seven statements.
    def statement(i, phrase):
        out = c.scale(phrase, velocity=LEVELS[i])
        if i == 1:
            # a little more on the D5: the first one the tune says alone
            out = [(st, p, ln, v + (4 if k == 3 else 0)) for k, (st, p, ln, v) in enumerate(out)]
        if i == REFUSED:
            out = c.thin(out, [0, 1, 2])
        if i == 3:
            # the D5 is let ring: the answer from track 4 comes in under it
            out = [(st, p, 8 if k == 3 else ln, v) for k, (st, p, ln, v) in enumerate(out)]
        if i == LOW:
            out = c.transpose(out, -12)
        if i == DRAGGED:
            out = [(st + DRAG[k], p, ln, v) for k, (st, p, ln, v) in enumerate(out)]
        if i == CUT:
            out = c.thin(out, [0, 1, 2])
        return out

    sec.repeat(2, TUNE, every=CELL, vary=statement)

    # the tune rings longer and stands further back in the room (bars 1-4)
    sec.ramp(2, "amp_decay", to=62, start=0, end=bar(5))
    sec.ramp(2, "reverb_send", to=58, start=0, end=bar(5))
    # the width closes: back to the centre by bar 8
    sec.ramp(2, "pan", to=64, start=0, end=bar(8))
    # fewer echoes under the last, unfinished statement
    sec.ramp(2, "delay_send", to=38, start=bar(9), end=sec.steps - 1)

    # ---- track 3: P0 is the pair held over from `eddies`; nothing is
    # struck. It dims and moves back in the room while the tune is exposed.
    sec.ramp(3, "filter_freq", to=77, start=0, end=bar(9))
    sec.ramp(3, "reverb_send", to=50, start=0, end=bar(9))

    # ---- track 4: the D5 from `eddies` ends at step 32. While it is silent
    # the voice moves back toward where it was in `sluice`; then one note.
    sec.ramp(4, "pan", to=64, start=0, end=bar(8))
    # The held D5 fades as the tune takes over. Measured on the first take
    # without this: bars 1-2 at RMS -19.9 dBFS, 2 dB above the last bar of
    # `eddies` and right of centre by 1.2 to 1.5 dB: one sustained note on
    # track 4 carried more level than everything else together.
    # (The transitions stage moved the first point from step 16 to step 12
    # and lowered the note's velocity in `eddies`: bar 1 still had more mid
    # band than the bars before it.)
    sec.curve(4, "volume", [(0, None), (12, D_FADE[0]), (30, D_FADE[1])])
    # in silence: back up to the far voice's level, and into the reverb
    sec.ramp(4, "volume", to=c.VOICE_FAR["volume"], start=bar(3) + 8, end=bar(6))
    sec.ramp(4, "reverb_send", to=112, start=bar(3) + 8, end=bar(6))
    b, st, pitch, length, vel = ANSWER
    sec.note(4, bar(b) + st, pitch, length, vel)

    # ---- the room: deeper over bars 1-4, then it stays. Echoes last a
    # little longer through bar 8 and are damped under bars 9-10.
    sec.ramp("fx", "reverb_decay", to=96, start=0, end=bar(5))
    sec.ramp("fx", "reverb_mix", to=112, start=0, end=bar(5))
    sec.curve("fx", "delay_feedback", [(0, None), (bar(9), 50), (sec.steps - 1, 35)])
    # The overall level, ridden 1.6 dB under full since `sluice` bar 1
    # (final review; see `FIRST_HALF_VOLUME` in common.py), comes back on one
    # line over bars 2-10: eleven values in eighteen seconds, under a
    # texture with no kick and no bass. `turn` starts at the full level.
    c.restore_level(sec, bar(2), sec.steps - 1)
