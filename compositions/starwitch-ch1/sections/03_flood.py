"""flood: 56 bars, 0:58 to 1:54. The first peak: THRONE laid across a kit that keeps time.

`kneeling` stopped a quarter of a second ago, dry, stuck on Ab. On the step
of 0:58 the G it wanted arrives as the Queen's: kick, bass and a wall of
driven fifths at once, and from there her riff (THRONE: G long, Ab, G, Db
sliding down into G) goes round on its own cycle of 27 steps while the kit
plays the band's half-time on 16 (kick on one bar line, snare on the next).
27 against 16: every cycle lies somewhere else on the kit, and the cycle
does not meet a bar line again until its ninth start, at bar 28. A kick
lands with every Db wherever that falls: the kit is being dragged.

A bar is one second and 8 steps; a measure is 2 bars. By design:

  WAVE ONE (0:58, energy 8)
  bars    THRONE (bass G1.., wall G2+D3..)          kit                    track 4
  1-27    eight cycles, from steps 0, 27, 54, 81,   kick on odd bars,      the shriek from
          108, 135, 162, 189 (bar 1 step 0; bar 4   snare on even bars;    bar 2: C8, D8
          step 3; bar 7 step 6; bar 11 step 1;      a kick with each Db    (bar 9.9), E8
          bar 14 step 4; bar 17 step 7; bar 21      (steps 20, 47, 74,     (bar 18.3), each
          step 2; bar 24 step 5)                    101, 128, 155, 182,    bent up a tone;
                                                    209)                   ends at bar 26
  28-29   the ninth start is ON the bar line (with  snare, kick
          the snare): G, Ab, and it is cut off
          on the Ab at the bar line of 1:27

  WAVE TWO (1:27, energy 7)
  30-33   DEFIANCE: the band in exact time. Two     kick on CELL's hits    silent from here
          measures of CELL on G: wall in fifths,
          dry, bass and kick on every hit. The
          second measure is not finished:
  33.7    THRONE comes back at bar 33 step 5.5,     a kick with it
          a quarter of a bar and half a step
          before the measure CELL was going to
          reach, where its pickup would have been
  34-53   six cycles from steps 261.5, 288.5,       kick alone on even     nothing
          315.5, 342.5, 369.5, 396.5: every entry   bars; a kick with
          now between the 16ths. Numb: the wall's   the Db three times
          filter closes, the sends come down, the   more (to bar 42);
          fifth cycle has no wall on its Db, the    softer from bar 44,
          sixth ends on a held G                    last kick bar 52
  53-56   the last G: wall to bar 56 step 4, bass
          held across the boundary into `floor`

The grid restarts at bar 30 (the cue at 1:27 falls on the second bar of a
measure, and the cue wins: concept.md), so the kick of wave two is on even
bars.

Three timescales:
  - between repetitions: THRONE never changes a note, and never lies on
    the kit the same way twice. Where its Db kick falls within two steps of
    a snare the snare is knocked out (bars 10 and 24), and where it falls a
    step after a kick the kick comes late with it (bar 27).
  - the phrase: the shriek's three notes (8, 8 and 8 bars); eight cycles,
    then the one that meets the bar line and is cut; four bars of CELL;
    six cycles losing things one at a time.
  - the section: the room floods through wave one (reverb and delay sends
    and delay feedback rising to bar 20); from bar 36 to the end the top
    closes, the sends fall and the level comes down to where `floor` begins.

Voices: wall 2 (4 for a moment at each change of chord, while the old
chord's release sounds), bass 1 (2 at a change), kit 1, shriek 1: 5 to 8.
The build's estimate does not know the wall's release (common.py,
ESTIMATE_RELEASE), so the 8 is counted here by hand: it is why the wall's
and the bass's releases are shorter than WALL's and VERDICT_BASS's, and why
the kick of bar 27 gives way to the Db's.
"""
import common as c

CYCLE = c.THRONE_CYCLE          # 27 steps
DB_AT = 20                      # THRONE's Db, steps into a cycle
LAST_G = 23.5                   # ... and the G it falls to

