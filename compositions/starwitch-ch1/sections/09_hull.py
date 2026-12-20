"""hull: 54 bars, 5:33 to 6:27. Space. The figure opens (MASTS) and slows over the hum.

One row of the outline:

  5:33-6:27 (energy 3; cold, stately, vast): the hull described from
            outside: a 60 m arrow, fins, masts, one broken stub. The voice
            speaks throughout.

`verdict` ended on one far C#5 alone in the recording's silence. On the step
of 5:33 the new floor comes in under it on the same pitch class: the hum
(track 2, C#1 with C#2, a one-second attack) and one picked C#4 on the clean
guitar. C#1, C#2, C#4 under the C#5: the first octaves on the ship's floor,
where the last thing under that note was the Queen's G, a tritone away.

Then the band is the picked figure of scene 1 with two things changed. Its
top note is let go: G3 D4 Ab4 (1-5-b9, squeezed) is now C#4 G#4 D#5 (1-5-9,
MASTS, three stacked fifths). And it is AT HALF SPEED: CELL stretched over a
phrase of 4 bars (hits at steps 0, 12, 20 of 32, the pickup at 28), each
note ringing more than a second in the largest reverb of the piece. The
rhythm is the one the listener has heard since 0:00; it is twice as slow.
The hum is a pedal and does not move; the harmony moves in the figure above
it, a phrase at a time. Nothing strikes the bar line: the ship is seen from
outside, and the picking is the pulse.

On track 4 the same three pitches an octave higher are three single far
notes, one mast at a time, each at its own place in the stereo field and
each on the middle bar line of a phrase (phrase step 16, where the
stretched CELL has no hit): C#5 at bar 9, G#5 at bar 21, D#6 at bar 37.
Where a fourth is due on that bar line (bar 49) there is a short dry choked
A#5: the broken stub.

A bar is one second and 8 steps; a phrase is 4 bars. The grid starts at bar
3; bars 1 and 2 are the second half of a phrase whose first half was the
silence (the cue's C#4 at bar 1 step 0, then the pickup's G#4 at bar 2 step
4, exactly where a phrase begun at bar -1 would have put its pickup). By
design:

  phrase  bars    figure (steps 0, 12, 20; pickup 28)        track 4            other
  -       1-2     C#4 (+C#3) on the cue; pickup G#4          (C#5 of `verdict`  hum in, 1 s attack
                                                             rings to bar 2)
  1       3-6     open   C#4 G#4 D#5, pickup G#4; C#3 under
  2       7-10    open                                       C#5, bar 9
  3       11-14   minor  C#4 G#4 E5                                             the pluck begins to
  4       15-18   open, no pickup: two bars of ring                             brighten (to bar 38)
  5       19-22   open; C#3 under                            G#5, bar 21
  6       23-26   b7-4-1 B3 F#4 C#5, pickup F#4
  7       27-30   minor
  8       31-34   open
  9       35-38   open; C#3 under                            D#6, bar 37
  10      39-42   open, no pickup
  11      43-46   minor
  12      47-50   open                                       the stub, bar 49   the ring shortens
  13      51-54   C#4, G#4, no top note; pickup G#4,                            hum let go, bar 54
                  leaning into `sails`

Three timescales:
  - between repetitions: the second hit's velocity on a cycle of three
    against the shapes' cycle of four; a pickup left out (phrases 4 and
    10); the low C#3 under the first hit only where a group of four
    phrases begins (1, 5, 9);
  - the phrase and the group: the shape changes by phrase (the plan's
    table), and each group of four has one far note, the next mast up;
  - the section: the hum breathes (its `volume`, one cycle every 12 bars:
    three phrases, so it is never twice at the same place in a group); the
    pluck brightens from bar 11 to the third mast (bar 38) and dulls again
    as the last phrases thin; the masts rise by fifths and move across the
    field, left, right, further left; then the stub, the figure without
    its top note, and the hum let go.

Voices: hum 2, figure 2 (3 with the C#3), far 1: 5 to 6.

Silence: none. The recording has none here, and the band does not stop.

Departures from arrangement.md, chosen:
  - the figure starts at bar 1, not bar 3 (asked for by `verdict`'s notes:
    the voice starts at 5:33 and the hum is not in the speech band);
  - the far notes are at bars 9, 21, 37 and the stub at bar 49 (the plan:
    9, 22, 37, 48), so that all four fall on the same step of a phrase
    and the stub is heard where a mast is expected;
  - the stub's pitch is A#5, the fourth fifth of the stack brought down an
    octave (A#6 is 1.9 kHz, in the middle of the consonants);
  - the last phrase keeps its pickup as well as its first two notes: it is
    the pickup into `sails`' first C#4.
"""
import common as c

