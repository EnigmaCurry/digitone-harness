# Trial 1: three tracks written to track 1

Nothing here was heard. "Measured" means a preview recording showed it; "by
design" means the score is meant to do it.

## What the seed is

A kick drum, and at the same time the bass line. Its sound is a sine with a
fast downward pitch sweep, a little FM knock and drive; its notes are G1
(87% of them) with F1, Bb1 and C2 as passing colours. It never plays more
than one note at a time and uses up to 2 voices.

Rhythm: the anchor is step 0 and step 10 of every bar. Step 10 is where
all of its pitch changes happen (C also at step 14).

Form, in bars:

| bars | what the kick does |
|---|---|
| 1-12 | two soft hits a bar (steps 0, 10), velocity rising. Step 10 drops to F in 7-8 and 11-12 |
| 13-16 | a third hit (step 8). From here to bar 21 its sound hardens: drive 20 to 70, shorter decay, the pitch sweep comes in |
| 17-28 | four on the floor plus step 10. Step 10 is F in the last bar of each 4-bar phrase (20, 24, 28) |
| 29-44 | a 4-bar cycle at step 10: G, Bb, F, F. Four times |
| 45-48 | thins: F at step 10 in 45-47, three hits in 47, one in 48 |
| 49-58 | silent. The effects change here: longer reverb, and the pattern volume rises from bar 50 to 58 |
| 59-66 | back at its loudest velocity, G only |
| 67-74 | loudest passage (measured: -16 dBFS rms, peak -7.0). Step 10 and 14 are C in 67-68 and 71-72; drive 90 |
| 75-82 | the same, with the hits on steps 4 and 12 getting quieter |
| 83-90 | hits at 0, 8, 10 only (C in 83-84, 87-88) |
| 91-104 | two hits a bar as at the start (C in 91-92, 95-98), fading; bar 94 a single hit |
| 105 | one last hit. 106-110 silent |

Measured bands of the seed alone: nearly all its energy is below 150 Hz
(low band 17 to 25), with a mid band 12 to 20 dB lower, and almost nothing
above 2 kHz. The delay is 3 steps (a dotted eighth).

Harmony: a root, G, with b7 (F), b3 (Bb) and 4 (C). That is G minor
pentatonic without its fifth. It never says whether the sixth is E or Eb.

## What I decided

Because the kick already is the bass line, I wrote no sub bass. The low band
stays the kick's. Each track answers the kick's step-10 pitch in its own
way, since that is the one thing in the seed that a listener could follow
as a line:

- **Harmony chosen:** G minor without a sixth: G A Bb C D F. D and A are
  mine (the fifth, and the third of the F chord); everything else is the
  seed's. I left out E and Eb so that the stems fit trials that chose either.
- Three registers: bass F2-G3 (87-196 Hz fundamentals), chords G3-Bb4, hat
  above 8 kHz.
- Three rhythms: bass on the off-beat eighths (2, 6, 14), chords on the
  16th after the kick (3, 11), hat every 3 steps.

### Track 2, "undertow": tenor bass

- 1-4 silent. 5-12: one G2 per bar at step 4, between the kick's hits;
  every second bar an answer at step 14 (D3, or F2 after the kick's F).
- 13-16: moves to off-beat eighths as the kick gains a hit.
- 17-28: three 4-bar phrases on steps 2, 6, 14; bar 4 of each ends on F2
  after the kick's F. The second bar's last note differs each time (D, Bb, D).
- 29-44: follows the kick's cycle G, Bb, F, F at step 14 (Bb already at
  step 6). 37-44 add octave pops (G3 on steps 3 or 7).
- 45-48: thins with the kick to one long G.
- 49-58 (kick silent): long notes, two bars each: G2, F2, Bb2, C3, D3. These
  are the kick's own pitches in the order it uses them (C before the kick
  has played it), then D to lead back. A little reverb here only.
- 59-66: full groove with pops; bar 66 ends on C3 at step 15, one bar before
  the kick's first C.
- 67-82: in C bars, C3 at step 6 and again one 16th after the kick's C
  pickup. 75-82 drop the pops.
- 83-90: the kick has left steps 4 and 12; the bass plays there, longer notes.
- 91-105: as the intro, fading; a last long G2 after the kick's last hit.
- Slow change: filter 50 to 68 by bar 45, opening to 76 through the
  silence, 74 at 67-74, down to 48 at the end; FM amount 40 to 54 and back.

### Track 3, "silt": chord stabs

- Voicings: Gm (G3 Bb3 D4), Gm7 (Bb3 D4 F4), Gsus (G3 C4 D4), F (A3 C4 F4),
  Bb (D4 F4 Bb4), C (C4 F4 G4), Dm (D4 F4 A4, break only).
