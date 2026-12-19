# Slack Water: arrangement

120 bpm, 4/4, 16 steps per bar, 2 seconds per bar. 106 bars of music plus 4
bars of tail: 110 bars, 220 seconds, 3:40. This file matches
`arrangement.json`; change both together.

Read `concept.md` first: the motif ("tide"), the answer ("ebb"), the
"heartbeat", the pad voicings P0 to P4 and the long processes A to E are
defined there and only referred to by name here.

Everything below is plan, not measurement. Parameter values are targets for
the palette stage to calibrate; the directions and the timing are what
matter.

| # | Section | Bars | Song bars | Start | End | Energy | Purpose |
|---|---------|-----:|-----------|------:|-----:|-------:|---------|
| 1 | sluice  | 12 | 1-12   | 0:00 | 0:24 | 2 | The enclosed room. Teach the 3+3+2 tick on the bar line; plant the lone E against Eb. |
| 2 | current | 16 | 13-28  | 0:24 | 0:56 | 4 | The thud becomes a kick; the tick cell shortens to 12 steps and starts slipping. A groove to live in. |
| 3 | eddies  | 20 | 29-48  | 0:56 | 1:36 | 6 | Most complex rhythm. The ticks turn into the tune without a moment of change. The dark chord takes over. |
| 4 | slack   | 10 | 49-58  | 1:36 | 1:56 | 2 | The current stops. No kick, no bass, no sixth. The tune alone at half speed, one note short. |
| 5 | turn    | 24 | 59-82  | 1:56 | 2:44 | 8 | The fifth note, the kick, the lock, the bright chord; then the bass moves to C. The peak. |
| 6 | open    | 16 | 83-98  | 2:44 | 3:16 | 6 | Out onto open water. The far voice, now close, carries the whole motif at half speed. |
| 7 | estuary |  8 | 99-106 | 3:16 | 3:32 | 1 | The opening again, changed: the same thud, the same lone E, now consonant. |
|   | (tail)  |  4 | 107-110 | 3:32 | 3:40 | 0 | Echoes and reverb die away. |

The lengths differ on purpose: 20 bars for `eddies` makes the 12-step cell
arrive back on the downbeat exactly at `slack` (see process C), 10 bars for
`slack` makes the half-speed motif run over the boundary into `turn`, and
`turn` is the only long section because it is the only one that has earned
the right to stand still.

Shapes: `sluice` accumulates; `current` builds for 8 bars then holds for 8;
`eddies` builds for 16 then dissolves over a 4-bar extension; `slack` is
flat and ends in near-silence; `turn` arrives at full strength, rises once
more at bar 9, holds, and starts to thin; `open` descends all the way;
`estuary` is still.

---

## 1. sluice (12 bars, song bars 1-12)

**Tracks.**
- Track 1: sub thud, "heartbeat" (steps 0 and 10), no pitch drop. From bar 1.
- Track 2: dry noise ticks at centre. From bar 2 (bar 1 is the thud alone).
- Track 3: pad, dark, slow attack. From bar 3.
- Track 4: the lone E6, twice.
- Voices: at most 1 + 1 + 3 + 1 = 6.

**Harmony and rhythm.** Bass step 10 is G except under P2, where it is F.
Pad: P1 from bar 3 to 6, P2 bars 7-8, P1 bars 9-10, P2 bars 11-12. G4 and A4
are struck once at bar 3 and held to the end of the section and beyond; only
the D/Eb voice is restruck.

Ticks are bar-aligned here (16-step bar, onsets chosen from 0, 3, 6, 8),
played at the motif's pitches G4, Bb4, A4, D5 although no pitch should be
audible yet. They accumulate: bar 1 none, bar 2 onset 0 only; bars 3-4 onsets 0 and 6;
bars 5-6 onsets 0, 3 and 6 with one bar missing its first tick; from bar 7
all four (0, 3, 6, 8) in every bar. Small differences in velocity and a
ghost tick now and then, but the bar-aligned 3+3+2 must be learned firmly by
bar 12, because `current` will take it away.

**Motifs.** Heartbeat (introduced). The motif's rhythm as ticks
(introduced, pitch hidden). The lone E: E6 on track 4 at step 12 of bar 7
and of bar 11, about 12 steps long, quiet. Step 12 is where the motif's
fifth note belongs in the 16-step cell, so bars 7 and 11 are in fact the
complete motif shared between tracks 2 and 4, unintelligible for now. The
identical configuration returns in `estuary` bar 5. The first "swell" on
the pad, small, in bars 11-12.

