# Slack Water

Ambient techno for the Digitone. 120 bpm, 4/4, 106 bars plus 4 bars of tail:
3 minutes 40 seconds.

Everything here is a plan, written before any sound was made or measured.
Where it says what something "is" or "does", read "by design". The palette
stage must test the sounds this plan depends on (see "Risks" at the end) and
correct this file where the instrument disagrees.

## The place

A tidal sluice at night: a concrete chamber with machinery in it, where an
estuary is let in and out of a harbour. The piece begins inside the chamber
(close, dry, narrow, mechanical) and ends outside on open water (wide, long
reverb, almost nothing moving). In between the tide runs, slows, stops for a
moment and turns. "Slack water" is the name for that moment when the current
stands still between two tides.

## The journey

1. Inside. A slow thud, dry ticking from the machinery, one held tone.
   Something high and far away sounds a note that does not fit.
2. The current starts. The thud becomes a kick, the ticking becomes a
   pattern that keeps slipping against the bar.
3. The current is strong and full of small whirlpools. Somewhere in here the
   listener notices the ticking has a tune: it had one all along.
4. Slack water. The kick stops. The tune is alone, at half speed, and one
   note short.
5. The tide turns. The kick comes back under the missing note, the harmony
   brightens by one semitone, and everything that was slipping locks to the
   bar.
6. Out into open water. The space widens, the percussion climbs out of
   reach, the far-away voice from the start is now close and carries the
   whole tune.
7. The estuary. The opening thud, and the same far-away note as in the first
   minute. Now it fits.

## The central idea, and what the listener remembers

A five-note motif of which only four notes are heard for the first half of
the piece, played by the "hi-hats". The fifth note is the note the harmony
has been contradicting since bar 7. When it finally sounds, the pattern that
carries it stops slipping against the bar, and the chord underneath changes
by a semitone to welcome it.

What the listener should remember: the 3+3+2 tick of the motif, and the
moment the tune got its last note.

## Beginning against end

| | Beginning | End |
|---|---|---|
| Space | centre, dry, lowpassed | wide, long reverb |
| Track 2 | noise ticks, no audible pitch | tuned, then high shimmer |
| Motif | four notes, slipping (12 steps against 16) | five notes, locked (16 steps) |
| Sixth degree | Eb in the pad; a lone E against it is a false relation | E everywhere; the same lone E is consonant |
| Track 1 | soft sub thud | the same thud (it has been a kick in between) |
| Track 4 | far away, one note | close, the whole motif |

## The most important moment

Bar 1 of `turn` (bar 59, 1:56). It is earned by three things that have been
withheld until then:

- the motif's fifth note, E, never sounded by tracks 2 or 3 before;
- the kick, absent for the 10 bars of `slack`;
- alignment: the motif's cell has been 12 steps long against a 16-step bar
  since bar 13.

The last half-speed statement of the motif in `slack` runs over the section
boundary: its fourth note, D, lands on the downbeat of `turn` together with
the returning kick, and the E follows on beat 3. Eight bars later the bass
moves to C for the first time, which confirms the new harmony (second
arrival, smaller, at bar 67).

## Vocabulary

**Tempo and meter.** 120 bpm, 4/4, steps are 16ths. One bar is 2 seconds.

**Tonal centre and harmony.** G. The scale is G Dorian (G A Bb C D E F), but
the sixth degree is contested: the first half uses Eb (the Aeolian sixth,
dark) and avoids E; the second half uses E (the Dorian sixth, bright) and
never Eb. The pad never plays the third (Bb), so it is neither major nor
minor on its own; the Bb comes only from the motif and the bass.

Pad voicings, three voices, two of which never move:

| Name | Notes | Used |
|---|---|---|
| P1 "still" | D4 G4 A4 | whole piece |
| P2 "dark" | Eb4 G4 A4 | first half (through `eddies`) |
| P0 "hollow" | G4 A4 (two voices) | `slack` |
| P3 "bright" | E4 G4 A4 | from `turn` |
| P4 "fifths" | G3 D4 A4 E5 (four voices) | `estuary` only |