- 1-2 silent. 3-12: one stab every two bars at step 11. 13-16: every bar.
- 17-28: stab at step 3 every bar, and at step 11 every second bar.
- 29-44: step 3 every bar; step 11 in bars 2-4 of the cycle carries the
  kick's colour (Bb, F, F). 37-44 add a stab at step 7 in bars 1 and 3.
- 45-47 thin; 48 empty. During bar 48 the envelope changes from a pluck to
  a slow swell, with no note sounding.
- 49-58: held chords, two bars each: Gm, F, Bb, C, Dm, with the filter
  opening (56 to 84) and rising velocity. Envelope back to a pluck in the
  last step and a half of bar 58.
- 59-66: steps 3 and 11 in every bar. 67-74: Gsus and C in the C bars; a
  third stab in 69 and 73. 75-82: one stab a bar. 83-90: one at step 3.
- 91-103: every two bars at step 11. 105: one stab after the last kick.
- Slow change: filter opens 52 to 72 by bar 45, 80 at 67-74, 54 at the end;
  delay send 70 in the full passages, rising to 110 as the stabs get rare.

### Track 4, "spray": hat

- `patches.HAT` at C6, volume and decay raised after measuring.
- Every 3 steps against the kick's 4, restarted every 4 bars at step 2.
  Velocity depends on where a hit lands: loudest on off-beat eighths,
  softest on the kick's beats, and some of those are left out (seeded).
- 1-12 silent. 13-16 every 6 steps. 17-44 full, with an open hat at step 14
  of bars 32, 36, 40, 44. 45-48 thin.
- 49-52 silent with the kick. 53-58 alone: every 6 steps, then 3, then
  every step in bar 58 as a crescendo into the return.
- 59-82 full; open hats in 62, 66, every second bar in 67-74, then 78, 82.
  67-74 add soft extra 16ths.
- 83-90 every 6 steps, 91-98 every 12, 99-104 every 24, then out.
- Slow change: the patch's inner highpass (`filter_base`) 100 down to 82 at
  67-74 and back to 98; more reverb where it is sparse.

## What the measurements showed

Eleven previews, all kept in `previews/`.

- Each track alone, bars 67-70: bass peak -18.3 dBFS (then raised: volume
  92 to 112); chords peak -14.2, energy in the mid band, almost none above
  2 kHz; hat peak -21.5 at volume 84 (then raised to 120, decay 14 to 17).
- All four, bars 67-74 (the loudest): peak -5.4 dBFS, rms -15.6. Low band
  24.9 against 24.8 for the seed alone; mid band 17.3 against about 15 for
  the seed in the same kind of preview. No flat-topped samples.
- Duos with the seed, bars 67-70: with the bass, low +0.4 dB and mid +1.3 dB
  over the seed's own; with the chords, mid +2 dB; with the hat, nothing
  changes below 2 kHz. Peaks -6.0 to -6.3.
- Bars 45-60: the silence measures -27 dBFS rms at bar 49 rising to -22 at
  57-58; the return at 59 is -16.6.
- Bars 3-16 and 97-110: low band within 1 dB of the seed alone. After bar
  105 the level falls to -54 dBFS in bar 106 and silence by 108 (measured
  with the last chord at velocity 56; it is now 84, not measured again).
- Every preview with the hat lists "clicks". Their positions are the hat's
  own hits (every 3 steps), which the check counts as hard onsets. No click
  was listed in the bass or chord previews, alone or with the seed. I could
  not check whether a click at another position hides in the truncated
  lists of the full previews.
- The band columns are not reliable for the hat: bars in which no hit falls
  near the start of the bar measured 40 dB lower in every band at the same
  rms. I went by rms and peak for it.
- Voices: 6 of 8 at most by the build's estimate.

## What only a listener can settle

- Whether the hat is at the right level, and whether it is a hat at all:
  it is the unheard patch from `patches.py`, set by peak level only.
- Whether 3-against-4 hats read as a groove or as a mistake, especially
  alone with the kick, and whether restarting every 4 bars is audible as a
  hiccup (the gap before the restart is 4 steps, not 3).
- Whether the bass an octave above a tuned kick is clear or muddy. The
  measurements say it adds little below 150 Hz, not that the two are
  distinct to the ear.
- The chords are dull by measurement (nothing above 2 kHz). That was meant,
  but they may be too soft-edged to work as stabs.
- The change of the chord envelope in bar 48 and at the end of bar 58 was
  not flagged by the checks; whether it is inaudible I cannot say.
- A against the kick's Bb: the F chord (with A) and the kick's Bb never
  fall in the same bar, but the delay may carry one into the other in 30-31.
- This session was not permitted to run Python of its own, so I could not
  look at a recording step by step: everything above rests on the per-bar
  tables alone.
