# What a Weak Witch Can Do: motifs

The ideas are `concept.md`'s; this file says how each is written in
`common.py`, in which notes, and what the sections can do with it. Steps
are 16ths; a bar is 8 steps, a measure 16, a phrase 32. Everything here is
by design except where it says measured.

All of it is one family. VERDICT is the end of THRONE. MOUSE is VERDICT
turned upward, then the sail's fourth, then TEARS, on the rhythm CELL.

## CELL: the measure

`CELL = (0, 6, 10, 14)`: four hits in a 16-step measure. The first three
carry pitches, the fourth is a pickup. Step 8 is left out on purpose: that
bar line is track 1's.

`cell(pitch, length=1.5, velocities=(100, 88, 92, 76))` gives one measure
on one pitch, or on a list of four.

- As clicks (`winches`): `cell(list(WINCH_NOTES))` on track 1 in `TICK`.
- On one muted bass note (`flood` bar 30, `surge`, `grit`): `cell("D1")`.
- With a second pitch (`surge`): `cell(["G1", "Ab1", "G1", "G1"])`.
- Worn: `thin(cell("D1"), (0, 1, 2))` drops the pickup; `thin(…, (0,))` is
  the first hit alone.
- It must never be displaced by a fraction of a step. That is THRONE's
  privilege.

Measured: CELL on a muted D1, −28.2 dBFS, nothing in the speech band.

## MOUSE: Amelia's theme, the riff

Six notes on CELL, one phrase. Degrees above the tonic in semitones:
`MOUSE_DEGREES = (0, 6, 5, 3, 1, 0)` at `MOUSE_STEPS = (0, 6, 10, 16, 22,
26)`, with pickups on the tonic at steps 14 and 30.

    measure 1:  B ↗ F   E   (b)      1  b5  4
    measure 2:  D   C   B   (b)      b3 b2  1

- `mouse(tonic, length, pickups, velocity)`: single notes. Bass:
  `mouse("B1")` = B1 F2 E2 | D2 C2 B1. Lead: `mouse("B4", length=1.5,
  pickups=False)`. The last line of the piece: `stretch(mouse("B3",
  pickups=False), 4)` puts the notes at bars 1, 4, 6, 9, 12 and 14 of a
  16-bar span, which is the table in `arrangement.md` (`book` bars 23 to
  36); `thin(…, (0, 1, 2, 3, 4))` withholds the last.
- `riff(tonic, measures=(0, 1))`: track 3's version. Hits in fifths on the
  theme's notes (B2+F#3, F3+C4, E3+B3 | D3+A3, C3+G3, B2+F#3), 2.5 steps
  each, and muted 16th chugs on the tonic in every gap; the pickup chug
  leans in. `measures=(0,)` is the head alone, one measure, for `ignite`
  (in D: `riff("D2", measures=(0,))`). `fifths=False` for single notes.
- Index sets for `thin`: `MOUSE_HEAD` (0, 1), the rising tritone;
  `MOUSE_FIRST_MEASURE` (0, 1, 2), the ghost in `orbit`; `MOUSE_TAIL`
  (3, 4, 5), which is TEARS; `MOUSE_NO_HEAD` (2, 3, 4, 5), the contour of
  `alone` (in D: G F Eb D; `alone` wants one note per phrase, so take the
  pitches from it and place them by hand: CELL's spacing stretched is
  uneven).

Measured in the audition (bars 50–57): the whole band on MOUSE at −17.3
dBFS, peaks −6.6, 11 to 12 dB under the voice.

Transformations expected: head only; first measure only; tail only;
augmentation by 4 and by 8; the rhythm alone (CELL); the chugs alone
(`thin` by length); moved between bass, track 3 and lead. Not inversion:
inverted, the head is VERDICT, and that belongs to the Queen.

## THRONE: the Queen

    G1 (8.5 steps)   Ab1 (4.5)   G1 (5.5)   Db2 (3.4, sliding down)   G1 (3.4)
    at 0             9           14         20                        23.5

`THRONE_CYCLE = 27` steps, so against 8-step bars it lands in a different
place every time and returns to a bar line only after 27 bars. Two of its
five entries are on half steps once it is off the bar line.

