"""list: 61 bars, 7:10 to 8:11. The ship lists, is corrected, and steadies.

Two rows of the outline:

  7:10-7:37 (energy 3; limping, lopsided persistence): the ship lists at
             an odd angle; thruster puffs correct it. The voice speaks
             throughout.
  7:37-8:05 (energy 3; patient, steady): a weak but efficient sail spell;
             darkened windows in direct sun. The voice speaks throughout.
  (The six seconds 8:05-8:11 belong to no row; they are this section's
   last six bars, moving inside.)

`sails` ended at full speed on the open figure (C#4 G#4 D#5) over the
returning hum, the arpeggio thinned back to the plain figure and the
knock stopped. Here the figure stays at full speed and the hum stays,
but the ship is off true: three times over four bars it goes lame, and
the band corrects it, late, with two thruster puffs. From 7:37 the
figure is whole, a soft kick enters on every measure, and neither
changes for 28 bars except for one shape in four. It is the first
plainly regular thing on the ship, and it is hers: weak, but
efficient. In the last six bars the room shrinks for the inside of
the ship and the hum ends.

A bar is one second and 8 steps; a measure is 2 bars (16 steps); a
phrase is 4 bars. `sails` was 43 bars (odd), so `list` bar 1 step 0
is the second bar of a measure on `sails`'s grid (step 8 of the
measure whose first two hits `sails` bar 43 played). The figure
continues from there: bar 1 carries only the third hit (step 10 of
the measure, bar 1 step 2) and the pickup (step 14, bar 1 step 6).
Measures then start on even bars: bars 2-3, 4-5, ..., 60-61.

By design, by measure (m0 = bars 2-3, ..., m29 = bars 60-61):

  m0-m1    bars  2-5   LIMP 1: third hit out, sagging, drifting left
  m2       bars  6-7   correction: puffs on both bar lines, straight
  m4-m5    bars 10-13  LIMP 2: third hit out, sagging, drifting right
                       (bars 8-9 are whole, between the limps)
  m6       bars 14-15  correction: puffs, straight
  m8-m9    bars 18-21  LIMP 3: third hit out, sagging, drifting left
                       (bars 16-17 are whole)
  m10      bars 22-23  correction: puffs, straight
  m11-m12  bars 24-27  whole (pickup dropped in m12, a small thinning
                       before the steady part)
  m13-m26  bars 28-55  STEADY: whole figure, soft kick on every
                       measure; the shape is open, except 1-5-b3
                       (C#4 G#4 E5) in m15-m16 (bars 32-35) and
                       m23-m24 (bars 48-51): one phrase in every
                       four. A MASTS G#5 on track 4 at bar 50, the
                       last look from outside.
  m27-m29  bars 56-61  moving inside: reverb decay and sends ramp
                       down over bars 56-61; the hum ends at bar 60;
                       the figure thins to its first two hits in
                       the last measure, so `winches` is free to
                       dry the guitar out.

The limps are measure-aligned. `arrangement.md` gives their starts
as bars 2, 11 and 19; bars 11 and 19 are the second bars of the
measures bars 10-11 and 18-19, i.e. the bars carrying the first
dropped third hit, so the limps here are bars 10-13 and 18-21.
Nothing is off the grid: lopsided is a missing note, not a late one,
and the hum does not bend. The sag is about a quarter-tone
(bend -0.12, the range being 2 semitones each way) and a drift to
one side (pan 64 -> 42, then 88, then 42), ramped in over the first
bar of each limp and ramped back over the first bar of the
correction measure, where the third hit is present again. The two
puffs fall on both bar lines of the correction measure.

Three timescales:
  - between repetitions: a velocity cycle of three by measure
    (1.0, 0.95, 0.98), pickups dropped in m12 and in every fifth
    measure otherwise, and the limp/correction pattern itself;
  - the measure and phrase: open, then minor every fourth phrase
    in the steady part, one MASTS note, the kick entering at
    7:37 and not changing;
  - the section: the hum settles (volume 50 -> 46 over bars 1-55),
    the limps give way to regularity at 7:37, and the room
    shrinks in bars 56-61 (reverb_decay 112 -> 48, guitar and
    signal sends 100/112 -> 30).

Track 1, the puffs: `TICK` at volume 58, on C5, velocities 52 and
44. Airy by design: the tick's partials are above 5 kHz, so a soft
one is a hiss of air, not a clock. Untested on this state at this
level; the figure carries the row either way. From bar 25 the
track is set back to `KNOCK` (volume 102, a shade under its 112)
for the soft kick from bar 28.

Voices, counted with the real releases: figure 2 (notes ring 5
steps, release 16), hum 2 (release 64), kick or puff 1, MASTS
note 1 (release 70): 5 at the busiest. The build's estimate says
8 of 8 for the piece as a whole, as it does from `flood` on.

Silence: none. The voice speaks throughout and the band does not
stop. The narrator's one-second pause at 7:36.5 falls in the last
bar of m12, just before the kick enters on bar 28; the pattern
is left alone there, as in `sails` at 4:06.
"""
import common as c

