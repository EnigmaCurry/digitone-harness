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
- Track 2: dry noise ticks at centre. From bar 1.
- Track 3: pad, dark, slow attack. From bar 3.
- Track 4: the lone E6, twice.
- Voices: at most 1 + 1 + 3 + 1 = 6.

**Harmony and rhythm.** Bass step 10 is G except under P2, where it is F.
Pad: P1 from bar 3 to 6, P2 bars 7-8, P1 bars 9-10, P2 bars 11-12. G4 and A4
are struck once at bar 3 and held to the end of the section and beyond; only
the D/Eb voice is restruck.

Ticks are bar-aligned here (16-step bar, onsets chosen from 0, 3, 6, 8),
played at the motif's pitches G4, Bb4, A4, D5 although no pitch should be
audible yet. They accumulate: bars 1-2 onset 0 only; bars 3-4 onsets 0 and 6;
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
filter opens a little from bar 3 to 12; track 1 level rises slightly.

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
- Track 1: thud turning into kick. `lfo1_depth` ramps from 64 to about 76
  over bars 1-8, drive rises. Bars 1-4: steps 0, 8, 10. From bar 5: steps 0,
  4, 8, 12 plus step 10 (quieter).
- Track 2: the four-note motif as a 12-step cell (onsets 0, 3, 6, 8; pitches
  G4, Bb4, A4, D5), starting at bar 1 step 0 and never reset.
- Track 3: pad.
- Track 4: silent for the whole section (it is missed on purpose).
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
a suspicion. To keep it one line, this section ramps to the one-third
values exactly at its last step and `eddies` continues from there with the
same slope. Pad filter opens a little more. Reverb mix up slightly.

**Inherits.** Pad G4 and A4 still held from `sluice` (restrike them only if
the voice check or the held-note check requires it, and then at a P2 bar,
quietly). All automated parameters from where `sluice` left them.

**Hands over.** At the boundary the cell is 4 steps into a statement (256
mod 12 = 4): `eddies` must continue it, not restart it. The last bar (16) is
a P2 bar with F in the bass; `eddies` bar 1 returns to P1 and G. Nothing
drops out at the boundary. The only announcement is in bar 16: the kick
omits beat 4, leaving a hole that track 4's first entry will later fill.

**Processes.** A: 0% to about 33%. B: Eb one bar in four. C: running since
bar 1, 21.3 cells in this section. D: slightly wetter, still centre.
E: absent.

---

## 3. eddies (20 bars, song bars 29-48)

**Tracks.**
- Track 1: kick, full pattern, until bar 18. Bar 19: beats 1 and 3 and step
  10. Bar 20: step 0 only.
- Track 2: 12-step cell continues from phase 4. A 20-step (5-beat) accent
  cycle is laid over its velocities from bar 1 step 0: 16 accent cycles fit
  the section exactly. Track 2 starts to move off centre.
- Track 3: pad, with the dark chord growing.
- Track 4: enters in bar 3 with single notes of "ebb", each answered by its
  own echoes at 3 and 6 steps (the spatial gesture).
- Voices: at most 2 + 2 + 3 + 1 = 8 on paper; keep it to 7 by ending track 4
  notes before pad restrikes and keeping track 2's release short.

**Harmony and rhythm.** Four-bar cycle, now half dark: P1, P1, P2, P2, four
times (bars 1-16). Bass step 10: G, Bb, F, F. Bars 17-20 are an extension:
P2 held for all four bars, the longest Eb in the piece, with the largest
swell so far.

Three cycles run at once: 12 steps (motif), 16 steps (kick), 20 steps
(accents). The cell meets the bar line at bars 3, 6, 9, 12, 15, 18. The
kick is the anchor and does not vary before bar 19.

Track 4: bar 3 D5 alone (placed on the downbeat where cell and bar meet, in
the hole the kick left in `current` bar 16). Around bars 6-8: D5, C5. Bars
11-12: D5, C5, A4. Bars 13-16: the whole "ebb", D5 C5 A4 G4, in long notes.
Bar 20: D5 again, long, held across the boundary into `slack`.

**Motifs.** Motif on track 2 (rhythmic displacement by the 12/16 slip,
changing accents by the 20-step cycle). "Ebb" introduced by fragments,
growing from one note to four. Echoes completing a rhythm. Bass Bb for the
first time (the only place the bass has the minor third).

**Sound.** Process A continues on the same lines and completes at bar 16:
track 2 is a tuned mallet from there. Track 2 pan drifts a little left,
track 4 a little right (automation, not LFO). Delay feedback rises to about
45. Pad filter and FM depth rise through bars 1-16; in bars 17-20 the pad
swells and track 2's delay send rises so that the tune trails echoes as the
kick falls away.

