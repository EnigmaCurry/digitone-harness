"""Slack Water, section 5: `turn` (24 bars, song bars 59-82, 1:56 to 2:44).

The tide turns. By design: the tune gets its fifth note, the kick comes back
under the note the tune kept stopping on, the cell that slipped for 36 bars
is 16 steps long and sits on the bar, and the pad's moving voice rises a
whole tone (D to E) where it used to rise a semitone (D to Eb). Eight bars
later the bass leaves G for the first time since `eddies` and goes to C.
Then it runs, and then it starts to let go.

Shape: three phrases of eight bars.

  bars 1-8    arrival.    Bar 1: kick on the downbeat with the D5 that
                          statement 7 of `slack` owed, then E5 on beat 3,
                          long, in the deep room `slack` left; the pad's
                          bright chord (P3) comes up under it. From bar 2 the
                          five-note motif, one per bar. The room dries and
                          widens over bars 1-4. Track 4 enters in bar 5 with
                          the rising answer ("flow"), one note per bar: G4,
                          A4, then C5 in bar 8: the note the bass is about to
                          take. A ghost kick on step 14 of bar 8 marks the
                          place the second C will have.
  bars 9-16   the peak.   Bar 9: bass C2 on steps 10 and 14 under the bright
                          chord, the full swell, the kick at full velocity
                          and drive. "Flow" complete (G4 A4 C5 D5, bars 9-12).
                          After bar 10 nothing is added. "Flow" a third time
                          (bars 13-16) goes one step further, to E5, on beat
                          4 of bar 16, in unison with the tune's E5; the kick
                          leaves that one beat out, as it did in `current`
                          bar 16.
  bars 17-24  thinning.   The tune drops its Bb (G A D E: the notes of P4),
                          then throws single notes up an octave (A5 in bar
                          19, D6 in 21, G5 in 22, two in 23 and 24). Track 4
                          takes the Bb the tune dropped: G4, Bb4, A4 at half
                          speed in bars 19-20 (the head of the motif it will
                          carry in `open`), then rests. The kick's beats 2
                          and 4 fade, its pitch drop begins to shrink, the
                          second C goes (bars 21-22 have one).

Harmony: P3 and P1 alternate every two bars, P3 first (bars 1-2, 5-6, ...
21-22; bars 23-24 are P1). G4 and A4 are struck once on bar 1 step 0 and
held to bar 24 step 11; struck again on beat 4 of bar 24 and held into
`open` (HELD_INTO_OPEN). The bass's step 10 is G in bars 1-8; from bar 9 it
is C in every P3 bar and G in every P1 bar. The four beats are always G.

Cycles.
  - tune: 16 steps, locked to the bar from bar 2. Nothing slips any more.
  - a memory of the old cycle: the slipping cell met the bar line every
    third bar (`slack` bars 1, 4, 7, 10). Counted on, that is `turn` bars 3,
    6, 9, ... 24: in those bars the tune's G4 is leaned on (+8), as it was
    in `current` and `eddies` where cell and bar met. Three bars against
    the harmony's four: they coincide at bar 9 (the bass C) and bar 21.
  - kick: 16 steps, unvaried in bars 1-15 but for the ghost in bar 8.
  - harmony: 4 bars (P3 P3 P1 P1).

Slow lines (automation). Each starts from what `slack` left. All end by the
last step but one, except track 1 `lfo1_depth`, which by the plan ends
exactly on the boundary so that `open` can carry the same line on.
  - track 1: `drive` 70 -> 90 over bars 1-8, held, -> 80 over bars 17-24;
    `lfo1_depth` 76 -> 70 over bars 17-24 (the pitch drop shrinking; `open`
    takes it to 64 by its bar 9 at the same slope).
  - track 2: `amp_decay` 62 -> 46 (bars 2-4); `reverb_send` 58 -> 34 and
    `pan` 64 -> 46 (bars 1-4); `delay_send` 38 -> 50 (bars 2-5) -> 62 (bars
    17-24); `a_level` 95 -> 103 (bars 1-12) -> 95 (bars 17-24).
  - track 3: `filter_freq` 77 -> 90 (bars 1-4) -> 95 (bars 5-8);
    `reverb_send` 50 -> 36 (bars 1-4); `chorus_send` 20 -> 50 (bars 1-8);
    `amp_release` 50 -> 32 at step 0 (no pad note is sounding); `a_level`:
    one line, a two-bar swell in each P3 pair, peaks 68, 74, 85, 85, 72, 62.
  - track 4: set at step 0, in silence, between mid and near (`volume` 88,
    `reverb_send` 70, `delay_send` 60, `a_level` 62, `pan` 80); moved to
    `VOICE_NEAR` and `pan` 88 in the silence of bars 21-24, for `open`.
  - fx: `reverb_mix` 112 -> 100 (bars 1-3); `reverb_lowpass` 68 -> 80 (bars
    1-8); `delay_feedback` 35 -> 40 (bars 1-4) -> 46 (bars 17-24);
    `delay_width` 64 -> 84 (bars 1-8). `reverb_decay` stays at 96.
  - velocities: kick 108/100/106/100 in bars 1-8, `common.kick`'s
    112/104/110/104 in bars 9-16, then beats 1 and 3 down by 8 and beats 2
    and 4 down by 30 on one line to bar 24; the tune at 0.92 of the motif's
    in bar 2 rising to 1.0 at bar 9, falling to 0.80 from bar 17 to 24.
"""
import common as c