P = c.PHRASE

# ---------------------------------------------------------------- track 2: the hum
# DRONE, C#1 with C#2. The level is set by measurement: the row should be
# about -28 as a whole and the hum is most of that.
HUM = c.DRONE | dict(volume=46)
HUM_NOTES = ("C#1", "C#2")
HUM_VELOCITY = (64, 60)
HUM_BREATH = (46, 56)        # `volume`, low and high. (Take 1, 58 to 68: -26 below 300 Hz, the row -24.2)
HUM_PERIOD = 12 * c.BAR      # one breath every 12 bars; four of them, bars 1-48
HUM_OFF = (54, 5)            # bar, step: let go, so that its release (about 4 steps) is over a step into `sails`
HUM_DEPTH = 66               # `a_level` by bar 50 (DRONE has 56): a little more second harmonic toward `sails`

# ---------------------------------------------------------------- track 3: the figure at half speed
# CLEAN as `verdict` left it (volume 76, reverb send 84), with a longer
# decay so that a note of 10 steps rings through its length, and more of it
# in the room.
RING_DECAY = 84              # `amp_decay` (CLEAN has 70)
FIGURE_VOLUME = 68           # take 1, at 80: the row's speech band -28.2, 3 dB over the ladder's 3
FIGURE_SEND = 100            # `reverb_send`
PLUCK_BRIGHT = 64            # `a_level` at bar 38 (CLEAN has 50)
ROOT = "C#4"
#          shape      root   pickup  low C#3   second-hit velocity is SECOND[n % 3]
PHRASES = (
    ("open",    "C#4", True,  True),      # 1   bars 3-6
    ("open",    "C#4", True,  False),     # 2   7-10    + C#5
    ("minor",   "C#4", True,  False),     # 3   11-14
    ("open",    "C#4", False, False),     # 4   15-18   a breath
    ("open",    "C#4", True,  True),      # 5   19-22   + G#5
    ("open",    "B3",  True,  False),     # 6   23-26   b7-4-1 of C#: B3 F#4 C#5, i.e. the open
    #                                         shape (stacked fifths) on B3. NOT "fourths" from B3,
    #                                         which is B3 E4 A4 (the first attempt's mistake)
    ("minor",   "C#4", True,  False),     # 7   27-30
    ("open",    "C#4", True,  False),     # 8   31-34
    ("open",    "C#4", True,  True),      # 9   35-38   + D#6
    ("open",    "C#4", False, False),     # 10  39-42   a breath
    ("minor",   "C#4", True,  False),     # 11  43-46
    ("open",    "C#4", True,  False),     # 12  47-50   the stub
    ("bare",    "C#4", True,  False),     # 13  51-54   no top note
)
FIRST_PHRASE_BAR = 3
SECOND = (84, 78, 88)        # velocity of the second hit, a cycle of three
LOW, LOW_VELOCITY = "C#3", 66
LAST_PICKUP = 82             # the last pickup leans into `sails`. (Take 1, the phrase a shade softer
#                              instead: bar 54 at -33.1 in the speech band before anything was turned down)

# ---------------------------------------------------------------- track 4: the masts
MAST_STEP = 16               # of the phrase: its middle bar line
#        bar  pitch  pan  velocity
MASTS = ((9,  "C#5", 44, 58),      # this pitch leaned 5 dB right at pan 64 in `verdict`
         (21, "G#5", 84, 56),
         (37, "D#6", 30, 52))