G4 and A4 are held across chord changes and not restruck. Only the lowest
voice moves: D to Eb and back (a semitone, the "breath") in the first half,
D to E (a whole tone) in the second. The same gesture, one semitone
brighter, is the resolution. P4 is the motif without its Bb, stacked in
fifths.

Bass notes under them: G under P1; F under P2 (together: F9 without a
fifth); Bb as a passing colour under P1 in `eddies`; C under P3 from bar 67
(together: C6).

**Main motif, "tide".** G4, Bb4, A4, D5, (E5). Up a minor third, down a
step, up a fourth, up a step. Onsets at steps 0, 3, 6, 8, 12 of a 16-step
cell (3+3+2+4+4). The four-note form drops the E and the last four steps: a
12-step cell with onsets 0, 3, 6, 8.

**Answering phrase, "ebb".** D5, C5, A4, G4, falling, in long notes (4 to 8
steps each), always on track 4. It is the motif's upper notes handed back
down, and it avoids the sixth degree as well.

**Bass movement, "heartbeat".** Two onsets per bar, steps 0 and 10. Step 0
is always G. Step 10 names the harmony: G, F, Bb, later C. When track 1
becomes a kick the four beats are added around it and step 10 stays as the
syncopation, so the opening thud is still inside the groove at the peak.

**Rhythmic figure.** The 3+3+2 opening of the motif. It appears as ticks, as
melody, at half speed, and as echoes (see next).

**Spatial gesture.** The delay is 3 steps long (`delay_time` 23), the same
as the motif's first two gaps. A note played at step 0 has echoes at 3 and
6: a single note on track 4 answers itself in the motif's rhythm. Track 4
uses this from `eddies` on: it plays one note where the motif has three
onsets and the delay supplies the rest.

**Timbral gesture, "swell".** The pad's FM depth (`a_level`) opens and
closes over two bars, like an intake of breath, always while the lowest pad
voice is on the upper note of its breath (Eb, later E).

**The lone E.** E6 on track 4, long, quiet, mostly reverb. Twice in `sluice`
against P2 (false relation with Eb4), once in `estuary` over P4.

## The four tracks

Planned maximum of 7 voices; each section's plan gives its own budget.

| Track | Starts as | Becomes | Voices |
|---|---|---|---|
| 1 | Sub thud: `patches.KICK` with the pitch drop turned off (`lfo1_depth` 64) and a longer decay | Kick with a sub tail (`lfo1_depth` up to about 76, drive up) in `current`; back to the thud in `open` | 1 (2 where step 10 overlaps a beat) |
| 2 | Dry noise ticks played at the motif's pitches, G4 to E5 (the noise output of a two-output sound) | Tuned FM mallet (`mix` crossfades from the noise output to the tuned one, filter base down, decay longer) by the end of `eddies`; up an octave as shimmer in `open` | 1, at most 2 |
| 3 | Pad: slow attack, dark, centre | The same pad, brighter and wider; release shortened where voices are needed | 2 to 3 (4 in `estuary`) |
| 4 | A far voice: soft, high, mostly reverb, heard for two notes | Mid-distance answers with delay in `eddies`; the close, principal voice in `open` | 1, at most 2 |

What the piece does without: there are no hi-hats as a separate layer (the
ticks are the melody), no separate bass line (the kick's tail and its step
10 note are the bass), and no chords thicker than three notes until the
last 8 bars.

## Space and dynamics

- Delay: 3 steps (`delay_time` 23), feedback low at first (about 30) and
  never above 54. Track 2 and track 4 send to it; tracks 1 and 3 do not.
- Reverb: short and dark at the start, long and open at the end.
- Stereo: everything at centre until `eddies`; widest in `open`.
- Dynamic shape: quiet (2), building (4, 6), a drop reached through a four-bar dissolve (2), peak (8),
  a long descent (6), near-silence (1). The peak is in the second half and
  the loudest passage is `turn` bars 9 to 16. Everything before `turn` is
  ridden 1.6 dB under the full level and `slack` brings it back (final
  review; see the last table of `arrangement.md`). The busiest bars
  peak between -8 and -5 dBFS and nothing goes above -5 (see "Level" in
  `instruments.md`).

