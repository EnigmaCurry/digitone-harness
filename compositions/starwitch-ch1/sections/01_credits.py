"""credits: 25 bars, 0:00 to 0:25. The band at its barest, from the first step.

Under the title, the author and the disclaimer a small band is already
playing: a clean guitar (track 3) picks the squeezed figure on CELL, a
bass (track 2) walks the G round one note a measure, and from bar 5 a tick
(track 1) marks the first bar line of each measure. Track 4 is silent.
At 0:21 the narrator stops and so does the band: its last sound is the
figure's three notes strummed as one chord at 0:20, left in the reverb.

A bar is one second and 8 steps; a measure is 2 bars. Ten measures and a
chord, by design:

  measure  bars    bass  guitar (steps 0, 6, 10; pickup 14)        track 1
  1        1-2     G2    G3  D4  Ab4   pickup D4
  2        3-4     G2    the same, a shade softer
  3        5-6     Ab2   Ab3 Eb4 Ab4   pickup Eb4   (THRONE's lean)    tick
  4        7-8     G2    G3  D4  Ab4   no pickup: a breath          tick
  5        9-10    G2    G3  D4  Ab4   pickup D4                    tick
  6        11-12   G2    the same, a little harder                  tick
  7        13-14   Db3   Db4 Ab4 (gap) pickup Ab4   (VERDICT: Db)   tick
  8        15-16   G2    G3  D4  Ab4   pickup D4    (VERDICT: G)    tick
  9        17-18   Ab2   Ab3 Eb4 Ab4   no pickup, softer
  10       19-20   G2    G3  D4  Ab4   no pickup, softer still
  chord    21      -     G3 D4 Ab4 strummed, ringing to the bar line
  -        22-25   nothing is played (0:21: the band stops)

The top note Ab4 is in every measure: the bass and the figure's lower
notes are what move. Measures 1-8 are the G round once; its last two
measures are VERDICT in the bass, unnamed. Measures 9-10 lean once more
(Ab, G) with the tick gone and the pickups gone.

Three timescales:
  - between repetitions: a pickup left out (measure 4), a hit left out
    (measure 7, where the squeezed note would be), velocities;
  - the phrase: four measures and four measures, the second half rising
    to the Db (velocity, the pluck brighter, the room opening);
  - the section: the guitar's reverb send, flat for twelve bars, then
    rising to the chord, so that as the band thins the hall is heard and
    the last chord is left in it.

Voices: guitar 2 (3 in the chord), bass 1, tick 1.
"""
import common as c

STOP = 168                 # 0:21, bar 22 step 0: the cue. Nothing sounds on a key after it.

# Level. CLEAN's `volume` is 72; the figure measured about 0.23 dB a unit
# there (instruments.md). The audition's ten bars of this texture sat 17.5 dB
# under the voice at 72, towards the far side of the 6 to 22 that is asked,
# and this section has four thin bars at its end, so the guitar is a little up.
GUITAR_VOLUME = 76
SEND_FLAT = c.CLEAN["reverb_send"]      # 30: a hall heard from a distance
SEND_CHORD = 112                        # the last chord is left in the room
PLUCK = c.CLEAN["a_level"]              # 50
PLUCK_BRIGHT = 66                       # the swell into the round's cadence (tested to 72 in the palette)

AB_SHAPE = (0, 7, 12)      # over Ab the bottom moves and the top stays: Ab3 Eb4 Ab4
DB_SHAPE = (0, 7)          # over Db: Db4 Ab4, and a gap where the third hit was

# The ten measures of the guitar: (root, shape, pickup, velocity).
GUITAR = [
    ("G3", "squeezed", True, 1.00),     # 1
    ("G3", "squeezed", True, 0.94),     # 2  the same again, a shade softer
    ("Ab3", AB_SHAPE, True, 1.00),      # 3  the lean
    ("G3", "squeezed", False, 0.96),    # 4  back; no pickup: the first half ends on a breath
    ("G3", "squeezed", True, 1.00),     # 5  the second half starts as the first did
    ("G3", "squeezed", True, 1.06),     # 6  harder
    ("Db4", DB_SHAPE, True, 1.12),      # 7  VERDICT's Db: the top of the swell, and a hole at step 10
    ("G3", "squeezed", True, 1.08),     # 8  VERDICT's G: the figure whole again
    ("Ab3", AB_SHAPE, False, 0.92),     # 9  the lean once more, thinner
    ("G3", "squeezed", False, 0.82),    # 10 and home
]

# The bass: the G round (its last two notes are VERDICT), then Ab and G.
BASS_ROOTS = c.G_ROUND + ("Ab2", "G2")
BASS_VELOCITIES = (96, 92, 96, 92, 96, 96, 100, 96, 88, 80)