P3_BARS = (1, 2, 5, 6, 9, 10, 13, 14, 17, 18, 21, 22)      # the bright chord; the rest are P1

# How far the pad's G4 and A4, struck again on beat 4 of bar 24, ring into
# `open`, in steps: to its bar 16 step 0, since arrangement.md releases the
# pad during `open` bar 16. `open` must not strike G4 or A4 on track 3 before
# then; to end them elsewhere, change this (and say so).
HELD_INTO_OPEN = 15 * 16
RESTRIKE = 23 * 16 + 12             # bar 24 beat 4; the first pair ends one step before

PAD_RELEASE = 32                    # track 3 `amp_release` here (50 before): the moving voice
                                    # has gone about 2 steps after it is let go, not 3

# The tune, bar by bar. Notes of TIDE5 by index: 0 G4, 1 Bb4, 2 A4, 3 D5, 4 E5.
LEAN_EVERY = 3                      # bars 3, 6, ... 24: where the old cell would meet the bar line
DROPPED = {12: 1}                   # bar 12: no Bb4; the echo of the G4 stands in its place
                                    # (as in `eddies`), five bars before the Bb goes for good
GHOSTS = {7: (11, "D5", 38),        # ghost D5 one step before the E5: the old cell's ghost, on
          12: (11, "D5", 40),       # step 11 as in `current` and `eddies` (bars with no track 4 there)
          15: (15, "E5", 36)}       # a ghost E5 where the E5's own echo falls
LONG_E = {4: 4, 8: 4, 16: 6}        # the E5 let ring in the last bar of a phrase (3 otherwise)
NO_BB_FROM = 17                     # the thinning: G A D E, the notes of P4
# single notes thrown up an octave: bar -> indexes of TIDE5. E6 is not among
# them: it is the lone E's pitch, and `open` and `estuary` keep it.
UP = {19: (2,), 21: (3,), 22: (0,), 23: (2, 3), 24: (0, 2)}
UP_LEVEL = 0.72                     # the mallet an octave up measured 3 to 6 dB louder (instruments.md)

# Track 4. "Flow" (common.FLOW: G4 A4 C5 D5, "ebb" turned upside down), spread
# out one note per bar. (bar, step, pitch, length, velocity). Steps 10 and 14
# are the gaps of the tune's cell; no note starts on a downbeat where the
# pad's moving voice is struck, and the A4s of bars 10 and 14 are short (3
# steps; the echoes carry them) so that they have gone before the pad's D4,
# the kick and the end of the bass's second C meet on the next downbeat.
# (The A4s are in unison with the pad's held A4. Measured on the first take:
# bar 6 was 0.7 dB above its neighbours with that A4 at velocity 78, 5 long.)
FLOW_1 = [(5, 10, "G4", 5, 76), (6, 10, "A4", 4, 70),      # two notes over the bright chord,
          (8, 10, "C5", 5, 80)]                             # a bar's rest, then C5: a question