## Long processes

**A. The ticks become the tune** (track 2, `sluice` to `open`). Track 2
plays the motif's pitches from its first note, but as noise. Its sound is
moved slowly from noise to tuned. The reveal is meant to have no moment:
the automation is one continuous line from `current` bar 1 to `eddies` bar
16, with no steps.

**B. The sixth** (harmony, whole piece). E against Eb in `sluice`; Eb in the
pad through `eddies`; neither in `slack`; E arrives in `turn`; only E from
there; the lone E returns in `estuary` and is consonant.

**C. Twelve against sixteen** (track 2, `current` to `turn`). The 12-step
cell starts on the downbeat of `current` bar 1 and runs without a reset for
36 bars, meeting the bar line every third bar. `current` is 16 bars (256
steps), so `eddies` begins 4 steps into a cell; `eddies` is 20 bars (320
steps), and 576 steps is exactly 48 cells, so the cell is back on the
downbeat at `slack` bar 1. In `slack` it runs at half speed (24 steps). In
`turn` it gains its fifth note, becomes 16 steps and stays locked.

**D. The room opens** (effects and pans, whole piece). Reverb decay and mix,
delay feedback and width, the pad's chorus send, the pans of tracks 2 and 4,
and the lowpass filters of pad and reverb all move from narrow, dry, dark to
wide, wet, open, one step per section, with a brief step back in `slack`
(the reverb stays, the width closes to centre) so that `turn` can open
again.

**E. The far voice comes near** (track 4, whole piece). Two notes in
`sluice`; silent in `current` but for one far D5 on its last beat; fragments with echoes in `eddies`; one held
note in `slack`; counter-melody in `turn`; the complete motif at half speed
in `open`; the lone E again in `estuary`. Its reverb send falls and its
level and brightness rise as it approaches.

## Risks, as tested in the palette stage (2026-12-19)

All "measured" statements are from recordings of this Digitone; details in
`instruments.md`.

- **Process A works, by another route.** `patches.HAT` moved by `feedback`
  and operator levels did not: measured, the tick was 26 dB quieter at the
  noise end than at the tone end and the pitch appeared in one jump (share
  of energy at the note's pitch 0.12 at 80% of the way, 0.49 at 90%). The
  first fallback is used instead: track 2 has a noise output and a tuned
  output that do not affect each other (algorithm value 1), and `mix`
  crossfades them. Measured along the path: pitch share 0, 0.14, 0.50, 0.75,
  0.85, 0.89, 0.89 at seven equal steps, peak level within 3 dB from end to
  end. `common.tick_line` writes it in the piece, as one curve over the
  32 bars (`common.tick_process` is the straight version the audition uses).
- **Echoes are loud enough.** Measured with `delay_send` 70: the first echo
  1.8 dB below the note, the second 7.8 dB below. The spatial gesture works
  as planned; nothing needs to be played as ghost notes.
- **Track 1 is thud and kick.** `lfo1_depth` 64 gives a plain sub (measured
  50 Hz at G1), 76 the kick. The step 10 notes keep their pitch in both
  states (measured F1 44 Hz, Bb1 59 Hz, C2 64 Hz).
- **The swell is `a_level`, not `b_level`.** On the first pad draft `b_level`
  passed through a point where the chord nearly vanished (25 dB down).
  `a_level` from 45 to 85 brightens it without that.
- **Level.** The target is for the busiest bars to peak between -8 and -5
  dBFS (set by the listener after the first palette attempt). The audition's
  busiest bars measured -7.4 to -6.3 dBFS. The first attempt was mixed at
  -13.5 dBFS to get round a fault in the analyzer's clipping check, which
  has since been fixed. See `instruments.md`, "Level".
- P4 with four pad voices: the audition's ending uses 4 + 1 + 2 + 1 and the
  build estimates 8 of 8 at most over the whole audition. In `estuary`,
  release everything from `open` before P4 is struck.