# The tick: the first bar line of measures 3 to 8, tentative, never the same twice running.
TICK_VELOCITIES = (58, 66, 62, 70, 72, 66)

# Bar 21: the figure as one chord, softer than the figure's own hits (three
# notes at once at the figure's velocities made it the loudest bar by 4 dB).
CHORD = (("G3", 66), ("D4", 58), ("Ab4", 62))
TAIL_HIGHPASS = 0          # the reverb's high-pass, from 24: lets the chord into the room
TAIL_DECAY = 110           # the reverb's decay, from 100


def compose(sec, s):
    bar = sec.bar

    # ---------------------------------------------------------------- states, at step 0
    # The patches start as HEART, DRONE and PAD; the band needs TICK, LINE
    # and CLEAN. Parameter changes are sent before the notes of the same
    # step, and the audition's first bar was made the same way.
    # The patches start as TICK, LINE and CLEAN (common.STARTING), so the
    # first notes need no state change. (A state set at step 0 was not in
    # place for a note on step 0: measured in this section's first take.)
    sec.set(3, "volume", GUITAR_VOLUME, at=0)

    # ---------------------------------------------------------------- track 3: the picked figure
    # Ten measures on CELL, bars 1-20, from step 0 at its full (quiet) level.
    for m, (root, shape, pickup, vel) in enumerate(GUITAR):
        sec.notes(3, c.figure(root, shape, pickup=pickup, velocity=vel), at=m * c.MEASURE)

    # Bar 21 (0:20): the figure's three notes as one chord, strummed upward
    # half a step apart, each held to the bar line and no further. With no
    # sustain in CLEAN the chord has all but died by then on its own; what
    # is left at 0:21 is its reverb. G, D and Ab together: the squeeze is
    # stated once, as a chord, and not resolved.
    for i, (pitch, vel) in enumerate(CHORD):
        at = bar(21) + 0.5 * i
        sec.note(3, at, pitch, STOP - at, vel)

    # The room for that chord. With the effects as they start (reverb
    # high-pass 24, decay 100) the chord left nothing: measured, the bar
    # after it -42 and the next -86. With the high-pass at 0 and the decay
    # at 120 it left too much (-33, -36, -41, -45, and -53 in the second
    # after the section). Set half a bar before the chord, in the gap after
    # measure 10's last hit. `kneeling` inherits both values with the tail
    # still sounding (see continuity.md).
    sec.set("fx", "reverb_highpass", TAIL_HIGHPASS, at=bar(20) + 4)
    sec.set("fx", "reverb_decay", TAIL_DECAY, at=bar(20) + 4)

    # ---------------------------------------------------------------- track 2: the G round
    # One note a measure, held nearly to the next (bass_line leaves 1.5
    # steps). Nothing under the chord of bar 21.
    line = c.bass_line(BASS_ROOTS)
    sec.notes(2, c.accent(line, BASS_VELOCITIES), at=0)

    # ---------------------------------------------------------------- track 1: the tick
    # Bars 5, 7, 9, 11, 13, 15. It stops when the round has ended (bar 17).
    for i, vel in enumerate(TICK_VELOCITIES):
        sec.note(1, bar(5 + 2 * i), c.TOCK_NOTE, 1, vel)

    # ---------------------------------------------------------------- the slow changes (track 3)
    # The pluck brightens through the second half of the round, arrives
    # with the Db and stays: the thinner last measures keep the edge.
    sec.curve(3, "a_level", [(bar(9), PLUCK), (bar(13), PLUCK_BRIGHT)])
    # The room: flat for twelve bars, opening through VERDICT, then wide
    # for the two thin measures and the chord (process E: the hall is the
    # Queen's, and it is heard when her two notes are).
    sec.curve(3, "reverb_send", [(bar(13), SEND_FLAT), (bar(17), 70), (bar(21), SEND_CHORD)])

    # ---------------------------------------------------------------- 0:21 to 0:25: handing over
    # No note starts after bar 21. The tracks are put back to plain states
    # while the reverb dies (a send only feeds the reverb; the tail already
    # in it is not touched). Track 3 is exactly CLEAN again; `kneeling`
    # sets its own chord state at its step -1, as it did before.
    sec.set(3, "reverb_send", SEND_FLAT, at=bar(24))
    sec.set(3, "a_level", PLUCK, at=bar(24))
    sec.set(3, "volume", c.CLEAN["volume"], at=bar(24))
    # Track 1 has been silent since bar 15: IMPACT for the hit at 0:25.
    c.state(sec, 1, c.IMPACT, at=bar(24) + 4)