FLOW_2 = [(9, 14, "G4", 5, 84), (10, 10, "A4", 3, 82),     # the whole of it. The G4 starts on the
          (11, 10, "C5", 3, 86), (11, 14, "D5", 7, 92)]     # bass's second C; C5 and D5 in one bar
FLOW_3 = [(13, 10, "G4", 4, 84), (14, 10, "A4", 3, 82),    # and once more, one step further:
          (15, 10, "C5", 3, 86), (15, 14, "D5", 5, 90),     # the E5 on beat 4 of bar 16, with the
          (16, 12, "E5", 6, 88)]                            # tune's E5 and without the kick
# The head of the motif at half speed (onsets 0, 6, 12), begun on beat 2 of
# bar 19 so that it stays clear of the pad's D4 on the downbeat: G4, Bb4, A4,
# and no D. The Bb is the one the tune has just stopped playing; bars 19-20
# are P1 bars, so it sounds over D, not over E.
HEAD = [(19, 4, "G4", 4, 72), (19, 10, "Bb4", 4, 70), (20, 0, "A4", 6, 72)]

VOICE_HERE = dict(volume=88, reverb_send=70, delay_send=60, a_level=62, pan=80)
SWELLS = {1: 68, 5: 74, 9: 85, 13: 85, 17: 72, 21: 62}     # first bar of each P3 pair: peak `a_level`


def rise(x, first, last, lo, hi):
    """A value that goes from `lo` at `first` to `hi` at `last` and stays."""
    f = min(1.0, max(0.0, (x - first) / (last - first)))
    return lo + (hi - lo) * f


