"""sails: 43 bars, 6:27 to 7:10. Wonder: the brightest colour in the chapter.

One row of the outline:

  6:27-7:10 (energy 4; wonder; blue starlight forms the light sails,
             sunlight split into a rainbow): the voice speaks throughout.

`hull` heard the picked figure at half speed over the hum: three notes
every four bars, C#4 G#4 D#5, with the pedal underneath and nothing on
track 1. Here the figure comes back at full speed and its gaps fill in.
Track 3 plays a continuous 8th-note arpeggio through the shape of the
measure (CELL's hits keep the figure's notes and accents, the notes
between at 62), the bass walks down from the hum to a soft line on C#2,
and from bar 9 a soft knock marks the measure. The shapes change by
phrase, as they did in `hull`, but now the fourth degree is heard:
1-4-b7 (C#4 F#4 B4) in bars 9-12 and again at 25-28, and bars 17-24
carry the piece's first major third, C#4 G#4 E#5, eight bars of sunlight
split into a rainbow. On track 4 the sail figure, C#5 rising to F#5,
is played three times (bars 5, 14 and 25), each over an open or
fourths shape; the last is answered by the same two notes a fifth up,
G#5 to D#6.

From bar 30 everything recedes: the arpeggio's fills soften, then drop
away, the bass and the knock go down, and by bar 39 the arpeggio is
the plain figure again. The kick stops at bar 37 and the bass returns
to a held hum at bar 40, so the section hands `list` the open figure
over a pedal, a step down from the wonder.

A bar is one second and 8 steps; a measure is 2 bars (16 steps); a
phrase is 4 bars. `sails` bar 1 step 0 is the start of a phrase and of
a measure on `hull`'s grid (its last phrase was bars 51-54), and the
grid carries straight on. The pickup G#4 of `hull` bar 54 leads to
the first C#4 here.

By design, by phrase:

  phrase   bars    shape        track 4            other
  1        1-4     open         -                  no bass line yet: the
                                                    hum's release is over
                                                    only at step ~1; the
                                                    line enters at bar 3
  2        5-8     open         sail, bar 5        bass line from bar 3
  3        9-12    fourths      -                  the knock enters, bar 9
  4        13-16   open         sail, bar 14
  5        17-20   major (1-5-3) -
  6        21-24   major        -
  7        25-28   fourths      sail, bar 25;
                                        answer, bar 27
  8        29-32   open         -                  the recession begins
  9        33-36   minor        -                  fills soften
  10       37-40   open         -                  only two fills left;
                                                    the kick stops
  -        41-42   open         -                  the plain figure; the
                                                    hum is back (bar 40)
  -        43      open         -                  first two hits only

Three timescales:
  - between measures: the arpeggio's velocity runs a cycle of three
    (1.0, 0.95, 0.98) against the shapes' cycle of phrases; the bass's
    second hit is a shade softer every fourth measure;
  - the phrase: the shape, the sail figure and its answer, and the
    thinning of the arpeggio (full, softened fills, two fills, figure);
  - the section: brightness by register and motion only (the major
    third is the highest note of the section, E#5), never by opening a
    filter; then the recession from bar 30 (track 3 `a_level` 50 to 42,
    track 2 `volume` 60 to 52, track 1 `volume` 112 to 100), the kick
    stopping at bar 37, the bass returning to the hum, and the
    reverb kept vast throughout (decay 112, as `hull` left it).

Voices, counted with the real releases: arpeggio 2 (length 1.6, release
16), bass line 1, hum 2, knock 1, sail figure 2 (release 70): 5 at the
busiest, on a sail measure's step 6 (arpeggio 2 + bass + the two sail
notes). The build's estimate, on the starting releases, says 8 of 8
for the piece as a whole, as it does from `flood` on.

Silence: none. The voice speaks throughout and the band does not stop.
"""
import common as c

BAR, MEASURE, PHRASE = c.BAR, c.MEASURE, c.PHRASE
ROOT = "C#4"
BASS_NOTE = "C#2"