**Sound.** Everything starts at its narrowest: pad filter low, reverb short
and dark with low mix, delay feedback about 30, all pans centre, track 2 as
pure noise with its shortest decay. Slow changes inside the section: pad
filter opens a little from bar 3 to 12 (62 to 70); track 1 level rises
slightly (by velocity); track 2's `delay_send` is 36 in bars 1-2 and falls
to its standing 20 over bars 3-6, so the echoes at 3 and 6 steps sketch the
figure before the played ticks take those places.

**Inherits.** Silence. The piece starts with the thud alone on beat 1.

**Hands over.** No gap and no fill. The last bar is like the one before it;
the change at `current` bar 1 is that a tick falls where one is not expected
(the cell restarts after 12 steps) and that the thud gains a beat. Pad G4
and A4 ring across the boundary. Leave `lfo1_depth` on track 1 and the
track 2 process parameters untouched at their starting values: `current`
ramps them from bar 1.

**Processes.** A: 0%, pure noise. B: stated (E6 over Eb4). C: not started;
the cell is still bar-aligned. D: narrowest point. E: two notes, far away.

---

## 2. current (16 bars, song bars 13-28)

**Tracks.**
- Track 1: thud turning into kick. `lfo1_depth` ramps from 64 to 76 over
  bars 1-8, drive rises to 70 (the last 20 are kept for `turn`). Bars 1-4:
  steps 0, 8, 10. From bar 5: steps 0, 4, 8, 12 plus step 10 (quieter).
  Velocities are about 14 below `common.kick`'s (98, 88, 94, 88), because at
  full velocity this section measured as loud as the planned peak; `eddies`
  and `turn` raise them.
- Track 2: the four-note motif as a 12-step cell (onsets 0, 3, 6, 8; pitches
  G4, Bb4, A4, D5), starting at bar 1 step 0 and never reset.
- Track 3: pad.
- Track 4: silent (it is missed on purpose) until beat 4 of bar 16, where
  it plays one D5 as the far voice of `sluice` (3 steps, velocity 60), in
  the hole the kick leaves. Added in the transitions stage.
- Voices: at most 2 + 2 + 3 = 7; shorten track 2's release if the count
  rises.

**Harmony and rhythm.** Four-bar harmonic cycle: P1 for three bars, P2 for
one (bars 4, 8, 12, 16). Bass step 10: G, G, G, F. The cell meets the bar
line every third bar (bars 1, 4, 7, 10, 13, 16), the harmony turns every
fourth: the two coincide at bars 4 and 16. Let the motif's D5 be the
loudest tick, so the ear follows it wandering across the beat.

Bars 1-8 build (kick forming, beats added at bar 5). Bars 9-16 change
nothing but the slow automation and small variations (a dropped tick, a
ghost kick at step 14 once or twice): time to inhabit the groove.

**Motifs.** Heartbeat absorbed into the kick pattern (step 10 stays). Motif
as slipping ticks. Swell on the pad in each P2 bar, still modest.

**Sound.** Process A begins: one continuous line for each of track 2's
noise-to-tone parameters from bar 1 here to `eddies` bar 16 (36 bars); by
the end of this section about a third of the way, so that pitch is at most
a suspicion. To keep it one line, this section ends on the one-third
values exactly at its last step and `eddies` continues from there. The two
halves are one curve (`common.tick_line`), so the rate of change does not
jump at the boundary (written as two straight lines it doubled there). Pad filter opens a little more (70 to 78). The room a little
wetter: `reverb_decay` 62 to 70 and track 2's `reverb_send` 10 to 18
(`reverb_mix` is already at 100, so it is not the control).

**Inherits.** Pad G4 and A4 still held from `sluice`; they end one step
before bar 4 and are struck again there, at the first P2 bar, and held to
one step before beat 4 of `eddies` bar 2. The first D4 is released four steps early
(bar 3 step 12) to keep that restrike to 7 voices. All automated parameters
from where `sluice` left them.

**Hands over.** At the boundary the cell is 4 steps into a statement (256
mod 12 = 4): `eddies` must continue it, not restart it. The last bar (16) is
a P2 bar with F in the bass; `eddies` bar 1 returns to P1 and G. Nothing
drops out at the boundary. The only announcement is in bar 16: the kick
omits beat 4, and in the hole track 4, still far away, plays the D5 with
which it will enter at mid-distance on the downbeat of `eddies` bar 3.