`throne(sec, track, at, up=0, fifths=False, slide=True)` writes one cycle
and its slide: the Db is bent down a whole tone through its second half
and the bend is let go as the last G starts. Track 2 plays it as written;
track 3 with `up=12, fifths=True` (G2+D3, Ab2+Eb3, Db3+Ab3). The slide
bends the whole track, so nothing else may sound on it then.

- `thin(THRONE, THRONE_LEAN)`: G, Ab, G, for `whisper`, `verdict` and the
  sting in `monolith` (pass it as `phrase=`; no slide).
- The numb second wave of `flood`: the same notes, `filter_freq` falling.
- In `cat`: unchanged, against her kick and motor.

Measured (audition bars 37–43, two cycles, wet): −17.1 dBFS, peak −5.8,
12.6 dB under the voice.

## VERDICT: "too weak"

`VERDICT = [(0, "Db2", 15), (16, "G1", 15)]`: THRONE's last two notes, a
measure each. Bass and track 3 in octaves at 5:02 (`transpose(VERDICT,
12)` for track 3); on track 4 two octaves up at 16:59 (`transpose(VERDICT,
24)`: Db4, G3). Inverted it is MOUSE's head, D ↗ Ab in `ignite` and B ↗ F
in `mouse`: use `thin(mouse(…), MOUSE_HEAD)`, not `invert`, so the rhythm
is CELL's.

Measured in the verdict state: Db2 and G1 at the same level (−16.4 each at
the test's volume), the Db with 4 dB more in the speech band.

## TEARS: grief

`TEARS_DEGREES = (3, 1, 0)`: b3, b2, 1, falling onto the tonic.
`tears(tonic, every=16, length=14, velocity=56)` names the note it lands
on: `tears("G5")` is Bb5 Ab5 G5 (2:28, 3:00); `tears("C#5")` is E5 D5 C#5
(5:25); `tears("D5")` is F5 Eb5 D5 (12:31); `tears("B4")` is D5 C5 B4
(19:39). Each note is a little softer than the one before.

- In the bass, one note per phrase (17:55): D2, C2, B1. Same degrees.
- As the riff's cadence: it is already `MOUSE_TAIL`.

Measured: alone and far, −40.3 dBFS, 26 dB under the voice.

## MASTS and the sail figure: the ship

`masts(tonic)` returns the three pitches 1, 5, 9: `masts("C#4")` = C#4,
G#4, D#5; `masts("D4")` = D4, A4, E5. Single notes far apart, or a chord
on the pad (`stack("C#3")`). There is never a fourth: the place where one
is due gets a choked note or nothing.

`sail(tonic, gap=6, length=10)`: the tonic, then the fourth above it
(C#5 → F#5). It is MOUSE's middle note arriving early.

## SWISH: the Queen's dress

Not notes. `swish(sec, at, bars, pan, volume, reverb)` on track 4 in
`SWISH_STATE`: each of the three parameters goes from its first value to
its second.

| Cue | Call |
|---|---|
| 3:13, leaving | the defaults: `pan=(64, 20), volume=(96, 60), reverb=(20, 110)` |
| 4:29, arriving | `pan=(20, 64), volume=(60, 96), reverb=(110, 0)` |
| 4:51, pacing | two short ones, `bars=1`, `pan=(40, 90)` then `(90, 40)` |
| 16:47, remembered | the 3:13 shape, `volume=(70, 40)`, with `delay_send` up |

Measured (the 3:13 shape): noise above 5 kHz, −29.3 dBFS, moving 7 dB to
the left by its third bar.

## The pulse

`heartbeat(note, velocity)`: steps 0 and 3, the second softer.
`drums(sec, hits, at)`: the kit, `hits` as (step, "k" | "s" | "h",
velocity). The stages of `mouse`, per bar unless it says per measure:

    half-time (per measure):  [(0, "k", 112), (8, "s", 112)]
    full:                     [(0, "k", 112), (4, "s", 112)]
    with hats:                [(0, "k", 112), (2, "h", 60), (4, "s", 112), (6, "h", 60)]
    double kick:              kicks on every step but 4, snare on 4

## Harmony

A pedal and what leans on it: `KEYS` and `DRONE_NOTES` give the plan (G,
C#, D, C, B). `fifth(root)` and `stack(root)` (1–5–9) are the clean
chords. The leaning notes are the flattened second (Ab on G; C on B), the
minor third and the tritone. Thirds only where `arrangement.md` names them
(E# in `sails`, F# in `brownies`).