BAR, MEASURE, PHRASE = c.BAR, c.MEASURE, c.PHRASE
ROOT = "C#4"

# Velocity cycle by measure, as in `sails` and `hull`: no two
# neighbouring measures are exactly alike.
VELOCITY_CYCLE = (1.0, 0.95, 0.98)

# The limps: (first limp measure, pan drift target, correction
# measure). The correction measure is the one after the two limp
# measures; the puffs fall on its two bar lines.
LIMPS = ((0, 42), (4, 88), (8, 42))
SAG_BEND = -0.12          # about a quarter-tone down
SAG_BARS = 1              # sag in over the first bar of a limp
# Measures in which the pickup is dropped (m12 is the thinning
# before the steady part; the others are every fifth measure).
NO_PICKUP = {5, 10, 12, 17, 22, 27}

# The steady part, bars 28-55: minor (1-5-b3) in these measures.
MINOR_MEASURES = {15, 16, 23, 24}
KICK_FIRST_BAR = 28
KICK_VELOCITIES = (94, 90, 92)

# Track 1: the puffs, then the soft kick.
PUFF = c.TICK | dict(volume=58, reverb_send=0)
PUFF_VELOCITIES = (52, 44)
KNOCK_VOLUME = 102

# Track 4: one MASTS note, a last look from outside.
MAST_BAR = 50
MAST_PITCH, MAST_PAN, MAST_VELOCITY = "G#5", 80, 54

# Track 2: the hum, as `sails` left it (DRONE, volume 50).
HUM_VELOCITIES = (64, 60)
HUM_END_BAR = 60          # let go here; release runs into bar 60-61


def measure_shape(m):
    return "minor" if m in MINOR_MEASURES else "open"


def limp_measure(m):
    return any(first <= m <= first + 1 for first, _ in LIMPS)


def correction_measure(m):
    return any(first + 2 == m for first, _ in LIMPS)