MAST_LENGTH = 14
MAST_VOLUME = 46             # FAR's own; `verdict` left 40. (Take 1, at 52: a bar with a mast was 2 dB
#                              over its neighbours in the speech band)
STUB_BAR = 49
STUB = c.FAR | dict(amp_attack=6, amp_decay=40, amp_sustain=0, amp_release=8, reverb_send=10, volume=60, pan=96)
STUB_NOTE, STUB_LENGTH, STUB_VELOCITY = "A#5", 1.5, 62


def phrase(n):
    """Phrase n (1 to 13) of the slow figure: 32 steps."""
    shape, root, pickup, low = PHRASES[n - 1]
    out = c.figure(root, shape, every=2, pickup=pickup)
    out = [(st, p, ln, SECOND[n % 3] if st == 12 else v) for st, p, ln, v in out]
    if low:
        out.append((0, c.midi(LOW), 8, LOW_VELOCITY))
    if n == len(PHRASES):
        out = [(st, p, ln, LAST_PICKUP if st == 28 else v) for st, p, ln, v in out]
    return sorted(out)


def compose(sec, s):
    bar = sec.bar

    # ================================================================ states
    # Track 2 has been silent in LINE since `verdict` bar 60: the hum.
    c.state(sec, 2, HUM, at=-8)
    # Track 3 is CLEAN and silent since `verdict` bar 61.
    sec.set(3, "amp_decay", RING_DECAY, at=-6)
    sec.set(3, "volume", FIGURE_VOLUME, at=-6)
    sec.set(3, "reverb_send", FIGURE_SEND, at=-6)
    # Track 4: `verdict`'s C#5 is held to step 6 and released by about bar 2
    # step 3. Nothing of it is touched until bar 5.
    sec.set(4, "volume", MAST_VOLUME, at=bar(5))

    # ================================================================ bar 1 (5:33): the floor
    # Cue, on the step: the hum enters under the ringing C#5, with one
    # picked C#4 (and its octave below) so that the entry is a pitch in the
    # middle register and not only a low note swelling.
    hum_end = bar(HUM_OFF[0]) + HUM_OFF[1]
    for p, v in zip(HUM_NOTES, HUM_VELOCITY):
        sec.note(2, 0, p, hum_end, v)
    c.breathe(sec, 2, "volume", HUM_BREATH[0], HUM_BREATH[1], HUM_PERIOD, 0, 4 * HUM_PERIOD)
    sec.ramp(2, "a_level", to=HUM_DEPTH, start=bar(35), end=bar(50))

    # Bars 1-2: the second half of a phrase whose first half was the
    # silence. The root on the cue; the pickup where a pickup falls.
    sec.note(3, 0, ROOT, 10, 92)
    sec.note(3, 0, LOW, 8, LOW_VELOCITY)
    sec.note(3, bar(2) + 4, "G#4", 4, 72)

    # ================================================================ bars 3-54: the figure, thirteen phrases
    for n in range(1, len(PHRASES) + 1):
        sec.notes(3, phrase(n), at=bar(FIRST_PHRASE_BAR) + (n - 1) * P)
    # The slow change: the pluck brightens to the third mast, and dulls as
    # the last phrases thin; the ring shortens back to CLEAN's for `sails`.
    sec.ramp(3, "a_level", to=PLUCK_BRIGHT, start=bar(11), end=bar(38))
    sec.ramp(3, "a_level", to=c.CLEAN["a_level"], start=bar(45), end=bar(53))
    sec.ramp(3, "amp_decay", to=c.CLEAN["amp_decay"], start=bar(51), end=bar(54))

    # ================================================================ MASTS: three far notes, and the stub
    for b, p, pan, v in MASTS:
        sec.set(4, "pan", pan, at=bar(b) - 4)
        sec.note(4, bar(b), p, MAST_LENGTH, v)
    # Bar 49: where the fourth is due. Short, dry, to one side, choked.
    c.state(sec, 4, STUB, at=bar(STUB_BAR) - 16)
    sec.note(4, bar(STUB_BAR), STUB_NOTE, STUB_LENGTH, STUB_VELOCITY)
    # FAR again, centred, for `sails`' first sail figure.
    c.state(sec, 4, c.FAR, at=bar(STUB_BAR) + 8)
