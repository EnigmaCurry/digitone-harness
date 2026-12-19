# Trial 3: notes

Nothing here was heard. "Measured" means a recording showed it; "by design"
means the score is meant to do it.

## What the seed is

A slow pad on track 3, between G3 and E5, with no rhythm of its own: every
note but three starts on the first step of a bar, and notes last one to
twenty-seven bars. Measured alone, all its energy is in the 150 Hz to 2 kHz
band; nothing below 150 Hz and almost nothing above 2 kHz.

It has two layers. A dyad, G4+A4, is held almost throughout and struck only
five times. Under it one voice rocks between two notes a semitone or a tone
apart.

| bars | what the seed does |
|---|---|
| 1-2 | silence |
| 3-15 | G4+A4 enter with D4. The D leans to Eb4 in bars 7-8 and 11-12 and comes back. |
| 16-30 | Four-bar cycles: Eb for one bar (16, 20, 24, 28), D for three. G+A struck again at bar 16 and late in bar 30 (step 12). |
| 31-48 | Two bars Eb, two bars D, five times; then the Eb is held from 43 to 48. |
| 49-57 | Only G+A left. Its reverb send rises. |
| 58 | silence |
| 59-81 | The same rocking, but the Eb has become E4: two bars E, two bars D. Loudest and brightest here (measured about 2.5 dB above the first half; filter at its most open). |
| 82-97 | The same; G+A struck again late in bar 82. Chorus rises, filter closes from 91, volume falls; the E is held 95-97. |
| 98 | silence |
| 99-105 | One chord, G3 D4 A4 E5: a stack of fifths, with a long release. |
| 106-110 | its tail |

What moves in its sound: `a_level` swells and falls back once in every Eb or
E, peaking in the middle of it (in the second bar of each two-bar pair), and
the swells grow through 31-48 and again to bar 72. So the seed "breathes" on
its upper note. The filter opens slowly to bar 66 and closes at the end.

Harmony: D, G, A with Eb (first half) or E (second half). No third of any
chord, no F or F#, no C, no B or Bb. I read the first half as centred on D
with Eb as a flat second above it, and the second half as opening towards G:
the Eb lifts to E, and the last chord is fifths stacked on G.

## What I chose

Harmony: I use the seed's five pitch classes only (D, Eb, E, G, A), Eb
before bar 58 and E after, as the seed has them. I added no third and no
seventh, so the tracks do not decide major or minor for stems from other
trials. The one choice of my own is the bass roots, below.

The seed has no pulse, so all three tracks give it one, each in a different
band where the seed measured empty or nearly so.

### Track 1, "tide": pulsing sub bass

- Sound: a sine with a little FM (`a_level` 22 to 42 by automation), short
  release. Measured alone: low band dominant, about 27 dB above its mid
  band, nothing above 2 kHz.
- Rhythm: a 3+3+2 cell (steps 0, 6, 10), with an octave pickup on step 14
  before a change of harmony. It avoids beats 2 and 4 by design.
- Bars 9-15: one long D2 a bar. 17-30: the pulse on a D pedal; in each
  single Eb bar it stops pulsing and holds one long D, so the seed's swell
  has the bar to itself and the Eb rubs against the pedal.
- Bars 31-46: the bass now moves with the seed, Eb2 under Eb, D2 under D.
  It thins over 43-46 and is out for 47-58: the seed's hold and its silence
  are left without bass.
- Bars 59-96: A1 under the seed's E, G1 under its D, so that G D A (fifths)
  alternates with A E G. This is my reading, not the seed's: it makes G the
  home the last chord confirms. Five notes a bar in 59-90, thinning to 96.
- Bars 99-105: one G1 under the last chord, quieter, fading with it.

### Track 2, "ripple": plucked echo figure

- Sound: a pluck whose FM decays quickly, no sustain; delay send 60 to 100.
  Measured alone: mid band about 9 dB below the seed's, some energy to 8 kHz.
- Pitches A5 to E7: the seed's held G and A, D, and its moving note (Eb or
  E), two octaves up. Notes sit 3 or more steps apart and off the steps where
  the previous echo lands (one echo is 3 steps).