def compose(sec, s):
    bar = sec.bar

    # ================================================================ states
    # Track 3 needs nothing set: CLEAN as `sails` left it (volume 72,
    # reverb send 100, a_level 42, amp_decay 70). Its G#4 of `sails`
    # bar 43 is still ringing into this section's first half-bar;
    # the first figure hit here is at bar 1 step 2.
    # Track 2 needs nothing set either: DRONE at volume 50. `sails`
    # let the hum go at its bar 43 step 0, i.e. on this section's
    # step 0; it is struck again on step 0 (below) so the pedal
    # does not break. Track 4 is FAR (volume 46, pan 48), silent.
    # Track 1: the puffs. It has been silent since `sails` bar 35;
    # `TICK` made soft at step -2.
    c.state(sec, 1, PUFF, at=-2)
    # Back to `KNOCK` for the kick from bar 28, set well before it
    # while the track is silent (last puff bar 23).
    c.state(sec, 1, c.KNOCK, at=bar(25))
    sec.set(1, "volume", KNOCK_VOLUME, at=bar(26))

    # ================================================================ track 3: the figure
    # Bar 1: the second half of `sails`'s last measure -- only the
    # third hit (measure step 10) and the pickup (step 14), i.e.
    # figure() placed 8 steps before the section.
    sec.notes(3, c.figure(ROOT, "open", hits=(2,), pickup=True),
              at=-MEASURE // 2)
    # m0 to m29: every measure, whole except in the limps (third
    # hit out) and in the last measure (first two hits, ring 4,
    # no pickup: free for `winches` to dry the guitar out).
    for m in range(0, 30):
        at = bar(2 + 2 * m)
        factor = VELOCITY_CYCLE[m % len(VELOCITY_CYCLE)]
        if m == 29:
            phrase = c.figure(ROOT, "open", hits=(0, 1), pickup=False,
                              ring=4, velocity=0.92 * factor)
        elif limp_measure(m):
            phrase = c.figure(ROOT, measure_shape(m), hits=(0, 1),
                              pickup=True, velocity=factor)
        else:
            phrase = c.figure(ROOT, measure_shape(m),
                              pickup=m not in NO_PICKUP, velocity=factor)
        sec.notes(3, phrase, at=at)

    # ================================================================ the limps: sag and drift
    # Bend and pan, by automation (the same on every take). Each
    # limp sags over its first bar and holds; the correction
    # measure's first bar brings both back, and its third hit is
    # present again.
    for first, pan_target in LIMPS:
        limp_start = bar(2 + 2 * first)
        corr_start = bar(2 + 2 * (first + 2))
        sec.bend(3, [(limp_start, 0.0),
                     (limp_start + SAG_BARS * BAR, SAG_BEND),
                     (corr_start, SAG_BEND),
                     (corr_start + BAR, 0.0)])
        sec.curve(3, "pan", [(limp_start, 64),
                             (limp_start + SAG_BARS * BAR, pan_target),
                             (corr_start, pan_target),
                             (corr_start + BAR, 64)])

    # ================================================================ track 2: the hum
    # C#1 with C#2, as `sails` struck it, from step 0 to bar 60.
    # The hum does not bend or drift: it is the floor the figure
    # lists against.
    for p, v in zip(("C#1", "C#2"), HUM_VELOCITIES):
        sec.note(2, 0, p, bar(HUM_END_BAR), v)
    # It settles a little over the first 55 bars, then is let go.
    sec.ramp(2, "volume", to=46, start=0, end=bar(56))

    # ================================================================ track 1: puffs, then kick
    # Two puffs on both bar lines of each correction measure.
    for first, _ in LIMPS:
        corr_bar = 2 + 2 * (first + 2)
        for i, b in enumerate((corr_bar, corr_bar + 1)):
            sec.note(1, bar(b), "C5", 1.5, PUFF_VELOCITIES[i % len(PUFF_VELOCITIES)])
    # From bar 28, a soft knock on every measure's first bar line,
    # and nothing else changes for 28 bars.
    for i, b in enumerate(range(KICK_FIRST_BAR, HUM_END_BAR + 1, 2)):
        sec.note(1, bar(b), "D2", 1.5, KICK_VELOCITIES[i % len(KICK_VELOCITIES)])

    # ================================================================ track 4: one MASTS note
    sec.set(4, "pan", MAST_PAN, at=bar(MAST_BAR) - 4)
    sec.note(4, bar(MAST_BAR), MAST_PITCH, 14, MAST_VELOCITY)

    # ================================================================ moving inside (bars 56-61)
    # The reverb shrinks: decay 112 -> 48 (REVERB_ROOM), and the
    # guitar and signal sends down to CLEAN's / a dry level. The
    # kick and the figure continue to the boundary, over no hum.
    # No ramp runs past the section's end.
    sec.ramp("fx", "reverb_decay", to=c.REVERB_ROOM["reverb_decay"],
             start=bar(56), end=bar(61))
    sec.ramp(3, "reverb_send", to=30, start=bar(56), end=bar(61))
    sec.ramp(4, "reverb_send", to=30, start=bar(56), end=bar(61))