**Processes.** A: 0% to about 33%. B: Eb one bar in four. C: running since
bar 1, 21.3 cells in this section. D: slightly wetter, still centre.
E: absent, then one far note on the last beat.

---

## 3. eddies (20 bars, song bars 29-48)

**Tracks.**
- Track 1: kick, full pattern, until bar 18. Bar 19: beats 1 and 3 and step
  10. Bar 20: step 0 only. Velocities rise by 8 over bars 1-6 (to 106, 96,
  102, 96: still 6 to 8 below `common.kick`) and fall again from bar 17.
- Track 2: 12-step cell continues from phase 4. A 20-step (5-beat) accent
  cycle is laid over its velocities from bar 1 step 0: 16 accent cycles fit
  the section exactly. Track 2 starts to move off centre. Its velocities
  ease to 0.84 of the motif's by bar 17, because a tuned tick measures much
  louder than a noise tick; `turn` gives them back.
- Track 3: pad, with the dark chord growing. G4 and A4 are struck again on
  beat 4 of bar 2 and held to the end of `slack` bar 9.
- Track 4: enters in bar 3 with single notes of "ebb", each answered by its
  own echoes at 3 and 6 steps (the spatial gesture).
- Voices: 7 by the build's estimate. Track 4's "ebb" is played with its
  D5 and C5 shortened to 3 steps so that it holds one voice at step 10,
  where track 1 has two.

**Harmony and rhythm.** Four-bar cycle, now half dark: P1, P1, P2, P2, four
times (bars 1-16). Bass step 10: G, Bb, F, F. Bars 17-20 are an extension:
P2 held for all four bars, the longest Eb in the piece, with the largest
swell so far.

Three cycles run at once: 12 steps (motif), 16 steps (kick), 20 steps
(accents). The cell meets the bar line at bars 3, 6, 9, 12, 15, 18. The
kick is the anchor and does not vary before bar 19.

All three cycles start together only once, at bar 6 step 0 (and next at
`slack` bar 1).

Track 4: bar 3 D5 alone (placed on the downbeat where cell and bar meet, in
the hole the kick left in `current` bar 16). Bar 6 (where the three cycles
meet): D5, C5. Bar 8: C5 alone. Bar 11: D5, C5, A4; that D5 falls where the
tick cell's own D5 would, and the tick leaves it out. Bars 13-14: the whole
"ebb", D5 C5 A4 G4. Bars 15-17: "ebb" again at half speed, quieter, its G4
filling bar 17. Bar 20 step 12: D5 again, in unison with the tune's last
D5, held through `slack` bars 1-2 (velocity 66: at 76 it made `slack` bar 1
as loud as `eddies` bar 20).

**Motifs.** Motif on track 2 (rhythmic displacement by the 12/16 slip,
changing accents by the 20-step cycle). "Ebb" introduced by fragments,
growing from one note to four. Echoes completing a rhythm. Bass Bb for the
first time (the only place the bass has the minor third).

**Sound.** Process A continues on the same lines and completes at bar 16:
track 2 is a tuned mallet from there. Track 2 pan drifts a little left
(64 to 54 over bars 3-16), track 4 is a little right (72; automation, not
LFO). Delay feedback rises to 45. Pad filter (78 to 85), chorus send (0 to
20) and FM depth rise through bars 1-16; in bars 17-20 the pad swells (to
82) and track 2's delay send rises (30 to 48) so that the tune trails
echoes as the kick falls away. Reverb decay 70 to 80 and lowpass 60 to 68
over the whole section. Track 4 is at `VOICE_MID` with `amp_release` 25, from bar 1 step 8.

**Inherits.** Cell phase 4. P2/F in the last bar of `current`. Process A
values at one third.

**Hands over.** Bars 17-20 are the transition and belong to this section:
the kick thins (see above), the tune is exposed for the first time. The
cell completes its 48th statement on the last step of bar 20, so `slack`
bar 1 starts a statement on the downbeat. Track 4's D5 (to the end of `slack` bar 2) and the pad's G4 and
A4 (to the end of `slack` bar 9) ring into `slack`; the pad's Eb4, held
since bar 15, is released at the end of bar 20 and is never played again. End all track 1 gestures by the last step: `slack`
does not touch track 1, and `turn` needs it free.

