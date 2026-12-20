"""floor: 39 bars, 1:54 to 2:33. The figure of `credits` again, dry and stuck. TEARS for the first time.

The Queen's wall has just stopped; her bass still holds G1 for three bars.
On the step of 1:54 the first thing in the emptied room is Amelia's heart
(track 1, lub-dub), and then the band she has left: the clean guitar
(track 3) picks the squeezed figure on CELL, first without its root, then
whole; at bar 5 the bass (track 2) comes back as a line. It does not walk
the round. It plays G, G, G, Ab, four times: the lean and back, and the
round's second half, with the Db, never comes. At 2:28 three far notes fall
on track 4 (TEARS: Bb5, Ab5, G5), the only wet thing in the section, and
the figure gives up its top note to them.

A bar is one second and 8 steps; a measure is 2 bars. The grid starts at
bar 1 (which was the second bar of a measure in `flood`: the cue wins).
By design:

  measure  bars    bass   guitar (steps 0, 6, 10; pickup 14)      heart     track 4
  1        1-2     (G1,   -   D4  Ab4   pickup D4: no root        lub-dub
  2        3-4     held)  G3  D4  Ab4   pickup D4                 lub-dub
  CYCLE 1
  3        5-6     G2     G3  D4  Ab4   pickup D4                 lub-dub
  4        7-8     G2     the same, a shade softer                (every
  5        9-10    G2     the same                                measure,
  6        11-12   Ab2    Ab3 Eb4 Ab4   pickup Eb4  (the lean)    to the end)
  CYCLE 2
  7-10     13-20   G2 G2 G2* Ab2   as cycle 1; in measure 8 the
                          squeezed note (Ab4) is only touched
  CYCLE 3
  11-14    21-28   G2 G2 G2* Ab2   as cycle 1; measure 14 (the lean)
                          has no pickup: a breath
  CYCLE 4
  15-16    29-32   G2 G2  as cycle 1
  17       33-34   G2*    G3  D4  Ab4   no pickup: a breath before
  18       35-36   Ab2    Ab3 Eb4 -     pickup Eb4                          Bb5  (2:28)
  19       37-38   G2     G3  D4  -     pickup D4                           Ab5
  -        39      G2     G3  (one note, let go at once)          lub-dub   G5, ringing on

  * from cycle 2 the bass plucks its G again on step 10 of the third
    measure, before it leans.

Under TEARS the figure is its first two notes and the pickup (the `bare`
shape that `book` ends the piece with): the place of the squeezed note is
left empty, and the second tear, Ab5, is that note an octave up.

Three timescales:
  - between repetitions: a measure a shade softer, a hit only touched, a
    pickup left out, the heart never at the same velocity twice running
    (a cycle of three against the harmony's four);
  - the phrase: four measures, G G G Ab, four times, each losing or
    gaining one small thing; the fourth is TEARS;
  - the section: the room closes (the guitar's reverb send, 60 as the
    wall's tail dies, to nothing by bar 13) and the pluck dulls (FM depth
    50 to 42, bars 13-34). Nothing swells. The level does not move.

Voices: guitar 2, bass 1, heart 1, far 1 to 2 (its release is long): 6.

Departures from arrangement.md, chosen:
  - the heartbeat starts at bar 1 step 0, not bar 5: it is what marks 1:54;
  - the figure is picked from bar 1 (without its root in the first
    measure), not from bar 5: four bars of a low note alone is what the
    listener called "not music";
  - under TEARS the figure keeps its second note (1, 5, pickup), not only
    its first hit and pickup.
"""
import common as c

# ---------------------------------------------------------------- sounds
GUITAR_VOLUME = 76          # as in `credits` (CLEAN has 72): the same guitar at the same distance
SEND_START = 60             # the guitar's reverb send while the wall's tail is still in the hall
SEND_DRY = 0                # ... and from bar 13: the first dry room (process E)
PLUCK = c.CLEAN["a_level"]  # 50
PLUCK_DULL = 42             # by bar 35
FLOOR_GUITAR = c.CLEAN | dict(volume=GUITAR_VOLUME, reverb_send=SEND_START, delay_send=0)

# The heart: `kneeling`'s (the kit played soft: `volume` 100, `drive` 20,
# kick on G1) with more of operator A at its front (KNOCK's idea), so that
# it is a knock on small speakers and not only a 49 Hz sine.
HEART = c.KIT | dict(volume=100, drive=20, a_level=70)
HEART_NOTE = "G1"
LUB = (72, 66, 70)          # a cycle of three measures against the harmony's four
DUB_BELOW = 18              # the dub, this much under its lub; 24 in cycle 3 and after

# TEARS a little nearer than FAR's 46 (alone at 46 it measured 26 dB under
# the voice: not heard). The reverb send stays at FAR's 112.
TEARS_VOLUME = 62
TEARS_BAR = 35              # 2:28

