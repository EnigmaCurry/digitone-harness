"""Slack Water, section 6: `open` (16 bars, song bars 83-98, 2:44 to 3:16).

Out onto open water. By design: the voice that was far away in the first
minute is close and carries the whole tune at half speed; the tune's old
carrier, track 2, floats an octave above it, thins and stops; the kick loses
its remaining beats and its pitch drop and is the opening thud again; the
room is at its widest and longest. The section descends all the way.

Shape: 8 + 4 + 4 bars.

  bars 1-8    the tune, four times, on track 4 (32 steps each: G4 Bb4 A4 D5
              E5 on steps 0, 6, 12, 16, 24).
                1 (bars 1-2)  complete. Track 2 plays its last low note, E5,
                              in bar 1, a bar before track 4's first E5: the
                              note changes hands.
                2 (bars 3-4)  stops on D5. The E comes a beat late and an
                              octave up, from track 2: E6 on step 12 of
                              bar 4, the lone E's place in the bar.
                              (`estuary` bar 5 is the same shape with the
                              tracks exchanged: ticks G Bb A D, track 4 E6.)
                3 (bars 5-6)  complete, the fullest.
                4 (bars 7-8)  complete, plain, softer.
              Kick on beats 1 and 3 with the step 10 note. Beat 3 fades from
              bar 5 and has gone by bar 9: what is left is the heartbeat.
  bars 9-12   "ebb" as it first was, falling (D5 C5 A4 G4), at half speed,
              once. Its D5 takes over from the E5 of statement 4. Heartbeat
              alone (steps 0 and 10), now a thud. Track 2 down to one note a
              bar. Bar 12 is the breath: track 4 has stopped, the thud leaves
              out step 10, and track 2 plays E6 on step 12 once more.
  bars 13-16  the tune at quarter speed (onsets 0, 12, 24, 32, 48), so its
              E5 falls on bar 16 step 0 and is held across the boundary.
              Track 2's last two notes (G5, A5) are in bar 13. The pad is let
              go on bar 16 step 0, under that E5, with a long release: bar 16
              is thud, E5 and the room.

Harmony: the two-bar breath goes on from `turn`: P3 (E4) in bars 1-2, 5-6,
9-10, P1 (D4) in bars 3-4, 7-8, 11-12, then P3 for bars 13-15. G4 and A4 are
not struck here: they sound from `turn` bar 24 to bar 16 step 0. Step 10 of
the bass is C2 under P3 and G1 under P1; the beats are G1.

Cycles.
  - track 4: 32 steps (bars 1-8), on the bar line. Nothing slips.
  - track 2: 16-step cell, an octave up, without Bb and without E (G5, A5,
    D6). Which two of the three sound rotates every three bars (G D / A D /
    G A), so it is the old three-bar period, still in phase: the bars that
    begin with a leaned G5 are 3, 6, 9, 12, the bars where the slipping cell
    would have met the bar line. Against track 4's two bars and the
    harmony's four it comes round every twelve.
  - kick / heartbeat: 16 steps, the anchor.

Slow lines (automation). Each starts from what `turn` left and all end by
the last step but one, so `estuary` may start anything on its step 0.
  - track 1: `lfo1_depth` 70 -> 64 (bars 1-8, the slope `turn` began);
    `drive` 80 -> 40 (bars 1-8) -> 20 (bars 9-12); `amp_decay` 66 -> 80
    (bars 5-8).
  - track 2: `volume` 82 -> 70 and `delay_send` 62 -> 84 (bars 1-8);
    `reverb_send` 34 -> 64 (bars 1-10); `amp_decay` 46 -> 36 (bars 1-6);
    `pan` 46 -> 40 (bars 1-4).
  - track 3: `chorus_send` 50 -> 80 (bars 1-8); `filter_freq` 95 -> 72
    and `volume` 72 -> 62 (bars 9-16); `a_level` one line: gentle swells
    in the P3 pairs of bars 1-10 (peaks 62, 58, 50), none after;
    `amp_release` 32 -> 90 (bars 13-14), for the letting go in bar 16.
  - track 4: at `VOICE_NEAR` for bars 1-8; over bars 9-16 it recedes
    (`volume` 93 -> 82, `reverb_send` 45 -> 76, `a_level` 78 -> 64) and
    comes in from the right (`pan` 88 -> 74).
  - fx: `delay_feedback` 46 -> 52 (bars 1-4), held, -> 40 (bars 13-16);
    `delay_width` 84 -> 104 (bars 1-6); `reverb_decay` 96 -> 112 (bars
    1-16); `reverb_mix` 100 -> 106 (bars 5-16); `reverb_lowpass` 80 -> 90
    (bars 1-8).
  - velocities: track 4 at 0.84, 0.80, 0.90, 0.78 of the motif's for the
    four statements, "ebb" from 0.64 down to 0.54, the quarter-speed
    statement at about 0.5; track 2 from 0.78 to 0.50 of 0.72 of the motif's.
"""
import common as c