**Processes.** A: 33% to 100% by bar 16. B: Eb half the time, then all the
time (bars 17-20). C: phase 4 to phase 0; 26.7 cells. D: first widening
(pans, feedback). E: fragments, mid-distance.

---

## 4. slack (10 bars, song bars 49-58)

**Tracks.**
- Track 1: silent. No kick, no bass.
- Track 2: the four-note motif at half speed: a 24-step cell, onsets 0, 6,
  12, 16, from bar 1 step 0. Six statements fill bars 1-9. A seventh starts
  at bar 10 step 0.
- Track 3: P0, two voices (G4, A4). No lowest voice, so no sixth and no D.
- Track 4: the D5 held from `eddies` (bars 1-2), fading under the tune
  (`volume` 84 to 58 by beat 4 of bar 1, to 40 by the end of bar 2: at full
  level it measured louder than everything else together), then one quiet A4 on step 12 of bar 6, the lone E's place in
  the bar, 8 steps long. Otherwise silent.
- Voices: at most 2 + 2 + 1 = 5.

**Harmony and rhythm.** Harmony is suspended: G and A only in the pad, the
bass implied by memory. No pulse except the motif's own 3+3+2 at half speed.
The six statements are not identical: statement 3 leaves out its D (the
rise is refused), statement 4 holds its D longer and is answered by track
4, statement 5 is played an octave lower (G3, Bb3, A3, D4), statement 6 is
the quietest and drags behind the grid (up to half a step). Velocities are
0.84, 0.78, 0.74, 0.76, 0.80, 0.60 and 0.70 of the motif's. Every statement
stops on D or before it. The gap after each D (8 steps) is where the E would go.

Bar 10: the pad is released on beat 1 (its release rings). The seventh
statement plays G4 at step 0, Bb4 at step 6, A4 at step 12. Its D5 falls on
step 16, which is `turn` bar 1 step 0: write that note in `turn`, not here.
Beat 4 of bar 10 is the emptiest moment of the piece: one A4 and reverb.

**Motifs.** Motif in augmentation, exposed, on a now clearly tuned track 2.
Fragmentation (statement 3), octave displacement (statement 5). The withheld
note.

**Sound.** Reverb becomes the foreground: over bars 1-4 `reverb_decay`
rises 80 to 96, `reverb_mix` 100 to 112, track 2's `reverb_send` 30 to 58
and its `amp_decay` 48 to 62 (its longest). Width closes: track 2 and track
4 pans return to centre (64) by bar 8, so that `turn` can open again. Delay
feedback rises to 50 through bar 8 and falls to 35 during bars 9-10, and
track 2's `delay_send` falls 48 to 38 in those two bars, so the downbeat of
`turn` is clean. The pad recedes over bars 1-8: `filter_freq` 85 to 77,
`reverb_send` 30 to 50 (`turn` opens both again). Track 4, while silent in
bars 3-5, moves back toward the far voice: `volume` 77, `reverb_send` 112.

Track 1 is silent, so its sound can be prepared: nothing needs changing
(`lfo1_depth` is still at kick depth), but if `turn` wants more drive or a
longer decay, set it here, during silence, where a step cannot be heard.

**Inherits.** Cell at phase 0. Track 4's D5 and the pad's G4 and A4, still
sounding. The kick has just played its last note at `eddies` bar 20 step 0.

**Hands over.** The unfinished seventh statement is the hand-over. Every
gesture ends by the last step of bar 10. Pad is released, so `turn` can
strike a full chord. `turn` inherits a deep, centred room and has to undo
what it does not want: track 2 `amp_decay` 62 and `reverb_send` 58, pad
`reverb_send` 50 and `filter_freq` 77, `reverb_mix` 112, `reverb_decay` 96,
and track 4 as a far voice (set it to mid or near in silence before its
bar 5).

**Processes.** A: complete; the tune is heard plainly. B: neither Eb nor E.
C: half speed, on the bar line every three bars (bars 1, 4, 7, 10).
D: deep but narrow. E: one held note and one quiet answer.

---

## 5. turn (24 bars, song bars 59-82)

