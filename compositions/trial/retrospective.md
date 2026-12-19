# Slack Water: retrospective

Written in the final review, 2026-12-19, from the score and from recordings.
Nobody has listened to this piece: no stage received a listener's notes
(`state.json` has no feedback, and section 2 is marked unheard). "Measured"
below means a recording showed it; "by design" means the score is written
to do it.

**The driver's whole recording (`previews/full.wav`) is from before this
stage's one change.** In a new recording, bars 1 to 48 will be about 1.6 dB
lower than in that file and bars 49 to 58 between 1.6 and 0 dB lower; from
bar 59 (1:56) it is the same score.

## What only a listener can settle

Listed first because this is what to check when it is played. Times are in
`listening-guide.md`.

1. **1:56 to 1:58, the arrival.** Does the E at 1:57.0 register as a new
   note, the one the tune kept stopping short of? Measured, it is there (26%
   of the energy in its half bar lies within a semitone of E5, 2 dB under
   the kick's fundamental), but it is struck together with the kick's third
   beat. And is the jump into it right? Measured: +9.4 dB from the bar
   before (+10.2 in the new take). It is the one step of that size in the
   piece, and it is intended.
2. **0:24 to 1:28, ticks into tune.** Is there a moment where the ticks
   "become" notes, or does it creep? By design there is none. The mix moves
   on one curve, and the palette measured the pitch appearing gradually,
   but the ear may still hear a threshold.
3. **0:13.5 and 0:21.5 against 3:25.5, the lone E.** Does it sound wrong the
   first two times and right the last? Everything about the harmony's story
   depends on this and no measurement touches it.
4. **Does `turn` feel bigger than the end of `eddies` (1:20 to 1:30)?** This
   is what this stage changed (see below). Measured after the change,
   `turn` is 1.7 to 3 dB above those bars, with more low, high and air.
   Whether that reads as "6 against 8" is for the ear. If the first minute
   and a half now seems too quiet, `FIRST_HALF_VOLUME` in `common.py` is the
   one number (116; 127 undoes the change).
5. **1:38 to 1:56.** The overall level rises 1.6 dB across `slack`, under
   the slow tune. By design it cannot be noticed (about 0.15 dB per value,
   eleven values in eighteen seconds); measured, it adds no clicks. If the
   tune seems to swell there, that is the cause.
6. **The kick and the thud.** They are built from `patches.KICK`, which was
   measured and never heard. Is the thud audible at all on small speakers
   (50 Hz with a little second harmonic)? Is the kick at 2:12 a kick?
7. **`slack` on speakers without bass.** Measured, `slack` keeps almost all
   of the mid band of `eddies` (1.5 dB less) and loses the low band
   entirely. On a system that reproduces 50 Hz it is a clear drop; on one
   that does not, it may hardly be one.
8. **2:44 to 3:16, does `open` sound open?** Width cannot be seen in these
   measurements (only left-right balance is measured), and by the high and
   air bands `open` is duller than `turn`, not brighter. If the room does
   not seem to widen here, the piece's last third is only a fade.
   Also here: is the close voice (track 4, 2:44 to 3:00) pleasant at its
   brightest setting, and are the octave-up ticks with long echoes a shimmer
   or a clutter?
9. **Unisons.** Where two tracks play the same pitch (the tune's G and A
   against the pad's all through `slack`; the D at 1:35.5), the level
   differed between takes by up to 2.8 dB in a bar. If a passage in the
   final recording sounds hollow or lumpy there, record it again before
   changing the score.
10. **0:55.5, the single far note** added in the transitions stage. Does it
    prepare the voice's return at 1:00 or spoil its absence?
11. **0:40 to 0:56.** Sixteen seconds in which nothing is added (see
    "Stretches that stand still"). Long enough to settle into, or too long?
12. **3:16, the last chord.** Measured, its lowest note (G3) is still the
    strongest by 6 to 15 dB. Does it sound like four notes in fifths or
    like one low note with a halo?
13. **Balance left to right at the very end.** Measured: 0.8 and 1.4 dB to
    the right at 3:12 to 3:16 (the voice alone, right of centre), 1.0 dB to
    the left at 3:26 to 3:30. Small, but on quiet, exposed bars.

## What the piece is

Ambient techno, 120 bpm, 110 bars, 3:40, four tracks: a thud that becomes a
kick and goes back; ticks that become a tuned mallet; a pad of three notes
of which only the lowest moves; a far voice that comes near. One five-note
motif (G4 Bb4 A4 D5 E5, 3+3+2+4+4) carries everything. Its fifth note is
withheld for 58 bars while the pad's sixth degree is Eb; it arrives at bar
59 with the kick, the pad's Eb becomes E, and the four-note cell that had
slipped against the bar (12 steps in 16) becomes a five-note cell that fits
it. Seven sections: `sluice`, `current`, `eddies`, `slack`, `turn`, `open`,
`estuary`.

## What worked, by the measurements

From the whole take (`previews/full.txt`, and the same file measured bar by
bar), except where a later take is named.

- **Level follows the plan.** Planned energy 2, 4, 6, 2, 8, 6, 1; measured
  RMS by section -25.1, -21.5, -19.9, about -24.8 (`slack`, mean of its
  bars), -18.9, -22.9, -29.5 dBFS. The loudest stretch is bars 67 to 76
  (-17.9 to -18.6), which contains the planned peak, `turn` bars 9 to 16
  (song bars 67 to 74).
- **Peaks.** Whole-file peak -6.2 dBFS, in `turn` (bar 68). Nothing above
  -5; the busiest bars peak between -8.0 and -6.4, inside the target of -8
  to -5. No flat-topped samples and no unplanned silence were reported.
- **Clicks.** 265 listed, all on steps where the score has a tick or a kick
  (checked from the full list, `tools/clicks.py`). The few that are off the
  plain pattern are scored ghost notes (bar 8 step 11, bar 10 step 14, bar
  21 step 3, bar 70 step 11). None in `slack` beyond its own notes, none
  in `open` after bar 84, none in `estuary` or the tail.
- **The low band tells the story of the kick.** 13 (thud), 17 to 20 (kick),
  absent for the ten bars of `slack` (27 to 45 dB down), back at 19 on bar
  59, down to 13 again by bar 93.
- **Process A shows in the air band.** The noise ticks fill it in `current`
  (up to +9); it falls through `eddies` as they gain pitch (to -13 to -24
  by bars 45 to 47) with no single bar where it drops out.
- **The arrival.** Bar 58 is the quietest bar between bar 1 and bar 105
  (-29.0); bar 59 is 9.4 dB above it; the fifth note is measurably present
  (point 1 above).
- **The ending has time.** After the last note the level falls evenly, 4.6
  dB per bar: -37.1 in bar 106, -55.5 in bar 110, -62.6 in the five
  seconds the recording runs on. (The report's "level changes by -17 dB at
  bar 109" is its four-bar rows straddling that fall, not a step.)
- **Left-right balance** stays within 0.8 dB except for the two places in
  point 13.

From the score:

- **The second half develops the first.** Nothing in `turn`, `open` or
  `estuary` is new material: the motif gains its note and locks; "ebb" is
  inverted to rise (`turn`), then returns in its first form over the new
  chord (`open`); the pad's breath is the same gesture a semitone wider;
  the old three-bar period survives as an accent (`turn`) and as the
  shimmer's rotation (`open`); track 4 takes the tune at half and quarter
  speed; `estuary` bar 5 is `sluice` bar 7 note for note with pitch added.
  The one new pitch in the bass (C, bar 67) is the "second arrival" the
  plan asks for.
- **The motif is placed where the concept says it returns**: complete from
  bar 60 in every bar; on track 4 from bar 83; split between two tracks in
  bar 103.
- **The most interesting sound gets room.** The tick-turned-mallet is
  exposed twice at the point where it has just become a tune: over the
  thinning kick in bars 45 to 48 and alone for all of `slack`.

## Stretches that stand still

The longest run in which nothing is added or removed is `current` bars 9 to
16 (song bars 21 to 28, 0:40 to 0:56): measured RMS within 0.2 dB for eight
bars. It is deliberate ("time to inhabit the groove"), and it is not
literally static: process A runs under it, the cell lands on a different
beat in each bar with a three-bar period, and there are scored small
variations. Next are `turn` bars 11 to 16 (2:16 to 2:28; the second voice's
line still grows there) and `estuary` bars 2 to 4 (3:18 to 3:24: thud and
fading chord only, six seconds, the still water the title means). I left
all three as they are. Whether the first is too long is point 11.

## What this stage changed

One change kept, one tried and taken back. Three were allowed; the piece
measured clean, and I did not find a third passage where a change could be
justified without ears.

1. **The first half is 1.6 dB lower; `slack` brings the level back.**
   Measured on the whole take, the last build bars of `eddies` (41 to 44:
   -18.9, -19.1, -19.3, -18.3) were as loud as the arrival of `turn` (59 to
   66: -19.0) and within a dB of its peak, where the plan has energy 6
   against 8. `turn` has no headroom (the overall level and track 1 are at
   their maxima and the peak target is met), so the palette's own rule
   applies: make the others quieter. `sluice` now pins `pattern_volume` at
   116 instead of 127, and `slack` returns it to 127 on one line over its
   bars 2 to 10. Balance between tracks and effects is untouched.
   Measured (`previews/bars-30-62`): bars 31 to 47 are 1.4 to 2.0 dB lower
   than in the whole take (2.6 in bar 44, a unison bar), now -20.7 to -20.9
   in bars 41 to 45; bars 59 to 62 are identical to the whole take within
   0.1 dB (-19.6, -18.9, -18.9, -19.0); no click in `slack` apart from its
   notes. `sluice` and `current` were not recorded again: the same control
   was measured on 17 bars of `eddies`, and I assume it acts the same on
   them.
2. **Tried: a brighter reverb in `open`** (`reverb_lowpass` to 108 instead
   of 90), because the high bands do not show the room opening. Measured
   (`previews/bars-82-106-lowpass108`): no gain; high band of bars 83 to 90
   within 0.6 dB of the whole take in six bars of eight and lower in two,
   air band 1 to 3 dB lower. Taken back, so `open` is the score the driver
   recorded.

Plan files brought in line: `concept.md` (dynamic shape), `arrangement.md`
(new last row and note in the parameter table), `instruments.md` ("Level"
rule and effects table), `continuity.md` (`pattern_volume` rows for
`sluice` and `slack`).

## Weaknesses that remain

- **The peak's margin is small and partly bought by a fader.** Before the
  change the planned 6-against-8 was under 1 dB of RMS. It is now about 2.5
  dB, by lowering the first half, not by anything in `turn`. `turn`'s real
  advantages over `eddies` are in the bands (low +1, high +3 to +5, air +10
  or more), not in level.
- **"The room opens" is not visible in what was measured.** The brightest
  stretch of the piece is `turn` (high band 8 to 9.5); `open` is 2 to 7 dB
  under it and falling, and the very top of the spectrum is fullest in the
  first minute, when the ticks are noise, and nearly empty at the end. The
  opening is carried by reverb length, delay width and panning, none of
  which the analyzer reports. If it does not come across by ear, the
  remedy is in the sources of `open` (the shimmer's level, the close
  voice's brightness), not in the reverb's filter, which I tried.
- **`slack` is a drop in the low band only.** It holds nearly all of
  `eddies`' mid band (point 7), and bar for bar it is no quieter than
  `sluice`, the other "energy 2" section, until its last bar.
- **Levels at unisons vary by take** (point 9), up to 2.8 dB in a bar. The
  score cannot fix that without giving up the unisons, which are the
  design.
- **Eight of eight voices** by the build's estimate, seven by the count
  with real envelope values (`tools/voices_real.py`). No cut-off note has
  been measured, but there is no margin.
- **The last chord is bottom-heavy** by measurement (point 12).
- **No listener at any stage.** The palette, the first two sections and
  everything since passed on measurements and a reviewer who also cannot
  hear. Every "by design" in the guide is unverified.
- **No whole take of the current score exists.** `previews/full.wav` has
  the first half at the old level.
