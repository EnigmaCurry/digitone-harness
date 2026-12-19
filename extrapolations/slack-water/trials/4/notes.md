# Trial 4: notes

Nothing here was heard. "Measured" is what a recording showed; "by design"
is what the score is meant to do.

## What the seed is

A sparse, single-line melody from G4 to E6: a 1:1 FM tone with a soft
attack, full reverb send at first, later delay. 64 notes in 110 bars, never
two struck together. It is a melody and a signal, not a bass, pulse or
texture. The low band and everything above 2 kHz are empty until bar 81,
where its FM depth makes it measure bright (high band about -1 against -20
earlier).

Form, by bar:

| bars | what the seed does |
|---|---|
| 1-6 | silent |
| 7-12 | two calls on E6, 12 steps long, at step 12 of bars 7 and 11 |
| 13-27 | silent |
| 28-48 | a falling motif assembles: D (28, 31), D C (34), C (36), D C A (39), D C A G (41-42, and stretched in 43-45). Its spacing is 4, 6, 6 steps |
| 48-58 | one D held 36 steps while its volume drops to 40 and returns; a lone A (bar 54); silence 56-62. `pattern_volume` rises 50-58 |
| 63-76 | the motif turned upwards, entering on step 10: G, A, C / G A C D / G A C D E (74-75) |
| 77-82 | Bb for the first time: G Bb A on steps 4, 10, 16 (77-78); silence 79-82 |
| 83-90 | G Bb A D E on steps 0 6 12 16 24, every two bars: highest velocities, most FM, panned furthest right |
| 91-99 | D C A G at half speed (91-94), G Bb A D E at half speed (95-99), velocities 40-60 |
| 100-110 | the E6 call once more (bar 103, step 12), then silence |

Three things run through it:

- **A four-bar clock on step 12.** The calls fall at step 12 of bars 7, 11
  and 103, all on the same four-bar grid, and the D that ends the silence
  comes at step 12 of bar 28.
- **Threes.** The delay is 3 steps (`delay_time` 23), and the motifs are
  spaced in 6s (0 6 12; 4 6 6).
- **One motif both ways.** D C A G falling, then G A C D E rising, then both
  slowed.

Slow changes in its sound: at bar 29 delay comes in and reverb drops; at 59
it moves right and gets brighter; 82-90 is its brightest and driest; from
99 it returns to how it began.

## Harmony

Taken from the seed: pitch classes G A C D E (88% of its notes), with Bb
only from bar 77. I chose **G as the centre**: the falling motif ends on G
and holds it (bars 42, 45), both rising figures start from G, and G Bb A
reads as a minor third over G. That makes it G pentatonic without a third
until bar 77, G dorian after. D would also have been defensible (it is the
commonest note). I used no F and no B; neither is in the seed, and my
tracks avoid any third of G until the seed has played Bb.

## What I wrote

**Track 1, bass: the seed's harmony.** A1 to G2, a sine with a little FM,
dry and centred.
- 13-28: enters in the seed's silence. Four-bar notes G G D C, each with a
  half-bar pickup.
- 29-48: G G C, then D under the two full statements (41-44), arriving on G
  with the seed's long G in bar 45.
- 49-58: leaves G and climbs A C D E, the rising motif ahead of the seed
  and far slower; volume back for the seed's fading D.