**Tracks.**
- Track 1: kick from bar 1 step 0: steps 0, 4, 8, 12 plus step 10.
  Velocities 108, 100, 106, 100 in bars 1-8 (above `eddies`, 4 under
  `common.kick`) and `common.kick`'s 112, 104, 110, 104 from bar 9. A ghost
  kick on step 14 of bar 8, where the second C will fall. Bar 16 has no beat
  4 (track 4's E5 stands there), as `current` bar 16 had none.
- Track 2: bar 1: D5 at step 0 (finishing the statement begun in `slack`),
  E5 at step 8, long, the first E. From bar 2: the complete five-note motif
  as a 16-step cell (onsets 0, 3, 6, 8, 12), locked to the bar.
- Track 3: P3 from bar 1 (slow attack, so it arrives under the E), then the
  breath, now D to E.
- Track 4: counter-melody from bar 5.
- Voices: 7 by the build's estimate, and 7 counted with the envelope values
  the section really has (`tools/voices_real.py`): track 2's decay is
  shortened again from bar 2, the pad's release is 32, and track 4 does not
  sound across a downbeat where the pad's moving voice is restruck.

**Harmony and rhythm.** Bars 1-2 P3, bars 3-4 P1, bars 5-6 P3, bars 7-8 P1,
bars 9-10 P3, bars 11-12 P1, then P3 and P1 alternate every two bars to bar
24 (bars 23-24 are P1). The largest swells are in the P3 bars 9-10 and
13-14.
Bass step 10 is G throughout bars 1-8. From bar 9 (song bar 67) the bass
moves. Bars 9-10 are P3 bars, so the C arrives with the bright chord at the
start of the peak (in bars 1-2 and 5-6 the bright chord stood over G). In
every P3 bar
from then on the step 10 note is C, longer and louder than the step 10
notes before it, and a second C sounds at step 14. The four beats stay on G
in every bar. That C is the second arrival.

- Bars 1-8: arrival. Everything locked, bright, wide.
- Bars 9-16: the peak. Bass C enters at bar 9. After bar 10 nothing new is
  added: the groove stands still for six bars with only small variation.
- Bars 17-24: thinning. Track 2 drops its Bb first, leaving G, A, D, E (the
  notes of P4), then begins to throw single notes up an octave (A5 in bar
  19, D6 in bar 21, G5 in bar 22, A5 and D6 in bar 23, G5 and A5 in bar 24;
  never E6, which is kept for `open` and `estuary`). The kick's beats 2 and
  4 fade (104 to 74), its pitch drop starts to shrink, and the second C (step
  14) stops after bar 18. Track 4 rests from bar 20 step 6 to the end; it
  needs no pickup.

Track 4's counter-melody is "ebb" inverted so that it rises, said three
times: G4, A4 and, after a bar's rest, C5 (bars 5, 6, 8: it stops on the
note the bass takes a bar later); G4, A4, C5, D5 (bars 9-12); and G4, A4,
C5, D5, E5 (bars 13-16), the E5 on beat 4 of bar 16 in unison with the
tune's. One or two notes per bar on steps 10 and 14, the gaps of track 2's
cell. Then, in bars 19-20 (P1 bars), the head of the motif at half speed,
G4, Bb4, A4 from beat 2 of bar 19: the Bb the tune has just dropped, and
the first three notes of what track 4 plays in `open`.

A memory of the old cycle: the tune's G4 is leaned on (+8) every third bar
(bars 3, 6, ... 24), the bars where the slipping cell would have met the
bar line had it gone on from `slack`.

**Motifs.** The motif complete for the first time. Inversion of "ebb".
The breath a semitone wider. Bass movement to C. The largest swell, at
bars 9-10 and 13-14 (P3 bars).

**Sound.** From bar 1: pad filter opens over bars 1-4 (77 to 90, then 95
by bar 9), pans spread again and further than in `eddies` (track 2 to 46,
track 4 at 80), pad chorus send rises (20 to 50 by bar 9), `reverb_mix`
falls back from 112 to 100 over bars 1-3 (`reverb_decay` stays at 96),
`reverb_lowpass` 68 to 80 and `delay_width` 64 to 84 by bar 9. Track 1
`drive` rises from 70 to 90 over bars 1-8, is highest in bars 9-16, and
falls to 80 by the end. Delay feedback 40, rising to 46 over bars 17-24
with track 2's `delay_send` (50 to 62). Track 2's `a_level` 95 to 103 by
bar 13 and back by the end. Track 4 is between mid and near (`volume` 88,
`reverb_send` 70, `delay_send` 60, `a_level` 62), and is moved to
`VOICE_NEAR` with `pan` 88 while it is silent in bars 21-24, so that `open`
finds it close. The pad's `amp_release` is 32. From bar 17: `lfo1_depth` on
track 1 begins to fall, to reach 64 at `open` bar 8. Write it as with
process A: `turn` ramps to the halfway value (about 70) exactly at its last
step, and `open` continues from there to 64 at the same slope. Neither
section's gesture crosses the boundary.