**Inherits.** Cell phase 4. P2/F in the last bar of `current`. Process A
values at one third.

**Hands over.** Bars 17-20 are the transition and belong to this section:
the kick thins (see above), the tune is exposed for the first time. The
cell completes its 48th statement on the last step of bar 20, so `slack`
bar 1 starts a statement on the downbeat. Track 4's D5 and the pad's G4 and
A4 ring into `slack`; the pad's Eb4 is released at the end of bar 20 and is
never played again. End all track 1 gestures by the last step: `slack`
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
- Track 4: the D5 held from `eddies` (bars 1-2), then one quiet A4 around
  bars 6-7. Otherwise silent.
- Voices: at most 2 + 2 + 1 = 5.

**Harmony and rhythm.** Harmony is suspended: G and A only in the pad, the
bass implied by memory. No pulse except the motif's own 3+3+2 at half speed.
The six statements should not be identical: suggested, statement 3 leaves
out its D (the rise is refused), statement 5 is played an octave lower
(G3, Bb3, A3, D4), statement 6 is quieter. Every statement stops on D or
before it. The gap after each D (8 steps) is where the E would go.

Bar 10: the pad is released on beat 1 (its release rings). The seventh
statement plays G4 at step 0, Bb4 at step 6, A4 at step 12. Its D5 falls on
step 16, which is `turn` bar 1 step 0: write that note in `turn`, not here.
Beat 4 of bar 10 is the emptiest moment of the piece: one A4 and reverb.

**Motifs.** Motif in augmentation, exposed, on a now clearly tuned track 2.
Fragmentation (statement 3), octave displacement (statement 5). The withheld
note.

**Sound.** Reverb becomes the foreground: reverb mix and decay rise in bars
1-4, track 2's reverb send rises. Width closes: track 2 and track 4 pans
return to centre by bar 8, so that `turn` can open again. Delay feedback
rises to about 50 through bar 8 and falls back to about 35 during bars 9-10
so the downbeat of `turn` is clean. Track 2's decay is at its longest here.
Pad filter closes a little (it will open at `turn`).

Track 1 is silent, so its sound can be prepared: nothing needs changing
(`lfo1_depth` is still at kick depth), but if `turn` wants more drive or a
longer decay, set it here, during silence, where a step cannot be heard.

**Inherits.** Cell at phase 0. Track 4's D5 and the pad's G4 and A4, still
sounding. The kick has just played its last note at `eddies` bar 20 step 0.

**Hands over.** The unfinished seventh statement is the hand-over. End
every effects gesture by the last step of bar 10. Pad is released, so
`turn` can strike a full chord.

**Processes.** A: complete; the tune is heard plainly. B: neither Eb nor E.
C: half speed, on the bar line every three bars (bars 1, 4, 7, 10).
D: deep but narrow. E: one held note and one quiet answer.

---

## 5. turn (24 bars, song bars 59-82)

**Tracks.**
- Track 1: kick at its strongest from bar 1 step 0: steps 0, 4, 8, 12 plus
  step 10.
- Track 2: bar 1: D5 at step 0 (finishing the statement begun in `slack`),
  E5 at step 8, long, the first E. From bar 2: the complete five-note motif
  as a 16-step cell (onsets 0, 3, 6, 8, 12), locked to the bar.
- Track 3: P3 from bar 1 (slow attack, so it arrives under the E), then the
  breath, now D to E.
- Track 4: counter-melody from bar 5.
- Voices: 2 + 2 + 3 + 1 = 8 on paper. Hold it to 7: track 2's decay is
  shortened again from bar 2, the pad's release is short, and track 4 rests
  when the pad's moving voice is restruck.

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
  notes of P4), then begins to throw single notes up an octave (preparing
  `open`). The kick's pitch drop starts to shrink. Track 4 rests in bars
  21-23 and starts its half-speed motif as a pickup if needed in bar 24.