# Measure by measure (m0 = bars 1-2, ..., m20 = bars 41-42). The shape
# is held for a phrase, as in `hull`; the velocity factor is a cycle of
# three, so no two neighbouring measures are exactly alike.
SHAPES = (
    "open", "open", "open", "open",          # bars  1-8
    "fourths", "fourths", "open", "open",    # bars  9-16
    "major", "major", "major", "major",      # bars 17-24 (1-5-3, E#5)
    "fourths", "fourths",                    # bars 25-28
    "open", "open",                          # bars 29-32
    "minor", "minor",                        # bars 33-36
    "open",                                  # bars 37-38 (thinned)
    "open",                                  # bars 39-40 (plain figure)
    "open",                                  # bars 41-42 (plain figure)
)
VELOCITY_CYCLE = (1.0, 0.95, 0.98)
FILL_VELOCITY = 62            # `arpeggio`'s own fill velocity
SOFT_FILL_VELOCITY = 52       # bars 33-36: the fills go quiet
THIN_FILLS = (4, 12)          # bars 37-38: only these two fill steps remain

# Track 1: the soft kick, as `KNOCK` (D2, heard as a knock on small
# speakers), once a measure from bar 9. Velocities cycle of three.
KICK_FIRST_BAR = 9
KICK_LAST_BAR = 35
KICK_VELOCITIES = (96, 92, 94)
KICK_RECEDING_BELOW = 29     # from here the kick is 6 quieter

# Track 4: the sail figure (1 up to 4), C#5 to F#5, three times. The
# last is answered by the same figure a fifth up, G#5 to D#6, starting
# exactly as the first F#5 ends (bar 27 step 0).
SAIL_BARS = (5, 14, 25)
SAIL_VELOCITY = 68           # first note velocity-8, second velocity
ANSWER_BAR = 27
ANSWER_VELOCITY = 64
SAIL_PANS = (48, 72, 48)     # set 4 steps before each sail; the answer
                             # keeps the third sail's pan (48): its note
                             # starts exactly as the F#5 ends, so there is
                             # no silent step in which to move it

# Track 2: the line, C#2 on CELL's first and third hits (steps 0 and 10
# of a measure), from bar 3 to bar 38. The hum returns at bar 40, at
# the low end of `hull`'s breath (50, not DRONE's 64), so that the
# return is a settling, not a swell.
BASS_FIRST_BAR = 3
BASS_LAST_BAR = 38
HUM_BAR = 40
HUM_RETURN = c.DRONE | dict(volume=50)


def thinned_arpeggio(root, shape, velocity=1.0, soft_fills=False, keep_fills=None):
    """`c.arpeggio` with the recession applied: fills softened, or only
    the fill steps in `keep_fills` played."""
    out = []
    for st, p, ln, v in c.arpeggio(root, shape, velocity=velocity):
        if st not in c.CELL:
            if keep_fills is not None and st not in keep_fills:
                continue
            if soft_fills:
                v = round(SOFT_FILL_VELOCITY * velocity)
        out.append((st, p, ln, v))
    return out


def bass_measure(m):
    """One measure of the bass line: C#2 at steps 0 and 10. Every fourth
    measure the second hit is a shade softer; the last measure's second
    hit is short, so the track is free to change back to the hum."""
    second = 80 if m % 4 != 3 else 70
    # The last measure's second hit is one step, not four: it must end
    # (with its release, about a step more) before the hum's state can
    # be set, and the state needs lead before bar 40.
    ln = 1 if m == BASS_LAST_BAR // 2 - 1 else 4
    return [(0, c.midi(BASS_NOTE), 5, 90), (10, c.midi(BASS_NOTE), ln, second)]