# ---------------------------------------------------------------- sounds
# WALL and VERDICT_BASS as the listener approved them in the audition's
# flood, with shorter releases (voices: see above) and the sends where the
# flood starts. The sends rise from here.
WALL_RELEASE = 36               # about 0.3 s; WALL has 60
# `filter_freq` 66, not WALL's 60: measured here at 60, the first wave's
# speech band was -28.7 where the ladder's 8 has -25, and the second's -32.4.
WALL_FILTER = 66
FLOOD_WALL = c.WALL | dict(amp_release=WALL_RELEASE, reverb_send=50, delay_send=0, filter_freq=WALL_FILTER)
FLOOD_BASS = c.VERDICT_BASS | dict(amp_release=24, volume=90)     # 96 measured a peak of -5.0; the weight is not what is short
KICK = "G1"
KICK_V, SNARE_V, DB_KICK_V = 106, 106, 110        # kicks at 112 and 118 measured a peak of -4.6 with the room flooded

FLOODED = 20                    # the bar by which the room is more tail than note
WALL_REVERB_TOP, WALL_DELAY_TOP, BASS_REVERB_TOP, FEEDBACK_TOP = 112, 60, 35, 48
WALL_VOLUME_FLOODED, BASS_VOLUME_FLOODED = 83, 84   # from WALL's 88 and the bass's 90, as the tail takes over    # feedback stays under 56

# ---------------------------------------------------------------- wave one
WAVE1_CYCLES = 8                # 8 x 27 = 216 steps = 27 bars exactly
# The ninth cycle starts on a bar line and gets as far as its Ab.
CUT_OFF = [(0, "G1", 8.5, 112), (9, "Ab1", 6.5, 104)]
# The shriek: (step, pitch, length, velocity). Each is bent up a whole tone
# over its length, so each restrike starts where the last one had got to.
SHRIEKS = [(8, c.SHRIEK_NOTES[0], 56, 84), (71, c.SHRIEK_NOTES[1], 60, 88), (138, c.SHRIEK_NOTES[2], 62, 92)]

# ---------------------------------------------------------------- wave two
DEFIANCE_BAR = 30               # 1:27
RETURN = 261.5                  # bar 33 step 5.5: THRONE again (placed)
WAVE2_CYCLES = 6
WAVE2_VELOCITY = (0.96, 0.94, 0.92, 0.88, 0.84, 0.80)
WAVE2_DB_KICKS = 3              # the kit is dragged three times more, then left alone
WAVE2_REVERB = 84
FILTER_CLOSED = 62             # the wall's filter at the end (WALL_FILTER at the start). Closing to 52 measured -32.4 in the row's speech band
# Where the level ends. The wall stays up and the bass goes down: with the
# wall at 66 the last two bars measured -35 and -41 in the speech band, a
# bass note and little else.
WALL_VOLUME_END, BASS_VOLUME_END = 78, 54
NO_DB = (0, 1, 2, 4)            # indexes into THRONE: the cycle without its Db chord
LEAN = (0, 1, 2)                # G Ab G