Watch the peak level in bars 9-16: kick, bass C, pad swell and reverb
together. The README records a swell that reached -0.8 dBFS.

**Inherits.** Near-silence, three notes of an unfinished motif, a released
pad. Pans at centre. Track 1 untouched since `eddies` bar 20.

**Hands over.** By bar 24 the motif on track 2 is thinned and partly an
octave up, the kick is softer, and the pad is on P1 (bars 23-24). `open`
bar 1 continues all of these. There is no drop and no fill. The pad's G4
and A4, held from bar 1, are struck again on beat 4 of bar 24 (the D4 lets
go a beat earlier), so their slow attack arrives on `open`'s downbeat; that
pair is held to `open` bar 16 step 0 (`HELD_INTO_OPEN` in
`sections/05_turn.py`).

**Processes.** A: complete; begins to climb. B: E arrives (bar 1), is
adopted by the pad (bar 1), confirmed by the bass (bar 9). Eb is gone.
C: resolved; the cell is 16 steps from bar 2. D: widest so far. E: a true
second voice.

---

## 6. open (16 bars, song bars 83-98)

**Tracks.**
- Track 1: bars 1-8 kick on beats 1 and 3 plus step 10, losing its pitch
  drop; beat 3 fades out over bars 5-8. From bar 9 the heartbeat alone
  (steps 0 and 10) as a sub thud. Bar 12 has no step 10.