def compose(sec, s):
    bar = sec.bar
    rng = s.rng("turn")

    # ---- track 1: the kick, back on the downbeat after ten bars away.
    # Four beats and the step 10 note in every bar: the anchor.
    for b in range(1, 25):
        full = 0 if b >= 9 else -4                    # bars 1-8 a little under `common.kick`
        soft = rise(b, 16, 24, 0, 1)                  # the thinning, from bar 17
        v1 = round(112 + full - 8 * soft)
        v3 = round(110 + full - 10 * soft)
        v2 = round(104 + full - 30 * soft)            # beats 2 and 4 recede: `open` leaves them out
        if b in P3_BARS and b >= 9:
            # The second arrival: C2, longer and louder than any step 10 note
            # before it, and again on step 14 (not in bars 21-22).
            low = [(10, "C2", 3, round(94 - 6 * soft))]
            if b <= 18:
                low.append((14, "C2", 2, round(84 - 6 * soft)))
        else:
            low = [(10, "G1", 2, 88 if b >= 9 else 84)]
        hits = [(0, "G1", 2, v1), (4, "G1", 2, v2), (8, "G1", 2, v3)] + low
        if b != 16:                                   # bar 16: no beat 4. Track 4's E5 has it.
            hits.append((12, "G1", 2, v2))
        if b == 8:                                    # a ghost where the second C will fall
            hits.append((14, "G1", 1, 62))
        sec.notes(1, hits, at=bar(b))

    # the last 20 of `drive`, kept back since `current`: slowly (a fast move
    # under a ringing note lifts its tail, measured), full from bar 9
    sec.curve(1, "drive", [(0, None), (bar(9), 90), (bar(17), 90), (sec.steps - 1, 80)])
    # the pitch drop begins to shrink: half of the way back to the thud, to
    # end exactly on the boundary. `open` continues to 64 at its bar 9.
    sec.ramp(1, "lfo1_depth", to=70, start=bar(17), end=sec.steps)

    # ---- track 2: the tune.
    # Bar 1 finishes the half-speed statement `slack` left open: its D5 on
    # the downbeat, and then, eight steps on, where every statement of
    # `slack` had a gap, the fifth note. Both ring in the long decay and the
    # deep reverb `slack` left (those are taken back from bar 2).
    sec.note(2, 0, "D5", 4, 104)
    sec.note(2, 8, "E5", 8, 110)

    def cell(i, phrase):
        b = i + 2                                     # bar of this statement
        level = rise(b, 2, 9, 0.92, 1.0) - rise(b, 16, 24, 0, 0.20)
        out = []
        for k, (st, p, ln, v) in enumerate(c.scale(phrase, velocity=level)):
            if DROPPED.get(b) == k or (k == 1 and b >= NO_BB_FROM):
                continue
            if k < 3:
                v += rng.choice((-2, 0, 0, 2))        # D5 and E5 keep their weight
            if k == 0 and b % LEAN_EVERY == 0:
                v += 8
            if k == 4:
                ln = LONG_E.get(b, ln)
            if k in UP.get(b, ()):
                p, v = c.transpose([(0, p, 1, 1)], 12)[0][1], round(v * UP_LEVEL)
            out.append((st, p, ln, max(1, min(127, v))))
        if b in GHOSTS:
            st, p, v = GHOSTS[b]
            out.append((st, p, 1, v))
        return out

    sec.repeat(2, c.TIDE5, every=c.TIDE_BAR, start=bar(2), vary=cell)

    sec.ramp(2, "amp_decay", to=46, start=bar(2), end=bar(5))
    sec.ramp(2, "reverb_send", to=34, start=4, end=bar(5))
    sec.ramp(2, "pan", to=46, start=4, end=bar(5))
    # echoes: up to the level of the audition's busiest bars, then more as
    # the tune thins, so the notes thrown up an octave trail them
    sec.curve(2, "delay_send", [(bar(2), None), (bar(6), 50), (bar(17), 50), (sec.steps - 1, 62)])
    # the mallet's attack a little brighter toward the peak, and back
    sec.curve(2, "a_level", [(0, None), (bar(13), 103), (bar(17), 103), (sec.steps - 1, 95)])

    # ---- track 3: the pad. P3 P3 P1 P1, six times: the breath is now D to E.
    sec.set(3, "amp_release", PAD_RELEASE, at=0)
    sec.note(3, 0, c.HELD, RESTRIKE - 1, 92)
    step = 0
    for b in range(1, 25, 2):
        name = "P3" if b in P3_BARS else "P1"
        # the last D4 lets go on beat 3 of bar 24, a beat before the pair is
        # struck again (the same breath as `eddies` bar 2)
        sec.note(3, step, c.MOVING[name], (RESTRIKE - 4 - step) if b == 23 else 31, 92)
        step += 32
    sec.note(3, RESTRIKE, c.HELD, (sec.steps - RESTRIKE) + HELD_INTO_OPEN, 90)

    sec.curve(3, "filter_freq", [(0, None), (bar(5), 90), (bar(9), 95)])
    sec.ramp(3, "reverb_send", to=36, start=0, end=bar(5))
    sec.ramp(3, "chorus_send", to=50, start=0, end=bar(9))
    # FM depth, one line: a swell inside each bright pair, full (85) for the
    # first time in bars 9-10 and again in 13-14, smaller as the section thins
    pts = [(2, None)]
    for b, peak in SWELLS.items():
        pts += [(bar(b) + 4, c.SWELL_BASE), (bar(b + 1) + 2, peak), (bar(b + 2), c.SWELL_BASE)]
    sec.curve(3, "a_level", pts)

    # ---- track 4: the second voice, nearer than in `eddies` and further
    # right. Silent since `slack` bar 7, so its sound is moved at once.
    for name, value in VOICE_HERE.items():
        sec.set(4, name, value, at=0)
    for b, st, pitch, length, vel in FLOW_1 + FLOW_2 + FLOW_3 + HEAD:
        sec.note(4, bar(b) + st, pitch, length, vel)
    # in the silence of bars 21-24: all the way near, for `open` bar 1
    for name, value in dict(c.VOICE_NEAR, pan=88).items():
        sec.ramp(4, name, to=value, start=bar(21) + 8, end=bar(24))

    # ---- the room: the reverb steps back from `slack`'s level and
    # brightens; echoes a little longer and, for the first time, off centre.
    sec.ramp("fx", "reverb_mix", to=100, start=4, end=bar(4))
    sec.ramp("fx", "reverb_lowpass", to=80, start=0, end=bar(9))
    sec.curve("fx", "delay_feedback", [(0, None), (bar(5), 40), (bar(17), 40), (sec.steps - 1, 46)])
    sec.ramp("fx", "delay_width", to=84, start=0, end=bar(9))