def compose(sec, s):
    bar = sec.bar
    END = sec.steps                               # 448: 1:54
    W2 = bar(DEFIANCE_BAR)                        # 232: 1:27

    # ================================================================ before the cut
    # `kneeling` left all three tracks silent from its bar 33 step 6 (track
    # 1 from step 4) for exactly this: states set 1.5 steps or more before
    # their notes, no two tracks on the same step.
    sec.set(1, "volume", c.KIT["volume"], at=-2.5)          # the kit at full weight (it was 100 and 20)
    sec.set(1, "drive", c.KIT["drive"], at=-2.5)
    c.state(sec, 2, FLOOD_BASS, at=-2.25)
    sec.set("fx", "reverb_decay", c.REVERB_VAST["reverb_decay"], at=-2)     # nothing is in the reverb
    c.state(sec, 3, FLOOD_WALL, at=-1.75)
    c.state(sec, 4, c.SHRIEK, at=2)                         # track 4's first sound in the piece is at bar 2

    hits = []                                     # the whole section's kit, given to c.drums once

    # ================================================================ WAVE ONE, bars 1-29 (0:58)
    # Cue, on the step: kick, bass G1 and wall G2+D3 together, at full
    # level, with no swell before them. This is the first of eight cycles.
    for i in range(WAVE1_CYCLES):
        at = i * CYCLE
        c.throne(sec, 2, at)
        c.throne(sec, 3, at, up=12, fifths=True)
    # The ninth: on the bar line of bar 28, G and Ab, cut off at 1:27.
    at9 = WAVE1_CYCLES * CYCLE                    # 216 = bar 28 step 0
    c.throne(sec, 2, at9, phrase=CUT_OFF)
    c.throne(sec, 3, at9, phrase=CUT_OFF, up=12, fifths=True)

    # The kit: the band's half-time, heavy and unmoved. No fills.
    kit = [(bar(b), "k" if b % 2 else "s", KICK_V if b % 2 else SNARE_V) for b in range(1, DEFIANCE_BAR)]
    # ... and dragged: a kick with every Db of THRONE. A snare within two
    # steps of it is knocked out (one track cannot switch from snare to kick
    # that fast: common.drums), and a kick a step before it gives way.
    for i in range(WAVE1_CYCLES):
        db = i * CYCLE + DB_AT
        kit = [h for h in kit if not (h[1] == "s" and abs(h[0] - db) <= 2) and not (h[1] == "k" and 0 <= db - h[0] <= 1)]
        kit.append((db, "k", DB_KICK_V))
    # The snare of bar 28 falls with THRONE's ninth start, everything at
    # once in a flooded room: the hottest bar measured (peak -4.1). Softer.
    kit = [(st, k, 96 if st == bar(28) else v) for st, k, v in kit]
    hits += kit

    # The shriek, wave one only: one held note above the speech band,
    # bending slowly upward, struck three times.
    for st, pitch, ln, vel in SHRIEKS:
        sec.note(4, st, pitch, ln, vel)
        sec.bend(4, [(st, 0), (st + ln, 1)])
        sec.bend(4, [(st + ln + 4.5, 0)])         # let go once the release (50, about 0.4 s) is over

    # The room floods: by bar 20 it is more tail than note.
    flooded = bar(FLOODED)
    sec.ramp(3, "reverb_send", to=WALL_REVERB_TOP, start=0, end=flooded)
    sec.ramp(3, "delay_send", to=WALL_DELAY_TOP, start=bar(5), end=flooded)
    sec.ramp(2, "reverb_send", to=BASS_REVERB_TOP, start=0, end=flooded)
    sec.ramp("fx", "delay_feedback", to=FEEDBACK_TOP, start=0, end=flooded)
    # As the tail comes up the notes go down a little under it (bars 14-20).
    # Without this the flooded bars 23-28 peaked at -4.1 to -5.1 in four
    # takes; the README's swell that reached -0.8 was this same gesture.
    sec.ramp(3, "volume", to=WALL_VOLUME_FLOODED, start=bar(14), end=flooded)
    sec.ramp(2, "volume", to=BASS_VOLUME_FLOODED, start=bar(14), end=flooded)

    # ================================================================ bars 30-33 (1:27): defiance
    # Cue, on the step. THRONE stops on the bar line and the band answers
    # in exact time: CELL on G, the riff's rhythm, driven, for four bars.
    # The wall keeps the drive it has. What changes is set while the Ab is
    # still held, two steps before the cue, and none of it is heard on a
    # sustaining note: the sends go to 0 (the flood's tail goes on dying in
    # the room; nothing new is put into it), the attack to 0 for the hits,
    # and the release to 10, which is also what stops the Ab dead at 1:27.
    # The wall's level goes back to WALL's 88 (half a dB, under a held note).
    for name, value in dict(reverb_send=0, delay_send=0, amp_attack=0, amp_release=10, volume=c.WALL["volume"]).items():
        sec.set(3, name, value, at=W2 - 2)
    sec.set(2, "reverb_send", 0, at=W2 - 1.75)
    sec.ramp("fx", "delay_feedback", to=c.FX_START["delay_feedback"], start=W2, end=bar(34))

    root = c.midi("G2")
    cell_lengths = (4, 2.5, 2.5, 1.5)
    cell_velocities = (120, 108, 112, 96)
    for m in range(2):
        at = W2 + m * c.MEASURE
        for i, st in enumerate(c.CELL):
            if m == 1 and i == 3:
                break                             # the pickup of the second measure is THRONE's (below)
            ln = 1.5 if (m == 1 and i == 2) else cell_lengths[i]      # the last hit is short: the wall needs the gap
            chord = [root, root + 7, root + 12] if i == 0 else [root, root + 7]
            sec.note(3, at + st, chord, ln, cell_velocities[i])
            sec.note(2, at + st, "G1", min(ln, 2.5), cell_velocities[i] - 8)
            hits.append((at + st, "k", (112, 100, 104, 92)[i]))

    # ================================================================ bar 33 step 5.5: the second wave (placed)
    # THRONE crashes back in on a half step, 2.5 steps before the measure
    # CELL was about to reach: CELL is interrupted, not finished. Half a
    # step off the 16ths: from here every entry of hers is between the
    # band's steps (wave one's were on them). The wall's slow attack,
    # release and reverb come back in the 1.5 steps the short hit leaves.
    for name, value in dict(amp_attack=c.WALL["amp_attack"], amp_release=WALL_RELEASE, reverb_send=WAVE2_REVERB).items():
        sec.set(3, name, value, at=RETURN - 1.5)
    sec.set(2, "reverb_send", 30, at=RETURN - 1.25)

    hits.append((RETURN, "k", DB_KICK_V))
    for i in range(WAVE2_CYCLES):
        at = RETURN + i * CYCLE
        vel = WAVE2_VELOCITY[i]
        last = i == WAVE2_CYCLES - 1
        # Bass: the whole riff every time. In the last cycle its last G is
        # the note held across the boundary (below).
        c.throne(sec, 2, at, velocity=vel)
        # Wall: complete four times; the fifth cycle leaves the Db and its
        # slide to the bass alone (VERDICT, in the bass, as in every round
        # so far); the sixth plays the lean and then one long G.
        if i < 4:
            c.throne(sec, 3, at, up=12, fifths=True, velocity=vel)
        elif not last:
            c.throne(sec, 3, at, phrase=c.thin(c.THRONE, NO_DB), up=12, fifths=True, velocity=vel)
        else:
            c.throne(sec, 3, at, phrase=c.thin(c.THRONE, LEAN), up=12, fifths=True, velocity=vel)
        if i < WAVE2_DB_KICKS:
            hits.append((at + DB_AT, "k", DB_KICK_V - 6 * (i + 1)))
    # Numb: no shriek, no snare. The kick alone on each measure of the grid
    # that restarted at bar 30, softer from bar 44, the last one at bar 52.
    for b in range(34, 53, 2):
        hits.append((bar(b), "k", 104 if b < 44 else 104 - 8 * ((b - 42) // 2)))

    # The last G (bar 53 step 4): the wall holds G2+D3 to bar 56 step 4;
    # the bass's G1 is THRONE's own last note, already struck by the sixth
    # cycle, and is lengthened here to ring three bars into `floor`.
    final = RETURN + (WAVE2_CYCLES - 1) * CYCLE + LAST_G      # 420
    # (To bar 56 step 4 as composed: ending at step 0, the last bar measured
    # -35 in the speech band, a bass note alone.)
    sec.note(3, final, c.fifth("G2"), bar(56) + 4 - final, 92)
    sec.note(2, final + 3.5, "G1", END + 24 - (final + 3.5), 84)
    # (THRONE's last G is 3.4 steps long; the held G is struck a tenth of a
    # step after it ends, as every note of the riff follows the one before.)

    c.drums(sec, hits, kick=KICK)

    # ================================================================ the slow change of wave two
    # The top closes from bar 36 to the end; from bar 46 the sends fall,
    # and from bar 51 the level, down to where `floor` (energy 3) begins.
    # Every ramp ends by the boundary, so `floor` may start its own at once.
    sec.ramp(3, "filter_freq", to=FILTER_CLOSED, start=bar(36), end=bar(56))
    sec.ramp(3, "reverb_send", to=40, start=bar(46), end=bar(56))
    sec.ramp(2, "reverb_send", to=0, start=bar(46), end=bar(56))
    sec.ramp(3, "volume", to=WALL_VOLUME_END, start=bar(51), end=bar(56))
    sec.ramp(2, "volume", to=BASS_VOLUME_END, start=bar(51), end=END)
    sec.ramp("fx", "reverb_decay", to=c.FX_START["reverb_decay"], start=bar(51), end=END)

    # Track 4 goes back to FAR (for TEARS in `floor`) once the shriek's
    # tail is out of the dry signal: it has been silent since bar 26.
    c.state(sec, 4, c.FAR, at=bar(36))
