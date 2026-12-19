# Trial 2 of slack-water: notes

Nothing here was heard. "Measured" means a preview recording showed it; "by
design" means the score is meant to do it.

## What the seed is

A pulse that becomes a melody: one four-note figure, **G4 Bb4 A4 D5**, struck
at steps 0, 3, 6, 8, repeated for most of the piece while its sound and its
period change. One voice at a time (two with releases). 120 bpm, 110 bars.

| bars | what the seed does |
|---|---|
| 1 | silent |
| 2-6 | assembles the figure: G alone on each downbeat, then A, then Bb |
| 7-12 | the full figure, once per bar (16 steps) |
| 13-48 | the same figure every **12 steps**: it crosses the bar line and meets it again every 3 bars (12 times in all). Velocities rise to bar 29, then vary. |
| 49-54 | half speed: the figure takes 24 steps, notes twice as long |
| 55-58 | one statement an octave down (G3, bar 55), then one played late, off the grid (bars 56-57), then a plain one (bar 58) |
| 59 | pickup: D5 on the downbeat, then the first **E5**, held |
| 60-74 | the peak: five notes, G Bb A D E, at steps 0, 3, 6, 8, 12, on the bar again |
| 75-82 | Bb is dropped; notes start jumping up an octave; velocities fall |
| 83-95 | a few quiet notes in the high octave (G5 A5 D6 E6), thinning; last note in bar 95 |
| 96-102 | silent |
| 103 | the original four notes once more, quietly |
| 104-110 | silent |

What moves in its sound, by design of the seed's automation and confirmed by
the measurement of the seed alone:

- Bars 13-45: `mix` 127 to 0 and `filter_base` 60 to 0, with longer decay.
  Measured: in bars 1-28 the seed's energy is in the high and air bands
  (about +3, mid about -6); by bars 45-48 it is in the mid band (+12) and the
  air band is empty (-22). It starts as a noise tick and ends as a pitched
  pluck.
- Loudest in bars 61-76 (measured rms about -26.7 dBFS, peak -16).
- From bar 59 it leans left (pan 46, then 40); from bar 83 it goes further
  into the delay and reverb and gets quieter.
- The shared effects change at bars 29, 45, 49, 53, 59, 83, 89 and 98.

## Harmony

Taken from the seed: pitch classes G, A, Bb, D, and E from bar 59. G is on
every downbeat it has, so the centre is G. With E natural this is **G
dorian**. The seed never plays C, F or Eb.

- The pad uses only the seed's notes, and E only from bar 62.
- The bass adds **C** as a root (my choice: under G Bb A D it makes a C chord
  with sixth, seventh and ninth, and it is the dorian IV once E arrives). It
  uses **E** as a root only in the peak, after the seed has played it. No F,
  no Eb anywhere, so a stem from a trial that chose Eb would clash only with
  the seed's own E, not with anything I added before bar 59.

## What I wrote

Three readings of the seed, each meant to hold up alone with it.

### Track 1: bass (reads the harmony, states the bar)

A sine with a little 1x FM, lowpassed; D2 to D3. From bar 13 the seed
ignores the bar line, so the bass is where the 4/4 bar is stated, in 4-bar
phrases, with roots under the figure's open harmony.

- 1-12: out; the seed assembles itself alone.
- 13-24: two-bar notes. G for eight bars, low D (21-22), G.
- 25-36: one note a bar, a 3+3+2 "push" ending each four bars.
  G G G Bb | Bb Bb C C | D D G D.
- 37-48: the push in every bar. G G Bb Bb | G G C C | four bars of low D
  that swell (volume automation) into bar 49.
- 49-54: half speed with the seed: G, Bb, C, two bars each.
- 55-56: out, because the seed drops to G3 and then plays off the grid.
- 57-59: low D pedal under the seed's pickup.
- 60-74: the peak cell, striking on the seed's own steps 0, 6, 8, 12 plus 14;
  every other bar loses one short note (seeded). G G Bb C | G G E C |
  G G Bb C | G E D.
- 75-82: back to the push, quieter every two bars. G G C C | G G D D.
- 83-92: one two-bar G every four bars (83, 87, 91), each quieter.
- 93-102: out. 103: one G under the seed's last statement.
- Slow change: `a_level` 36 to 54 and `filter_freq` 52 to 62 up to bar 60,
  back down over bars 75-91.

### Track 3: pad (reads the figure itself)

A soft sine with a trace of FM, slow attack, static chorus, a lot of reverb;
D3 to E4, under the seed. The seed's figure lasts 12 steps: G for 3, Bb for
3, A for 2, D for 4. `stretch(FIGURE, 16)` makes that exactly 12 bars, G for
3 bars, Bb for 3, A for 2, D for 4, which is four turns of the seed's own
3-bar cycle. So in bars 13-48 the pad plays the seed's melody sixteen times
slower, three times, as dyads (D4 above G, Bb, A; then D3 with A3). The bass
roots were chosen to fit these dyads, but neither needs the other.

- 2-6: G3 alone, entering with the seed's first note. 7-12: G3 and D4, when
  the seed first reaches D.
- 13-24: first slow statement; its first segment is the line alone.
- 25-36: second, full dyads. 37-48: third, every swell struck twice.
- 49-54: long swells (G3 D4, then A3 D4). 55-58: moves up to D4 G4, out of
  the way of the seed's G3 statement. 59: A3 D4.
- 60-74: two-bar swells, alternating Bb3 D4 with G3 E4.
- 75-82: open fifths only (G3 D4, A3 E4, G3 D4, D3 A3), since the seed has
  dropped Bb.