BARS = 16
P3_BARS = (1, 2, 5, 6, 9, 10, 13, 14, 15, 16)      # the bright chord (bass C); the rest are P1 (G)

# ---- track 4: the tune. Lengths are written out: sung, not ticked. The E5
# ends two steps before the bar line, so that track 4 has let go before the
# pad's moving voice is struck there (voices).
HALF = c.stretch(c.TIDE5, 2)                        # onsets 0, 6, 12, 16, 24
HALF_LENGTHS = (5, 5, 3.5, 6, 6)                    # the D5 has gone before E5, kick and shimmer meet on beat 3
# statement -> (velocity scale, notes kept)
STATEMENTS = [
    (0.84, (0, 1, 2, 3, 4)),       # complete
    (0.80, (0, 1, 2, 3)),          # stops on D5; track 2 answers with E6 in bar 4
    (0.90, (0, 1, 2, 3, 4)),       # complete, the fullest
    (0.78, (0, 1, 2, 3, 4)),       # complete, plain; its E5 falls to the D5 of "ebb"
]
EBB_SLOW = c.stretch(c.EBB, 2)                      # D5 0, C5 8, A4 20, G4 32
EBB_LENGTHS = (7, 11, 11, 20)                       # the G4 hangs into bar 12
EBB_LEVELS = (0.64, 0.60, 0.57, 0.54)               # each note softer: it falls in level as in pitch
QUARTER = c.stretch(c.TIDE5, 4)                     # onsets 0, 12, 24, 32, 48
QUARTER_LENGTHS = (10, 10, 7, 14, 20)               # the E5 (bar 16 step 0) ends at `estuary` bar 1 step 4
# Quiet: measured on the first take, bars 13-16 with these notes at 0.74 were
# as loud as bars 5-8 (a long note at `VOICE_NEAR` fills the bar). The E5 a
# little above the rest: it is the arrival, and bar 16 leaves it alone.
QUARTER_LEVELS = (0.52, 0.50, 0.50, 0.52, 0.56)

# ---- track 2: the shimmer. The cell an octave up, without Bb and without
# E: indexes into SHIMMER (0 G5 on step 0, 1 A5 on step 6, 2 D6 on step 8).
SHIMMER = c.transpose(c.thin(c.TIDE5, [0, 2, 3]), 12)
ROTATION = [(0, 2), (1, 2), (0, 1)]                 # by bar, period 3: G D / A D / G A
ONLY = {10: (2,), 11: (1,), 12: (0,), 13: (0, 1)}   # thinning: one note a bar, then the last two
LAST_SHIMMER_BAR = 13
UP_LEVEL = 0.72                                     # as in `turn`: the octave above measured louder
# Notes outside the rotation: (bar, step, pitch, length, velocity).
#  - bar 1: E5, low, track 2's last note in the old octave, a bar before
#    track 4 sings its first E5.
#  - bars 4 and 12: E6 on step 12, where the motif's fifth note belongs and
#    where the lone E stood in `sluice` and will stand in `estuary`.
E_NOTES = [(1, 12, "E5", 3, 70), (4, 12, "E6", 3, 50), (12, 12, "E6", 3, 42)]