- 59-76: a pulse on steps 0 6 12 (the seed's spacing), root and fifth, in
  four-bar phrases whose last bar turns to the next root: G G C A, D.
- 77-82: a held G under the Bb; the pulse returns on C and D under the
  seed's silence.
- 83-90: G C G D, two bars each, one more note in the pulse.
- 91-108: long notes G, C, D, and G for the last call.
- Slow change: `a_level` 8 to 32 by bar 83 and back to 6.

**Track 2, hats: the seed's rhythm.** `patches.HAT` at C6, slightly left.
- 15-27: one hat at step 12 every four bars (15 19 23 27), continuing the
  calls' clock through the silence, with a long echo trail.
- 29-48: a hat on 12 every bar, then 6, then 9, then the whole three-step
  chain 0 3 6 9 12. Bar 48 leaves step 12 to the seed's D.
- 49-58: step 12 alone again; two bars gathering into 59.
- 59-76: 0 3 6 9 12 and 14. Step 10, where the seed's rising motif enters,
  is kept empty. Every fourth bar ends differently, every eighth has an
  open hat.
- 77-82: thinned under the Bb, rebuilt through the silence.
- 83-90: plus the offbeats 2 and 10; an open hat every second bar.
- 91-98: thins in the reverse order. Single hats at 99 and 107; 103 is left
  to the seed's call.
- Slow change: `filter_base` 90 to 68 (fuller) by bar 83, delay send high
  when sparse and low when dense, pan drifting left.

**Track 3, pad: the seed's melody.** Two voices, D3 to E4, slow attack,
chorus and reverb.
- The upper voice is the seed's line at one note per four bars: D then E
  after the calls (1-16); D C A G (29-48); G A C D E (59-76); D to E again
  after the last call (99-108).
- The lower voice moves six steps after the upper, in fifths, fourths and
  sevenths. In 79-80 it takes Bb under the upper E (a tritone, over the
  bass's C) and resolves inwards to A and D; in 87-88 it is the third of G.
- Slow change: `filter_freq` 100 to 124 and `a_level` 34 to 46 by bar 83,
  back by the end; volume 8 lower in 83-90 to leave the seed room.

Each track plays where the seed is silent, so a duo of any one with the
seed has no dead stretch after bar 15, except that the bass and hats leave
bars 1-12 to the seed's calls.

## What the measurements showed

Thirteen previews, seven of them spent on the pad's level. With all four
tracks:

| bars | rms | peak | seed's band (mid) | seed alone, mid |
|---|---|---|---|---|
| 13-20 | -26.8 | -18.0 | 7.3 | silent |
| 57-64 | about -25 | -14.6 | 6.5 to 10.9 | -2.3 (61-64) |
| 83-90 | -24.1 | -13.8 | 10.0 to 11.2 | 7.1 to 7.6 |
| 99-110 | -27.4 | -16.7 | 1.8 to 11.9 (99-108) | 7.3 (101-104) |

- Peak with everything playing: -13.2 dBFS (bars 81-92). No flat-topped
  samples. The "clicks" reported are hat onsets.
- Voices: 7 of 8 at most, by the build's estimate.
- In 83-90 the seed's band measures about 3 dB above the seed alone.
- Bass with the seed, 41-46 (before I lowered its volume and FM depth):
  low +15, mid +10 against the seed's 7.4. Not measured again as a duo
  after the change.
- Hats with the seed, 41-46: air -9, high -14, peak -20. Their volume was
  then lowered from 84 to 78.
- Pad alone, 29-42: -31 to -34 dBFS per bar, even to within 1.5 dB across
  its pitches; nothing above 2 kHz. Volume was then lowered from 70 to 60.

Things found on the way:

- The pad at `filter_freq` 46-52 measured -44 dBFS; with the filter at 76
  or more it was 30 dB louder. The filter is now kept at 100 or above, so
  its automation may change very little. That was not measured.
- The pad sound is louder at lower pitches (G3 about 7 dB over D4 at equal
  velocity). Velocity is scaled by pitch to take that back.
- A preview that starts mid-note does not restart held notes, so bars 55-56
  measured near silence although the bass and pad hold through them. Those
  two bars with everything sounding were not measured.

## What I am unsure of

- **Whether the bass is too loud for the seed.** It measures about 8 dB
  above the seed in rms. That is in a different band, but only a listener
  can say whether the seed still leads.
- **The mid band does not separate the pad from the seed.** The pad sits at
  150-330 Hz and the seed from 390 Hz up, and both count as "mid". The 3 dB
  figure may overstate or understate how much the pad covers it.
- **The pad may be too plain.** It measured as almost pure tones. Its filter
  and FM automation may be inaudible.
- **The hats are unheard**, and so is the open hat (a decay change for one
  note). The patch has only ever been measured.
- **The tritone in bars 79-80** (pad Bb under E) is the one deliberate
  dissonance. It may be wrong beside stems from other trials.
- **G as the centre.** A trial that chose D will share the scale but not
  the bass notes; my bass under their tracks may pull the harmony.
- The pad's three-step gap before each new note is covered only by reverb.
  Whether that reads as breathing or as a hole needs ears.