def compose(sec, s):
    bar = sec.bar

    # ================================================================ states
    # Track 3 is CLEAN, as `hull` left it: reverb send 100, `a_level`
    # 50, `amp_decay` 70. Its volume is raised 68 to 72 (CLEAN's own)
    # at step -2: the arpeggio has four times the notes of the slow
    # figure, and the first take at 68 measured -28.4 for the row,
    # a little under the ladder's 4 and under `hull`'s energy 3.
    # The pickup G#4 of `hull` bar 54 is still ringing into its last
    # two steps; a 4-unit volume move under it is not a state change.
    # Track 2: the hum was let go at `hull` bar 54 step 5; its release
    # (64, about 4 steps) is over by about step 1 of this section.
    # LINE is set at step 3, thirteen steps before the first bass note.
    sec.set(3, "volume", 72, at=-2)
    c.state(sec, 2, c.LINE, at=3)
    # Track 1 has been silent since `verdict` bar 54 and is the soft
    # kit on the kick's parameters. KNOCK for the kick from bar 9,
    # set two steps before the section for safety.
    c.state(sec, 1, c.KNOCK, at=-2)
    # Track 4 is FAR, silent, centred. Its pan is set per sail figure,
    # four steps before each one, while it is silent.

    # ================================================================ track 3: the running arpeggio
    # Every measure bars 1-38 as an 8th-note arpeggio; bars 39-42 as
    # the plain figure; bar 43 as its first two hits only.
    for m in range(0, 19):
        at = m * MEASURE
        shape = SHAPES[m]
        factor = VELOCITY_CYCLE[m % len(VELOCITY_CYCLE)]
        if m >= 14:                       # bars 29-32: the recession begins
            factor *= 0.94
        if m == 18:                       # bars 37-38: two fills left
            phrase = thinned_arpeggio(ROOT, shape, velocity=0.92 * factor,
                                      keep_fills=THIN_FILLS)
        elif m >= 16:                     # bars 33-36: fills soften
            phrase = thinned_arpeggio(ROOT, shape, velocity=factor, soft_fills=True)
        else:
            phrase = c.arpeggio(ROOT, shape, velocity=factor)
        sec.notes(3, phrase, at=at)
    sec.notes(3, c.figure(ROOT, "open", velocity=0.94), at=bar(39))
    sec.notes(3, c.figure(ROOT, "open", velocity=0.96), at=bar(41))
    sec.notes(3, c.figure(ROOT, "open", hits=(0, 1), pickup=False, velocity=0.92),
              at=bar(43))

    # ================================================================ track 2: hum to line, and back
    # The line: C#2 on steps 0 and 10 of each measure, bars 3-38.
    for m in range(BASS_FIRST_BAR // 2, BASS_LAST_BAR // 2):
        sec.notes(2, bass_measure(m), at=m * MEASURE)
    # Back to the hum by bar 40: DRONE set at bar 39 step 6 (the last
    # line note ends at bar 38 step 11, its release is over by bar 39
    # step ~4), struck at bar 40, held to the boundary. Its one-second
    # attack is what "by bar 41" means.
    c.state(sec, 2, HUM_RETURN, at=bar(39) + 6)
    for p, v in (("C#1", 64), ("C#2", 60)):
        sec.note(2, bar(HUM_BAR), p, 3 * BAR, v)

    # ================================================================ track 1: the soft knock
    # Once a measure, bars 9, 11, ... 35 (the measure's first bar line).
    # The
    # first drum on the ship: the picking is still the pulse, this is
    # only its weight. It stops at bar 37, with the thinning.
    for i, b in enumerate(range(KICK_FIRST_BAR, KICK_LAST_BAR + 1, 2)):
        v = KICK_VELOCITIES[i % len(KICK_VELOCITIES)]
        if b >= KICK_RECEDING_BELOW:
            v -= 6
        sec.note(1, bar(b), "D2", 1.5, v)

    # ================================================================ track 4: the sail figure
    for b, pan in zip(SAIL_BARS, SAIL_PANS):
        sec.set(4, "pan", pan, at=bar(b) - 4)
        sec.notes(4, c.sail("C#5", velocity=SAIL_VELOCITY), at=bar(b))
    # The answer, a fifth up, from the step the F#5 ends. No pan change:
    # there is no silent step between the two figures.
    sec.notes(4, c.sail("G#5", velocity=ANSWER_VELOCITY), at=bar(ANSWER_BAR))

    # ================================================================ the slow recession (from bar 30)
    # The pluck dulls, the bass and the knock go down a little, over
    # the last ten bars. The reverb stays vast: this is still space.
    # Each ramp starts from wherever the parameter is, and none runs
    # past the section's end.
    sec.ramp(3, "a_level", to=42, start=bar(30), end=bar(40))
    sec.ramp(2, "volume", to=52, start=bar(30), end=bar(38))
    sec.ramp(1, "volume", to=100, start=bar(29), end=bar(36))