- 83-95: four-bar swells, fading with the seed.
- 96-102, the seed's silence: a single G3, very quiet. This is a decision:
  the pad carries on so the last statement lands on something; the bass and
  the hat leave the silence alone.
- 103-105: G3 D4 once more. Nothing after bar 105.
- Every swell ends 5-7 steps early so its release is over before the next.
- Slow change: fades in over bars 2-13; a little brighter towards bar 60;
  steps back in level over bars 37-49 as the seed's energy arrives in the
  mid band; fades over 83-96 and goes further into the reverb.

### Track 4: hat (reads the timbre)

The FM hat from `patches.py`, pitch C6, panned a little right, with
`delay_send` so each tick has an echo three steps later (the seed's own
interval). In bars 1-28 the seed is itself the noise in the top band, so the
hat is out. It comes in as the seed gives that band up.

- 29-36: steps 6 and 14 only, volume rising from low.
- 37-44: the four offbeat eighths (2, 6, 10, 14), occasional ghost ticks.
- 45-48: more ghosts, a roll into 49.
- 49-54: beat 3 only (half time with the seed). 55-58: out. 59: a roll.
- 60-74: sixteenths: offbeats loud, beats quiet, odd steps as seeded ghosts;
  bars 63, 67, 71, 74 end in a roll.
- 75-82: offbeats again, quieter each bar. 83-90: steps 6 and 14. Last ticks
  in bars 91 and 93.
- Slow change: slightly longer and fuller for the peak (`amp_decay`,
  `filter_base`), more echo and further right as it thins.

## What the measurements showed

Fifteen previews, more than planned; several were short ones chasing the
bar-102 question below.

- **Bass alone, bars 41-48:** peak -15.1, rms -22.4 dBFS; low +19, mid -6,
  nothing above. It is in the band the seed leaves empty. I then raised
  `a_level` a little and lowered `volume` from 112 to 104; that exact
  setting was only measured inside the later full previews.
- **Pad alone, bars 25-36, first try:** rms -19.6, mid +21: far above the
  seed. `volume` cut from 104 to 52.
- **Seed + pad, bars 37-48, after the cut:** mid +11.4 to +12.9 in bars
  37-44, against +8.2 and +10.2 for the seed alone in bars 37-40 and 41-44;
  equal to the seed alone (+12) in bars 45-48. So the pad adds 1 to 3 dB in
  the seed's band there.
- **Hat alone:** first try peak -27 dBFS, too quiet. After `volume` 127 and
  `filter_base` 88: peak -15.6, air -11 in bars 45-47.
- **Seed + hat, bars 29-40:** air band within about 1 dB of the seed alone.
  The hat is under the seed's own noise until about bar 41 and only then
  becomes the main thing in that band. That is the intended hand-over, but
  it means the hat's first 12 bars may be hard to notice.
- **All four, bars 61-68 (the peak):** peak -7.8 dBFS, rms -18.9. Mid +16.4
  against +14.1 to +14.7 for the seed alone; high +9.0 against +6.4. About
  2 to 2.5 dB over the seed in its own bands.
- **All four, bars 49-60:** peak -8.8 dBFS. Mid +12 to +14 in bars 49-56,
  against +12 for the seed alone. The level falls about 7 dB in bars 55-56
  (bass out, by design) and returns in 57.
- **All four, bars 87-104, after fading the pad and the last bass notes:**
  mid falls from +7 to 0 over bars 87-95 (seed alone: about +4 falling to
  -8 over bars 85-96), and is -4 in the silence. The pad is still several
  dB above the seed in the mid band in bars 89-95.
- The clicks the analyser lists are the hat's and the seed's onsets; the
  seed alone has 243 of them. No flat-topped samples in any preview.
- `build`: no PROBLEM lines, up to 7 of 8 voices.

## Not settled

- **Bar 102.** In the previews that started at bar 83, 87 or 95 with the
  seed and the pad playing, bar 102 measured a brief peak (-17.5, -18.2,
  -25.2 dBFS) with almost no change in rms. It did not appear with the seed
  alone, the pad alone, or in any preview that started at bar 100. Each
  time the peak was a little below bar 103's own peak, and the bands that
  rose were those of bar 103's notes, so my reading is that it is the onset
  of bar 103 falling just inside the analyser's window for bar 102 in
  longer recordings. I could not confirm that: it needs a look at the
  samples, or a listen to the mix just before bar 103.
- **Balance.** With the bass in, the whole measures 6 to 8 dB louder than
  the seed alone, nearly all of it below 150 Hz. Whether the bass is too
  loud beside the seed is a listening question; the stems can be rebalanced.
- **The pad in bars 89-95 and in the silence 96-102.** It may read as taking
  over the seed's ending instead of sitting under it, and a listener may
  prefer the silence empty. Muting the pad stem after bar 95 gives that.
- **The hat** has been measured, never auditioned, and its source patch
  says the same of itself. Whether it reads as a hat, and whether sixteenths
  in bars 60-74 are too busy against the seed's five-note figure, I cannot
  tell.
- **The bass against the seed in bars 13-48.** The bar it states is the one
  the seed's 12-step figure works against. That is the point of it, but
  whether the two lock or fight is for a listener.
- **C in the bass** (bars 31-32, 43-44, 53-54, 63, 67, 71, 77-78) is my
  addition to the seed's notes.
- Bass, pad and hat use no LFOs, and all three set `phase_reset = 1`, so
  takes should repeat closely; that was not measured.