- Track 2: an octave up, G5, A5 and D6 only (no Bb, and no E of its own),
  two notes of each 16-step cell, which two rotating every three bars;
  quiet, with long echoes. One note a bar from bar 10; last notes in bar 13
  (G5, A5). Three notes besides: E5 on bar 1 step 12 (its last low note, a
  bar before track 4's first E5), and E6 on step 12 of bars 4 and 12.
- Track 3: pad, widest and brightest at bar 1, darkening and stepping back
  from bar 9 (it measured as the part that holds the level).
- Track 4: the principal voice. The complete motif at half speed (32 steps,
  onsets 0, 6, 12, 16, 24: G4, Bb4, A4, D5, E5), four statements in bars
  1-8. Bars 9-12: "ebb" in its original falling form, once, at half speed
  (three bars; bar 12 is a rest). Bars 13-16: the motif at quarter speed
  (onsets 0, 12, 24, 32, 48), so its E5 falls on bar 16 step 0 and is held
  to `estuary` bar 1 step 4.
- Voices: 7 counted with the section's real envelope values
  (`tools/voices_real.py`); the build's estimate, which uses the pad's
  starting release of 50, says 8.

**Harmony and rhythm.** Two-bar breath, continuing the alternation from
`turn`: P3 in bars 1-2, P1 in bars 3-4, and so on through bar 12 (bars 11-12
are P1); P3 held in bars 13-15. Bass step 10: G under P1, C under P3.
From bar 9 the kick is gone and the heartbeat's step 0 is G, step 10 is G
or C as before; the last bass note of the section is C (bar 16 step 10).

The four half-speed statements on track 4 vary: the second stops on D5 and
leaves the E to track 2, which plays E6 a beat later (bar 4 step 12: the
lone E's place in the bar, and the mirror of `estuary` bar 5, where the
ticks play G Bb A D and track 4 the E6); the third is complete and the
fullest; the fourth is complete, plain and softer. Track 4 itself plays no
E6 here: that is kept for `estuary`.

**Motifs.** Motif transferred to track 4, augmented twice. "Ebb" in its
original form, now over the bright chord (changed harmonic context: its C
is now the root of the bass's C). Octave displacement on track 2.

**Sound.** Widest space: pans furthest apart at bars 1-8 (track 2 at 40,
track 4 at 88), `delay_width` 84 to 104, delay feedback 52 from bar 5 to
bar 12, `reverb_decay` 96 to 112 and `reverb_mix` 100 to 106 through the
section, pad chorus send 80. Track 4 is at its closest (`VOICE_NEAR`) in
bars 1-8, then recedes and comes in from the right (`volume` 82,
`reverb_send` 76, `a_level` 64, `pan` 74 by the end). Track 1:
`lfo1_depth` down to 64 by bar 8, drive down to 20 by bar 12, decay 80
(the thud of `sluice` exactly). Track 2: `delay_send` 84, `reverb_send`
64, `volume` 70, `amp_decay` 36. Pad from bar 9: `filter_freq` 95 to 72
and `volume` 72 to 62; small swells in bars 1-2, 5-6, 9-10 only.

**Inherits.** Thinning motif, softening kick, P1 in the last two bars of
`turn` (so this section starts on P3), wide pans. The
`lfo1_depth` line from `turn`. The pad's G4 and A4, struck on beat 4 of
`turn` bar 24 and already sounding (to bar 16 step 0 unless
`HELD_INTO_OPEN` is changed): strike only the moving voice. Track 4 already
at `VOICE_NEAR`, `pan` 88.

**Hands over.** By bar 15 only three things sound: the thud, the pad on P3,
track 4. The whole pad is let go on bar 16 step 0, under track 4's E5, with
a long release (`amp_release` 90, ramped in bars 13-14), so that bar 16 is
thud, E5 and the room, and P4 (four voices, G3 added below) can be struck
at `estuary` bar 1. Delay feedback falls to 40 over bars 13-16. `estuary`
inherits the pad quiet and dark (`volume` 62, `filter_freq` 72), track 2
set as shimmer and silent since bar 13, and track 4 between near and mid;
see `continuity.md` for what it must set in silence.

**Processes.** A: track 2 leaves upward as shimmer and stops. B: E in every
voice. C: track 4 keeps the 16-step grid at multiples of it; nothing slips.
D: maximum width and depth. E: arrived; track 4 is the foreground.

---

## 7. estuary (8 bars, song bars 99-106)

**Tracks.**
- Track 1: heartbeat (steps 0 and 10, G only), bars 1-6, each bar quieter.
  Bar 7: step 0 only. Bar 8: nothing.
- Track 2: one statement in bar 5: G4, Bb4, A4, D5 at steps 0, 3, 6, 8,
  quiet, tuned.
- Track 3: P4 (G3, D4, A4, E5), struck once, held to the end of bar 7, then
  released. G3, D4, A4 on bar 1 step 0; E5 on step 2, under track 4's E5.
  Velocities rise with pitch (62, 84, 84, 100): measured, at equal
  velocities the dark filter left G3 some 10 to 19 dB above the others.
- Track 4: E5 from `open` ends in bar 1 (step 4). The lone E6 at bar 5 step 12, long
  (to the end of bar 6), quiet, as in `sluice`.
- Voices: at most 1 + 1 + 4 + 1 = 7.

**Harmony and rhythm.** One chord, G D A E in fifths: the motif's notes
without the Bb, neither major nor minor. The bar-aligned thud of the
opening. Bar 5 is `sluice` bar 7 again, exactly: four ticks at 0, 3, 6, 8,
then E6 at step 12. This time the ticks have pitch, the E completes their
motif, and the chord underneath contains it.

**Motifs.** Heartbeat, lone E and the bar-aligned tick figure all return in
their opening forms in a changed context. The motif is completed across two
tracks and two octaves.

**Sound.** Nothing moves quickly. The pad fades over bars 2-7 by filter and
volume together (`filter_freq` 72 to 66, `volume` 62 to 48; the filter alone
would take the upper fifths first), moves into the room (`reverb_send` 36
to 56) and gets its longest release (`amp_release` 90 to 120, bars 3-6);
reverb stays long. The lone E6 is 20 steps long here (12 in `sluice`). Track 2 at centre again for its one statement.
No delay feedback gesture: let the tail be plain.

**Inherits.** Thud, released pad, track 4's E5 (to bar 1 step 4), a bass
that last played C. The pad at `volume` 62, `filter_freq` 72, `amp_release`
90. Track 2 and track 4 must be set for bar 5 in silence (track 2: `volume`
82, `amp_decay` 48, `pan` 64, low `delay_send`; track 4: `VOICE_FAR`,
`pan` 64). The three-bar period of the old cell, counted on from `open`,
falls on bars 2 and 5.

**Hands over.** To the 4-bar tail: the last events are the thud at bar 7
step 0 and the pad's release at the end of bar 7. Bar 8 is already only
reverb.

**Processes.** A: the tuned tick, once, as a memory. B: resolved. C: on the
bar line, as in `sluice`. D: wide, and empty. E: the far voice is far again,
by its own choice.

---

## Parameter directions by section

Targets to calibrate in the palette stage. "=" means unchanged.

| Parameter | sluice | current | eddies | slack | turn | open | estuary |
|---|---|---|---|---|---|---|---|
| T1 `lfo1_depth` (pitch drop) | 64 | 64 to 76 | = | = | 76, falling from bar 17 | to 64 by bar 8 | 64 |
| T1 `drive` | low (20) | rising to 70 | = | = | 70 to 90 by bar 9, 80 by the end | falling | low |
| T2 noise-to-tone (process A, `common.tick_line`) | noise | to 1/3 | to tone by bar 16 | tone | tone | tone | tone |
| T2 `amp_decay` | shortest | = | longer | longest | medium | short | medium |
| T2 `pan` | centre | centre | slightly left | to centre | left | further left | centre |
| T2 `delay_send` | low | low | rising | to 38 in bars 9-10 | 50, to 62 from bar 17 | high | low |
| T3 `filter_freq` | low, opening | opening | opening | a little closed | open | closing from bar 9 (95 to 72) | closing |
| T3 `volume` | 72 | = | = | = | = | 72 to 62 from bar 9 | = |
| T3 `a_level` (swell, 45 to 85) | small swell | swells in P2 bars | larger | none | largest | gentle | none |
| T3 `chorus_send` | 0 | 0 | low | low | medium | highest | = |
| T4 `reverb_send` | highest | (silent) | high | high | medium (70); lowest (45) set in bars 21-24 | lowest | highest |
| T4 `pan` | centre | (silent) | slightly right | to centre | right | further right (88), back to 74 from bar 9 | centre |
| `delay_feedback` | about 30 | = | to 45 | to 50, then 35 | 40, to 46 from bar 17 | to 52, then 40 | = |
| `reverb_decay`, `reverb_mix` | short, low | a little more | more | high | mix back a little | highest | = |
| `delay_width` | centre | = | = | = | off centre | furthest | = |
| `pattern_volume` (overall level) | 116 | = | = | to 127 over bars 2-10 | 127 | = | = |

The last row was added in the final review. Measured on the first whole
take with 127 throughout, the last build bars of `eddies` (song bars 41-44,
-18.9 dBFS RMS) were as loud as the arrival of `turn` (bars 59-66, -19.0).
`turn` has no headroom left, so everything before it is 1.6 dB lower
(`common.FIRST_HALF_VOLUME`) and `slack` brings the level back on one slow
line (`common.restore_level`). Measured after: `eddies` bars 41-45 at -20.7
to -20.9, `turn` bars 59-62 unchanged.

## Read through as a listener

- 0:00-0:24. A thud every two seconds with a limp after it. Dry ticks gather
  into a figure I can count. A dim chord. Twice, something high and distant
  that sounds wrong against it.
- 0:24-0:56. The thud grows a front edge and then four beats. The figure I
  learned no longer starts where I expect; it comes round every third bar.
  For the last half minute nothing new happens and I settle into it.
- 0:56-1:36. A voice answers from the right, one note and its echoes, then
  two notes, then a falling line. The dark chord stays longer each time. At
  some point I notice I can hum the ticking. The kick thins and stops.
- 1:36-1:56. The tune alone, slow, in a large space. It keeps stopping on
  the same note. Once it refuses even that. It starts again and
- 1:56-2:44. the kick lands with the note it kept stopping on, and then the
  next note, which is new, and the chord is brighter than it has been. The
  tune now fits the bar. A little later the bass moves somewhere it has
  never been. Then it just runs.
- 2:44-3:16. The ticking floats up and thins out. The voice from the first
  minute is close now and plays the tune at half speed, all five notes. The
  kick softens back into the thud.
- 3:16-3:40. The thud, a wide chord, the tune once in ticks, and the high
  distant note from the beginning in the place where the tune's last note
  goes. Then the room empties.

Checked against this read-through: `current` bars 9-16 and `turn` bars 11-16
are the two deliberate plateaus; every other stretch has an entrance, a
departure or a process reaching a stage. Nothing was cut.