- Cells come in pairs of bars (odd bars state, even bars answer), at four
  densities. Small variation: about one note in seven is left out, every
  eighth bar is played backwards, velocities drift.
- Bars 7-15 one note a bar (it enters with the seed's first Eb); 16-30 two;
  31-42 four; 43-44 two; 45-56 one, on G and A only, receding in volume with
  more echo: it is the one track that carries through the seed's hold.
  57-58 silent. 59-81 four or five a bar, brightest; 82-90 four; 91-94 two;
  95-97 one. 99-102: the last chord climbed once, G5 D6 A6 E7, a bar apart.

### Track 4, "spray": hat

- Sound: `patches.HAT` at C6, quieter, a little delay. Measured alone: most
  energy above 8 kHz, peaks -24 dBFS before I raised its volume from 84
  to 98.
- Offbeat eighths as the anchor, with quiet sixteenths before the beat. In
  the bars where the seed's `a_level` swells, a run of sixteenths whose
  velocity rises to the middle of the bar and falls again: the hat copies
  the shape of the seed's swell.
- Silent to bar 16. Bars 17-46 as above, thinning from 43. Silent 47-56.
  Bar 57: one rising roll that stops dead at the seed's silent bar 58.
  59-90: sixteenths throughout; 91-96 offbeats only, fading. Nothing from 97.
- It marks the two late restrikes of G+A (bar 30 and bar 82, step 12) with
  one accented stroke; the other two tracks rest there.

Slow changes, all by automation: bass and pluck get brighter to bar 43, dull
for the hold, are brightest around bars 75-87 and close with the seed's
filter; the hat's decay lengthens to bar 75 and shortens to 97.

## Measured

- Voices: the build estimates up to 7 of 8, seed included. The seed needs 4
  at each change of its moving note and 5 at the restrikes in bars 30 and 82.
- Loudest passage, all four tracks, bars 59-72: peak -8.5 dBFS (bar 60),
  rms about -19.5. No flat-topped samples. The "clicks" the analysis lists
  are all on hat strokes (percussive onsets), none on bass or pluck notes.
- Low band: empty in the seed; with the bass about +21 (relative) in 59-90.
- The seed's own band (mid) with everything playing, bars 65-72: 11.2, where
  the seed alone in the same kind of partial recording measured 8.9. Partial
  previews do not restart the seed's held G+A, so both numbers are without
  the dyad; the whole-song seed recording measured 15.5 there. So by
  estimate the full mix is 1 to 2 dB above the seed alone in its band.
- Bar 58 measured silent (-64 dBFS) with all tracks; bar 98 has only tails.
- Ending: after softening the bass, bars 99-105 fall from -24.5 to -33 dBFS
  rms, the low band falling with them.

One thing unexplained: the first full recording of bars 65-72 measured the
bass about 4 dB lower (low band 16.8, rms -23) than the bass alone, the bass
with the seed, and two later full recordings of the same bars (all 20.9 to
21.2). The score was the same. I could not find the cause; a sound message
that did not arrive at the start of that take would fit. If the bass stem
comes out about 4 dB quiet, record it again.

## Unsure of, for a listener

- Whether the bass is too loud for the pad. Its rms is about 5 dB above the
  seed's in 59-90. That is all below 150 Hz, where levels read high, and
  A1/G1 (55 and 49 Hz) may hardly be audible on small speakers. `volume` on
  track 1 in `setup` is the one number to change.
- Whether the D pedal under the seed's Eb (bars 20, 24, 28) is a good rub
  or just wrong, and whether A1 under the E bars is the right root. E2 or
  staying on G1 are the alternatives.
- Whether the hat's swelling sixteenths read as breathing with the pad or
  as a machine-gun roll every fourth bar. Halving them (`every=2`) is the
  milder form, already used for some swells after bar 59.
- Whether a pad this slow wants a pulse at all. All three tracks assume so.
- The pluck's tone, the kick-less groove, and the hat patch itself: nobody
  has listened to `patches.HAT`.

## Other

`voices.py` in this folder is a working tool (it lists the bars where the
voice estimate reaches 7); it is not part of the music and nothing imports
it. Thirteen previews were recorded, several of them two- or four-bar
level checks.
