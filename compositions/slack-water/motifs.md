# Slack Water: motifs

Written in the palette stage, 2026-12-19. All of these are in `common.py`
as phrases: lists of (step, pitch, length, velocity). What each is "for" is
by design; nobody has heard them.

There are five ideas and they share one rhythm, 3+3+2, and one set of
notes, G A Bb C D with E arriving late.

## 1. "tide", the main motif

    TIDE5   step 0   3    6    8    12
            G4   Bb4  A4   D5   E5
            vel 96   80   88   112  104

Up a minor third, down a step, up a fourth, up a step. Onset gaps 3, 3, 2,
4, (4): a 16-step cell. `TIDE4` is the first four notes; played every
`TIDE_CELL` = 12 steps it is the slipping form of `current` and `eddies`,
and every `TIDE_BAR` = 16 steps with all five notes it is the locked form of
`turn`.

The D is the loudest note on purpose: while the cell slips, it is the note
the ear follows across the beat. The E is the withheld note; nothing on
tracks 2 or 3 plays E before `turn`.

What it is for: it is the piece. It is the "hi-hat" pattern of the first
half and the tune of the second.

Transformations planned:

- as noise (pitch hidden): `sluice`, `current`, by track 2's sound;
- thinned to its first one, two or three onsets: `sluice` bars 1 to 6
  (`thin(TIDE4, [0])`, `[0, 2]`, `[0, 1, 2]`);
- displaced: tiled every 12 steps against the 16-step bar;
- accents moved: a 20-step velocity cycle over it in `eddies` (`accent`);
- augmented: `stretch(TIDE4, 2)` in `slack` (24-step cell), `stretch(TIDE5,
  2)` and `stretch(TIDE5, 4)` on track 4 in `open`;
- a note refused: `thin(..., [0, 1, 2])` in `slack`, statement 3;
- octave down and up: `transpose(.., -12)` in `slack`, `transpose(.., 12)`
  as shimmer in `open`;
- without its Bb: G A D E in the thinning of `turn`, which is the chord P4;
- shared between two tracks: `TIDE4` on track 2 plus `LONE_E` on track 4 is
  the whole motif with its last note an octave up (E6 for E5), in `sluice`
  bars 7 and 11 and in `estuary` bar 5.

## 2. "ebb", the answer

    EBB     step 0   4    10   16
            D5   C5   A4   G4
            len  4    6    6    8

The motif's upper notes handed back down, on track 4. Its rhythm is the
motif's 3+3+2 backwards and doubled (gaps 4, 6, 6), 24 steps long, the same
length as two slipping cells. It avoids the sixth degree and the Bb.

`FLOW` is its mirror, rising: G4, A4, C5, D5 in the same rhythm. It is the
counter-melody of `turn`, which ends by going one step further, to E5.

What it is for: the second voice. It answers downward while the harmony is
dark and upward once it is bright.

Transformations planned: fragments growing from one note to four in
`eddies` (`thin(EBB, [0])`, `[0, 1]`, ...); each single note answered by its
own echoes at 3 and 6 steps, which is "tide"'s opening rhythm (measured: the
echoes are 2 and 8 dB below the note at `delay_send` 70); `stretch(EBB, 2)`
for the slow statement in `open`; `FLOW` spread out with one or two notes
per bar in the gaps of "tide" (steps 10 and 14).

## 3. "heartbeat", the bass movement

    heartbeat(low)   step 0   10
                     G1   low      low is G1, F1, Bb1 or C2

Two onsets per bar. Step 0 never moves; step 10 names the harmony. `kick(low)`
is the same thing inside four beats: G1 on steps 0, 4, 8, 12 with the step
10 note kept between them, so the opening thud is still in the groove at
the peak.

What it is for: pulse and bass at once, since there is no bass track.
Measured: the step 10 pitches read correctly in both the thud and the kick
state (see `instruments.md`).

Transformations planned: G to F under the dark chord; Bb once per cycle in
`eddies`; C (longer, louder, and again on step 14) from `turn` bar 9, the
second arrival; thinning to beats 1 and 3, then to the bare heartbeat.

## 4. The rhythmic figure: 3+3+2

Onsets 0, 3, 6, 8. It is the head of "tide", the tick pattern of `sluice`,
the delay time (3 steps, so one note's echoes fall on 3 and 6), and, read
backwards, the rhythm of "ebb". It has no phrase of its own in `common.py`:
use `TIDE4`.

## 5. The harmony: one moving voice

    P0  G4 A4          hollow   slack
    P1  D4 G4 A4       still    everywhere
    P2  Eb4 G4 A4      dark     first half
    P3  E4 G4 A4       bright   from turn
    P4  G3 D4 A4 E5    fifths   estuary

G4 and A4 (`HELD`) are struck once and held; only the lowest voice moves:
D to Eb and back in the first half, D to E in the second. `breath(sec,
[("P1", 3), ("P2", 1)], at=...)` writes the moving voice alone. The same
gesture a semitone wider is the resolution of the piece.

`swell(sec, start, length)` is the timbral gesture that goes with it: the
pad's FM depth up and back, placed while the moving voice is on its upper
note.

## 6. The lone E

    LONE_E   step 12   E6, 12 steps, velocity 62, on track 4

Step 12 is where "tide"'s fifth note belongs. Over P2 it is a false relation
with Eb4; over P4 it is a chord tone. Same note, same place in the bar, same
sound (`VOICE_FAR`), in `sluice` and in `estuary`.

## How they are heard in the audition

Bars 5 to 8 are `TIDE4` three times and `TIDE5` once while track 2 changes
from noise to tone. Bars 9 to 12 are the breath D, Eb, Eb, E with one swell
and the lone E against the Eb. Bar 13 is one D5 and its echoes; bars 13 to
14 are `EBB`. Bars 15 to 18 are `kick`, `TIDE5`, P3 then P1, and `FLOW` with
its extra E. Bars 19 and 20 are the heartbeat, P4, `TIDE4` and the lone E.