AB_SHAPE = (0, 7, 12)       # over Ab the bottom moves and the top stays: Ab3 Eb4 Ab4 (as in `credits`)
CYCLES = 4
CYCLE_ROOTS = ("G2", "G2", "G2", "Ab2")
BASS_VELOCITY = 94


def touched(phrase, step=10, share=0.6):
    """The figure with the hit on `step` only touched (softer, not left out)."""
    return [(st, p, ln, round(v * share) if st == step else v) for st, p, ln, v in phrase]


def guitar_measure(m):
    """Measure m (1 to 19) of the guitar."""
    if m == 1:
        return c.figure("G3", "squeezed", hits=(1, 2), velocity=0.92)      # no root: it is still the Queen's G1
    if m == 2:
        return c.figure("G3", "squeezed", velocity=0.96)
    if m == 19:
        return c.figure("G3", "bare")                                      # under the second tear
    k, j = divmod(m - 3, 4)             # cycle 0 to 3, measure 0 to 3 of it
    if k == 3 and j == 3:
        return c.figure("Ab3", "bare")                                     # under the first tear (m 18)
    if j == 3:
        return c.figure("Ab3", AB_SHAPE, pickup=(k != 2))                  # the lean; cycle 3: a breath
    if k == 3 and j == 2:
        return c.figure("G3", "squeezed", pickup=False)                    # m 17: a breath before the tears
    phrase = c.figure("G3", "squeezed", velocity=0.94 if j == 1 else 1.0)
    if k == 1 and j == 1:
        phrase = touched(phrase)                                           # m 8: the Ab4 only touched
    return phrase


def compose(sec, s):
    bar = sec.bar
    M = c.MEASURE

    # ================================================================ states
    # Track 1 has been silent since `flood` bar 52: the heart, set two
    # steps before the section for the beat on its first step.
    c.state(sec, 1, HEART, at=-2)
    # Track 3: the wall's last chord ended at local step -4 and its release
    # by about -1.5. CLEAN at step 1; the first picked note is at step 6.
    c.state(sec, 3, FLOOR_GUITAR, at=1)
    # Track 2: `flood`'s G1 is held to bar 4 step 0 (release about 1.5
    # steps). LINE at bar 4 step 4, four steps before the G2 of bar 5.
    c.state(sec, 2, c.LINE, at=bar(4) + 4)
    # Track 4 is FAR since `flood` bar 36 and has not sounded since.
    sec.set(4, "volume", TEARS_VOLUME, at=bar(30))

    # ================================================================ track 3: the figure
    for m in range(1, 20):
        sec.notes(3, guitar_measure(m), at=(m - 1) * M)
    # Bar 39: one G3, the single string `whisper` will freeze on, let go
    # at step 3 so that the track is silent from about step 4.5 and
    # `whisper` can set its muted state two steps before its bar 1.
    sec.note(3, bar(39), "G3", 3, 90)

    # ================================================================ track 2: G G G Ab
    # One note a measure, held nearly to the next. From the second cycle
    # the third G is plucked again on step 10, before the lean.
    for k in range(CYCLES):
        at = bar(5) + k * 4 * M
        for j, root in enumerate(CYCLE_ROOTS):
            again = (0, 10) if (j == 2 and k >= 1) else (0,)
            sec.notes(2, c.bass_line((root,), velocity=BASS_VELOCITY, hits=again), at=at + j * M)
    sec.notes(2, c.bass_line(("G2",), velocity=BASS_VELOCITY - 4), at=bar(37))
    # Bar 39: a pluck, let go at step 4. `whisper`'s bass is the Queen's
    # growl and needs the track silent before it sets that state.
    sec.note(2, bar(39), "G2", 4, BASS_VELOCITY - 8)

    # ================================================================ track 1: the heart
    # Lub-dub (steps 0 and 3) on the first bar line of every measure, from
    # the step of 1:54 to bar 39. Bar 39 is the first bar of a twentieth
    # measure that `whisper` cuts in half: its kick comes a bar early.
    for m in range(20):
        lub = LUB[m % len(LUB)]
        dub = lub - (DUB_BELOW if m < 11 else 24)
        sec.note(1, m * M, HEART_NOTE, 1.5, lub)
        sec.note(1, m * M + 3, HEART_NOTE, 1.5, dub)

    # ================================================================ track 4: TEARS (2:28)
    # Bb5 at bar 35, Ab5 at bar 37, G5 at bar 39, far, each a little
    # softer. The G5 is held 14 steps: it rings 6 steps into `whisper`.
    sec.notes(4, c.tears("G5"), at=bar(TEARS_BAR))

    # ================================================================ the slow changes (track 3)
    # The room closes: the send falls from bar 2 to nothing at bar 13.
    sec.ramp(3, "reverb_send", to=SEND_DRY, start=bar(2), end=bar(13))
    # The pluck dulls through cycles 2 to 4 and stays dull under the tears.
    sec.ramp(3, "a_level", to=PLUCK_DULL, start=bar(13), end=bar(TEARS_BAR))