# The reverb's lowpass at the room's widest. Measured on the first whole
# take: the high band of bars 1-8 here was 2 to 7 dB under `turn`'s and the
# air band 6 to 14 dB under. The final review tried 108 by bar 7 to make the
# room measure brighter: no measurable change (high band within 0.6 dB of
# the take with 90 in six bars of eight, lower in the other two; air band 1
# to 3 dB lower), so it is 90 again. What the high band lacks here is in the
# sources, not in the reverb's filter.
REVERB_LOWPASS = 90

SWELLS = {1: 62, 5: 58, 9: 50}                  # first bar of each P3 pair: peak pad `a_level`


def fall(x, first, last, hi, lo):
    """A value that goes from `hi` at `first` to `lo` at `last` and stays."""
    f = min(1.0, max(0.0, (x - first) / (last - first)))
    return hi + (lo - hi) * f


def sing(phrase, lengths, level, keep=None):
    """A phrase with its lengths written out and its velocities scaled:
    `level` is one number, or one per note."""
    out = []
    for k, (st, p, _, v) in enumerate(phrase):
        if keep is None or k in keep:
            lv = level[k] if isinstance(level, tuple) else level
            out.append((st, p, lengths[k], round(v * lv)))
    return out


def compose(sec, s):
    bar = sec.bar
    rng = s.rng("open")

    # ---- track 1: kick on beats 1 and 3 (beats 2 and 4 faded out over the
    # end of `turn` and are not played), then the heartbeat alone.
    for b in range(1, BARS + 1):
        low = "C2" if b in P3_BARS else "G1"
        if b <= 8:
            hits = [(0, "G1", 2, 105 - b),                                   # 104 ... 97
                    (10, low, 3 if low == "C2" else 2, 86 if low == "C2" else 84)]
            # beat 3: steady for four bars, then fading out: 98 96 94 92 86 78 68 56
            hits.append((8, "G1", 2, round(fall(b, 1, 4, 98, 92) if b <= 4 else fall(b, 5, 8, 86, 56))))
            if b == 4:
                hits.append((14, "G1", 1, 58))        # a ghost, as in `turn` bar 8, into statement 3
        else:
            # the thud of `sluice`: steps 0 and 10, longer notes
            hits = [(0, "G1", 3, round(fall(b, 9, 16, 102, 96)))]
            if b != 12:                               # bar 12: the breath, no step 10
                hits.append((10, low, 3, (90 if low == "C2" else 88) + rng.choice((-2, 0, 0))))
        sec.notes(1, hits, at=bar(b))

    # the pitch drop goes: the second half of the line `turn` began
    sec.ramp(1, "lfo1_depth", to=64, start=0, end=bar(9))
    sec.curve(1, "drive", [(0, None), (bar(9), 40), (bar(13), 20)])
    sec.ramp(1, "amp_decay", to=80, start=bar(5), end=bar(9))

    # ---- track 2: the shimmer, bars 1-13.
    def cell(i, phrase):
        b = i + 1
        if b > LAST_SHIMMER_BAR:
            return None
        keep = ONLY.get(b, ROTATION[i % 3])
        level = UP_LEVEL * fall(b, 1, LAST_SHIMMER_BAR, 0.78, 0.50)
        out = []
        for k, (st, p, ln, v) in enumerate(c.scale(phrase, velocity=level)):
            if k not in keep:
                continue
            if k == 0 and b % 3 == 0:
                v += 6                                # the lean of the old three-bar cycle
            elif b >= 5:
                st += rng.choice((0, 0, 0.12, 0.25))  # from bar 5 every note but the leaned G5 may be a
                                                      # little late: it begins to float (the kick does not)
            out.append((st, p, ln, v + rng.choice((-2, 0, 2))))
        return out

    sec.repeat(2, SHIMMER, every=c.TIDE_BAR, vary=cell)
    for b, st, pitch, length, vel in E_NOTES:
        sec.note(2, bar(b) + st, pitch, length, vel)

    sec.ramp(2, "volume", to=70, start=0, end=bar(9))
    sec.ramp(2, "delay_send", to=84, start=0, end=bar(9))
    sec.ramp(2, "reverb_send", to=64, start=0, end=bar(11))
    sec.ramp(2, "amp_decay", to=36, start=0, end=bar(7))
    sec.ramp(2, "pan", to=40, start=0, end=bar(5))

    # ---- track 3: the pad's moving voice only (G4 and A4 are sounding,
    # struck in `turn` bar 24, to bar 16 step 0).
    step = c.breath(sec, [("P3", 2), ("P1", 2), ("P3", 2), ("P1", 2), ("P3", 2), ("P1", 2)])
    sec.note(3, step, c.MOVING["P3"], bar(16) - step, 90)        # bars 13-15, let go with the pair

    sec.ramp(3, "chorus_send", to=80, start=0, end=bar(9))
    # closing from bar 9, far enough to be a fall in level too (measured in
    # the palette: about 3 dB between 100 and 70)
    sec.ramp(3, "filter_freq", to=72, start=bar(9), end=sec.steps - 1)
    # ... and stepping back. Measured on the second take: with track 4 some
    # 6 dB softer, bars 13-15 were still at -22.5 dBFS, as loud as bars 3-4.
    # The pad (three voices, open filter, chorus) is what holds the level, so
    # the descent has to be the pad's. `estuary` inherits it quiet and dark,
    # which is what four voices at energy 1 need.
    sec.ramp(3, "volume", to=62, start=bar(9), end=sec.steps - 1)
    # FM depth, one line: a gentle swell in each bright pair, smaller each
    # time, and none in bars 13-16 (the bars with a swell measured about 2 dB
    # more mid band than the bars without)
    pts = [(2, None)]
    for b, peak in SWELLS.items():
        pts += [(bar(b) + 4, c.SWELL_BASE), (bar(b + 1) + 2, peak), (bar(b + 2), c.SWELL_BASE)]
    sec.curve(3, "a_level", pts)
    # a long release for the one time the whole pad is let go (0.7 s by the
    # player's estimate, over before `estuary` strikes P4)
    sec.ramp(3, "amp_release", to=90, start=bar(13), end=bar(15))

    # ---- track 4: the principal voice.
    for i, (level, keep) in enumerate(STATEMENTS):
        sec.notes(4, sing(HALF, HALF_LENGTHS, level, keep), at=bar(1 + 2 * i))
    sec.notes(4, sing(EBB_SLOW, EBB_LENGTHS, EBB_LEVELS), at=bar(9))
    sec.notes(4, sing(QUARTER, QUARTER_LENGTHS, QUARTER_LEVELS), at=bar(13))

    # from bar 9 it steps back and drifts in from the right: not far yet
    # (`estuary` does that). The pan because, measured on the first take, the
    # last bars leaned 1.6 and 2.5 dB right with this voice alone at 88.
    sec.ramp(4, "volume", to=82, start=bar(9), end=sec.steps - 1)
    sec.ramp(4, "reverb_send", to=76, start=bar(9), end=sec.steps - 1)
    sec.ramp(4, "a_level", to=64, start=bar(9), end=sec.steps - 1)
    sec.ramp(4, "pan", to=74, start=bar(9), end=sec.steps - 1)

    # ---- the room: widest and longest.
    sec.curve("fx", "delay_feedback", [(0, None), (bar(5), 52), (bar(13), 52), (sec.steps - 1, 40)])
    sec.ramp("fx", "delay_width", to=104, start=0, end=bar(7))
    sec.ramp("fx", "reverb_decay", to=112, start=0, end=sec.steps - 1)
    sec.ramp("fx", "reverb_mix", to=106, start=bar(5), end=sec.steps - 1)
    sec.ramp("fx", "reverb_lowpass", to=REVERB_LOWPASS, start=0, end=bar(9))