Track 4's counter-melody is "ebb" inverted so that it rises: G4, A4, C5,
D5, and at its last appearance (bars 13-16) on to E5. Long notes, one or
two per bar, placed in the gaps of the motif (steps 10 and 14 are free in
track 2's cell).

**Motifs.** The motif complete for the first time. Inversion of "ebb".
The breath a semitone wider. Bass movement to C. The largest swell, at
bars 9-10 and 13-14 (P3 bars).

**Sound.** At bar 1: pad filter opens over bars 1-4, pans spread again and
further than in `eddies`, pad chorus send rises, reverb mix falls back
somewhat from the `slack` level so the kick has room. Track 1 drive at its
highest in bars 9-16. Delay feedback about 40. From bar 17: `lfo1_depth` on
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
bar 1 continues all of these. There is no drop and no fill.

**Processes.** A: complete; begins to climb. B: E arrives (bar 1), is
adopted by the pad (bar 1), confirmed by the bass (bar 9). Eb is gone.
C: resolved; the cell is 16 steps from bar 2. D: widest so far. E: a true
second voice.

---

## 6. open (16 bars, song bars 83-98)

**Tracks.**
- Track 1: bars 1-8 kick on beats 1 and 3 plus step 10, losing its pitch
  drop. From bar 9 the heartbeat alone (steps 0 and 10) as a sub thud.
- Track 2: an octave up (G5 to E6), thinned to two or three notes of each
  16-step cell, quiet, with long echoes. Thins further; last notes about
  bar 13 (G5, A5).
- Track 3: pad, widest and brightest at bar 1, slowly darkening.
- Track 4: the principal voice. The complete motif at half speed (32 steps,
  onsets 0, 6, 12, 16, 24: G4, Bb4, A4, D5, E5), four statements in bars
  1-8. Bars 9-12: "ebb" in its original falling form, once, slowly. Bars
  13-16: the motif at quarter speed (onsets 0, 12, 24, 32, 48), so its E5
  falls on bar 16 step 0 and is held to the end of the section.
- Voices: at most 2 + 2 + 3 + 1 = 8 on paper in bars 1-8; track 2 notes are
  short and sparse, and the pad should hold, not restrike. Aim for 6.

**Harmony and rhythm.** Two-bar breath, continuing the alternation from
`turn`: P3 in bars 1-2, P1 in bars 3-4, and so on through bar 12 (bars 11-12
are P1); P3 held in bars 13-16. Bass step 10: G under P1, C under P3.
From bar 9 the kick is gone and the heartbeat's step 0 is G, step 10 is G
or C as before.

The four half-speed statements on track 4 vary: the second leaves the E to
the echoes of track 2, the third is complete with its E an octave higher
(E6, anticipating the lone E; drop this if it weakens `estuary`), the
fourth is complete and plain.

**Motifs.** Motif transferred to track 4, augmented twice. "Ebb" in its
original form, now over the bright chord (changed harmonic context: its C
is now the root of the bass's C). Octave displacement on track 2.

**Sound.** Widest space: pans furthest apart at bars 1-8, delay width away
from centre, delay feedback up to about 52, reverb decay and mix rising
through the section, pad chorus send highest. Track 4 is at its closest:
reverb send lowest, level and brightness highest at bars 1-8, then receding
a little. Track 1: `lfo1_depth` down to 64 by bar 8, drive down, decay
longer (thud). Track 2: delay and reverb sends up, level down. Pad filter
slowly closing from bar 9.

**Inherits.** Thinning motif, softening kick, P1 in the last two bars of
`turn` (so this section starts on P3), wide pans. The
`lfo1_depth` line from `turn`.

**Hands over.** By bar 16 only three things sound: the thud, the pad on P3,
track 4's long E5. The pad is released during bar 16 so that P4 (four
voices, G3 added below) can be struck at `estuary` bar 1. Let delay feedback
fall to about 40 by the end so the tail is not crowded.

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
- Track 3: P4 (G3, D4, A4, E5), struck once at bar 1, held to the end of
  bar 7, then released.
- Track 4: E5 from `open` ends in bar 1. The lone E6 at bar 5 step 12, long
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

**Sound.** Nothing moves quickly. Pad filter closes slowly over the eight
bars; reverb stays long. Track 2 at centre again for its one statement.
No delay feedback gesture: let the tail be plain.

**Inherits.** Thud, released pad, track 4's E5.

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
| T1 `drive` | low | rising | = | = | highest bars 9-16 | falling | low |
| T2 noise-to-tone (process A, `common.tick_process`) | noise | to 1/3 | to tone by bar 16 | tone | tone | tone | tone |
| T2 `amp_decay` | shortest | = | longer | longest | medium | short | medium |
| T2 `pan` | centre | centre | slightly left | to centre | left | further left | centre |
| T2 `delay_send` | low | low | rising | = | medium | high | low |
| T3 `filter_freq` | low, opening | opening | opening | a little closed | open | closing from bar 9 | closing |
| T3 `a_level` (swell, 45 to 85) | small swell | swells in P2 bars | larger | none | largest | gentle | none |
| T3 `chorus_send` | 0 | 0 | low | low | medium | highest | = |
| T4 `reverb_send` | highest | (silent) | high | high | medium | lowest | highest |
| T4 `pan` | centre | (silent) | slightly right | to centre | right | further right | centre |
| `delay_feedback` | about 30 | = | to 45 | to 50, then 35 | about 40 | to 52, then 40 | = |
| `reverb_decay`, `reverb_mix` | short, low | a little more | more | high | mix back a little | highest | = |
| `delay_width` | centre | = | = | = | off centre | furthest | = |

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
