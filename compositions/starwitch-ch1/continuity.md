# What a Weak Witch Can Do: continuity

The exact state each section leaves, for the section after it. "Measured"
is from that section's preview; everything else is what the score says.

## State at the end of `credits` (0:25, song bar 26)

Second version (2026-12-19), written to the revised plan. Measured values
are from the third take, `previews/credits.wav`.

**Harmony and tonal centre.** G. The G round has been walked once in the
bass, one root a measure (G G Ab G | G G Db G, bars 1–16), then Ab and G
again (bars 17–20). Heard above it: G3, D4 and Ab4 as the squeezed figure;
Ab3 Eb4 Ab4 over the Ab; Db4 Ab4 over the Db. Ab4 was the top note of
every measure. The last sound is the chord G3+D4+Ab4, unresolved. No Bb,
no third of any kind.

**Last phrase of each track.**

- 1: ticks (`TICK`, A4, 1 step) on the first bar line of measures 3 to 8:
  bars 5, 7, 9, 11, 13, 15, velocities 58, 66, 62, 70, 72, 66. Silent from
  bar 15.
- 2: the round and its coda, one note a measure, 14.5 steps each. The last
  two: Ab2 at bar 17 (velocity 88), G2 at bar 19 (velocity 80), ending at
  bar 20 step 6.5.
- 3: the figure on CELL every measure, bars 1–20 (measures 9 and 10
  without pickups, at 0.92 and 0.82 of the figure's velocities); then at
  bar 21 the chord G3, D4, Ab4, strummed half a step apart (velocities 66,
  58, 62), every note ending at bar 22 step 0.
- 4: has not sounded.

**Ringing into `kneeling`.** No note. The reverb tail of the last chord,
still falling: measured bar 22 −36.6 dBFS, bar 23 −44.3, bar 24 −53.4,
bar 25 −60.0, and −74.5 in the second after the section (with nothing
played there). `kneeling`'s hit comes out of a room that is nearly, not
digitally, silent.

**Rhythmic cycles and their phase.** CELL, in measures of 16 steps from
bar 1 step 0: ten measures, the last ending at bar 21 step 0. The chord at
bar 21 is on the eleventh measure's first step and nothing follows it, so
the grid is **broken off, not running**. `kneeling` sets its own measure
grid from its bar 1 (song bar 26), which is the *second* bar of a measure
on this section's grid (measures here began on odd song bars): the new
grid is a bar out of phase with the old one, after five bars in which
nothing was struck. The tick's cycle (every 16
steps from bar 5) ended at bar 15. No THRONE cycle yet.

**Automated parameters at the boundary.** Nothing is moving.

| Track | Parameter | Value | Note |
|---|---|---:|---|
| 1 | every key of a track 1 state | `IMPACT` | set at bar 24 step 4, track silent since bar 15. `kneeling` can strike its impact at step 0 without setting anything |
| 2 | every key | `LINE` | the starting state, untouched: attack 0, decay 100, sustain 60, release 20, `a_level` 80, drive 35, `volume` 60. Silent since bar 20 step 6.5 |
| 3 | `volume` | 72 | `CLEAN`'s value; it was 76 for the whole section, reset at bar 24 |
| 3 | `a_level` | 50 | `CLEAN`'s; it rose to 66 over bars 9–12 and stayed, reset at bar 24 |
| 3 | `reverb_send` | 30 | `CLEAN`'s; 30 until bar 13, 70 at bar 17, 112 at bar 21, reset at bar 24 |
| 3 | everything else | `CLEAN` | the starting state. Drive 0, filter open, attack 0, no sustain |
| 4 | | `FAR` | untouched: the starting state |
| fx | `reverb_highpass` | **0** | **not** `FX_START`'s 24: set at bar 20 step 4 for the chord's tail |
| fx | `reverb_decay` | **110** | **not** `FX_START`'s 100: set at the same step |

So track 1 is exactly `IMPACT`, track 2 exactly `LINE`, track 3 exactly
`CLEAN`, track 4 exactly `FAR`. No bend anywhere. **The piece no longer
starts in `HEART`, `DRONE` and `PAD`**: `common.STARTING` is now `TICK`,
`LINE`, `CLEAN`, `FAR` (see `progress.md`, this section's entry).

**Effects.** `FX_START` except the reverb's high-pass (0) and decay (110),
which this section changed for its last chord and has not put back,
because the tail is still sounding at the boundary and a change under it
would be heard in it. Measured with `FX_START` unchanged, the same chord
left nothing (the bar after it −42, the next −86); with high-pass 0 and
decay 120 it left −33, −36, −41, −45 and −53 after the section. Which of
the two parameters does more was not separated. No delay send has been
used.

**Levels measured.** Row 0:00–0:21: −27.3 dBFS, speech band −30.3,
**16.7 dB under the voice**. Bars with the figure and bass −26 to −29.9;
the chord bar −25.9; section peak −13.5 (bar 15, a tick with the figure's
first hit). Row 0:21–0:25: −41.7, speech band −48.2 (voice silent).

**Heard so far, and held back.** Heard: CELL as the picking rhythm, ten
times; the squeezed figure; the G round once, with VERDICT (Db3 → G2) as
its last two measures, unnamed; the lean G–Ab–G twice; a dry tick; the
clean guitar's reverb opened once. Held back: any kick, heartbeat or
snare; the muted guitar and all drive; track 4 entirely; the delay; any
note below G2; anything off the grid; THRONE as a line; TEARS; the Bb.

**What `kneeling` is expected to do first.** At its bar 1 step 0 (0:25):
the hit. Track 1 is in `IMPACT`. Tracks 2 and 3 are in `LINE` and `CLEAN`
and have been silent for four bars, so `kneeling` sets the states it
wants for its bass and its half-driven chord at its local step −1 (a
state set on the step of the note it is for does not take: measured here)
and must set every key of them, since nothing is left over from a pad or
a drone. For the reverb it has two choices: leave high-pass 0 and decay
110 through the hit and put back `FX_START`'s 24 and 100 when the groove
goes dry at its bar 7; or put them back at step −1, which will thin the
last of this tail (it is at −60 by then). The first is the safer. The row
0:25–0:31 is energy 3 and should measure a little above this section's
−27.3 with its speech band near −31.

## State at the end of `kneeling` (0:58, song bar 59)

Second version (2026-12-19), written to the revised plan. Measured values
are from the sixth take, `previews/kneeling.wav`; the groove measured the
same to 0.1 dB in the two takes before it.

**Harmony and tonal centre.** G, left hanging on **Ab**. Bars 1–4: G
(G1 in the bass, G2+D3+G3+D4 on the guitar). Bars 5–6: Ab (Ab2; the
figure Ab3 Eb4 Ab4). Bars 7–22: the G round once, a root a measure, G G
Ab G | G G Db G (guitar G2, Ab2, Db3 with the fifth above on the accents;
bass an octave below: G1, Ab1, Db2). Bars 23–30: a root a bar, G Ab G Ab
G Ab G Ab. Bars 31–33: Ab. The last pitched sounds are Ab2 (+Eb3 on the
accent of bar 33 step 0) and the bass's Ab1. The G the Ab leans on is not
played again: it is `flood`'s first note. No third anywhere, no Bb.

**Last phrase of each track.**

- 1 (kit, soft): from bar 23, in every measure, kick on steps 0 and 3
  (G1, velocities 72 and 56), snare on step 8 (G3, 70), kick on step 11
  (56). Bar 33 is the first half of a measure: kick on steps 0 and 3 and
  nothing after. Its last note ends at bar 33 step 4.
- 2 (`BASS_MUTED`): CELL (steps 0, 6, 10, 14 of the measure, velocities
  55, 48, 51, 42, 1.5 steps each) an octave under the guitar's roots. In
  bar 33 only the hit on step 0 (Ab1), ending at step 1.5.
- 3 (`GROOVE`): muted 16ths (0.7 steps, velocity 78; 68 on the snare's
  bar line) with accents on CELL (velocity 100: the root for one step and
  the fifth above it for two). In bar 33: the accent Ab2+Eb3 on step 0 and
  plain Ab2 chugs on steps 1 to 5. The last note ends at bar 33 step 5.7.
- 4: has not sounded in the piece.

**The choke.** Steps 6 and 7 of bar 33 (a quarter of a second) are empty
on every track, and the room is dry: measured, the last 0.15 s of the
section and the second after it are digital silence. This is on purpose
(see `progress.md`): `flood` has two steps in which to set its states.

**Ringing into `flood`.** Nothing. No reverb tail (every send is 0 since
bar 7), no delay, no held note.

**Rhythmic cycles and their phase.**

- The measure: 16 steps from bar 7 step 0 (song bar 32). Bar 33 is the
  first bar of the fourteenth measure, so **`flood`'s bar 1 step 0 is step
  8 of that measure**: the bar line CELL leaves empty, where the snare
  would have been. `flood` starts its own grid there (the plan's kit in
  half-time, kick on its odd bars), which is this grid turned over by a
  bar.
- The pulse: lub-dub (steps 0 and 3) once a measure from bar 7; in every
  bar from bar 23 (the second bar's lub is the snare).
- Harmonic rhythm: a root every two bars (7–22), every bar (23–30), none
  (31–33).
- No THRONE cycle yet: `flood` starts its 27 steps at its own step 0.

**Automated parameters at the boundary.** Nothing is moving: the last
ramp (track 3 `filter_freq`) ended at bar 19.

| Track | Parameter | Value | Note |
|---|---|---:|---|
| 1 | every key of a track 1 state | `KIT` with `volume` 100 and `drive` 20 | set at bar 2 step 4. The four kick/snare parameters are at the **kick's** values (`mix` 0, `b_level` 0, `feedback` 0, `lfo1_depth` 76): the last switch was at bar 32 step 1.5 |
| 2 | every key | `BASS_MUTED` | set at bar 6 step 6.5 |
| 3 | `filter_freq` | **72** | 68 at bar 7, 72 from bar 19; `GROOVE` has 70 |
| 3 | everything else | `GROOVE` | drive 60, `a_level` 75, decay 40, no sustain, release 8, `volume` 110, `reverb_send` 0; set at bar 6 step 6 |
| 4 | | `FAR` | untouched: the starting state |
| fx | `reverb_highpass`, `reverb_decay` | 24, 100 | put back to `FX_START` at bar 6 step 7 (`credits` had left 0 and 110, and the hit used them) |

No bend anywhere. The effects are exactly `FX_START`. No delay send has
been used in the piece.

**Levels measured.** Row 0:25–0:31: −25.6 dBFS, speech band −30.9,
**17.6 dB under the voice**; bar by bar the speech band is −29.9, −30.2,
−30.6, −31.5 (the chord, cleaning), −33.0, −31.0 (the figure). Row
0:31–0:58: −23.3, speech band −29.3, **15.0 dB under the voice**; every
four bars of it between −28.8 and −30.2 in the speech band and −22.8 to
−25.2 as a whole (the lowest is the Db measure with its hole). Section
peak −8.2 dBFS (a kick with an accent). No clicks listed.

**Heard so far, and held back.** Heard: the impact, once, at velocity 50
of 127; track 3 with about half the wall's drive for one chord (drive 50
of `WALL`'s 110, `a_level` 72 of 92), the drive taken out while it rang;
the muted guitar with a little drive (`GROOVE`), 27 bars; CELL as a riff
rhythm; the kick and the snare, both soft (velocities 72 and 70, the kit
at `volume` 100 of 116); the G round a second time, with the Db; the
root changing every bar. Held back: track 4 entirely; the delay; the
full wall and any reverb on the groove; any note out of time (everything
so far is on the 16th grid); THRONE as a line and its slide; the kit at
full weight, the kick on every bar line, hats; the air band except for
the snare's noise; the open (unmuted) driven guitar for more than the
one chord.

**What `flood` is expected to do first.** At its bar 1 step 0 (0:58):
the cut, at full level, out of a quarter second of silence. Before it:

- **Set states 1.5 steps before the note, not 1 and not 0.5.** Measured
  in this section: a state set half a step before a note was in place in
  one take and not in the next, and the kit's kick/snare switch at three
  eighths of a step did not take at all. All three tracks are silent from
  bar 33 step 6 (track 1 from step 4): set `WALL`, the bass state and the
  kit or `IMPACT` at local step −2 to −1.5, the tracks a quarter step
  apart.
- `common.drums` now switches 1.5 steps before a hit of a new kind (or as
  early as the hit before allows). Track 1 is already the kit, at
  `volume` 100 and `drive` 20: for the full kit set those two (116, 60).
- Track 3's `filter_freq` is 72 and its state is otherwise `GROOVE`;
  `c.state(sec, 3, c.WALL, at=-2)` sets every key.
- The effects are dry and at `FX_START`; `flood` opens them itself.
- The groove ended at −23; the ladder's 8 is −17. The step is there
  without anything further.

## State at the end of `flood` (1:54, song bar 115)

Written 2026-12-19. Measured values are from the fifth take,
`previews/flood.wav`.

**Harmony and tonal centre.** G, and for the first time arrived at: the
section ends on G held, not on the Ab. Everything pitched was THRONE (G,
Ab, G, Db sliding down a tone and falling to G) on the bass in octave 1
and the wall in fifths an octave above (G2+D3, Ab2+Eb3, Db3+Ab3), except
bars 30–33: CELL on G (G2+D3, with G3 on the first hit of each measure;
bass G1). The shriek climbed C8 to F#8 in whole tones (three notes, each
bent up a tone), wave one only. No third, no Bb.

**Last phrase of each track.**

- 1 (kit, full weight): wave two had the kick alone on even bars from bar
  34 (G1, velocity 104; from bar 44: 96, 88, 80, 72, 64), the last at
  **bar 52 step 0**. Silent since.
- 2 (the bass, `VERDICT_BASS` with release 24): the sixth cycle of wave
  two from bar 50 step 4.5 (G1, Ab1, G1, Db2 sliding, G1 at bar 53 step
  4), then **G1 struck at bar 53 step 7.5 and held across the boundary to
  `floor` bar 4 step 0** (velocity 84).
- 3 (the wall): the lean of the sixth cycle (G2+D3 at bar 50 step 4.5,
  Ab2+Eb3, G2+D3 ending bar 53 step 0), then G2+D3 from bar 53 step 4 to
  **bar 56 step 4** (velocity 92). Its release (36, about 0.3 s) is over
  by bar 56 step 6.5.
- 4: the shriek's last note (E8) ended at bar 26 step 0. Silent since.

**Ringing into `floor`.** The bass's G1, 24 steps into `floor` (to its
bar 4 step 0), at `volume` 54. The wall's last chord in the reverb (send
40, decay 100 by then). A preview of this section stops at the boundary,
so neither is measured past it; the last bar measured −30.9 as a whole and
−37.6 in the speech band (the wall stops half way through it), the four
bars before it −30.0 to −33.0 in the speech band.

**Rhythmic cycles and their phase.**

- The measure: restarted at bar 30 (1:27, the cue). Measures are bars
  30–31, 32–33, … 56–57, the kick on the even bar. **`floor`'s bar 1 is the
  second bar of a measure on this grid**, where a snare would be; nothing
  has struck the grid since bar 52. `floor` sets its own grid: its figure
  enters at its bar 5, which would be flood bar 61, again the second bar
  of a measure here. So `floor`'s grid is this one turned over by a bar,
  as `flood`'s was `kneeling`'s, after four bars in which nothing is
  struck.
- THRONE: 27 steps. Wave two's cycles started at local steps 261.5 + 27n
  (n = 0 to 5). A seventh would have started at 423.5, which is where the
  held G1 is struck; an eighth at `floor` step 2.5. It is not running: the
  riff ended on its own last note, lengthened.
- The harmonic rhythm is THRONE's (9, 5, 6, 3.5, 3.5 steps) and stops on G.

**Automated parameters at the boundary.** Nothing is moving: every ramp of
this section ends at or before its last step.

| Track | Parameter | Value | Note |
|---|---|---:|---|
| 1 | every key of a track 1 state | `KIT` (`volume` 116, `drive` 60) | the kick's four parameters are in (the last snare was at bar 28). Silent since bar 52 |
| 2 | `volume` | **54** | 90 at the cut, 84 from bar 20, ramped 84 → 54 over bars 51–56 (ends on the boundary) |
| 2 | `amp_release` | **24** | `VERDICT_BASS` has 50 |
| 2 | `reverb_send` | 0 | 0 → 35 by bar 20, 0 for bars 30–33, 30 from bar 33.7, ramped to 0 over bars 46–55 |
| 2 | everything else | `VERDICT_BASS` | attack 8, full sustain, `a_level` 62, drive 45. **A note is sounding**: do not change the state before `floor` bar 4 step 0 plus its release (about 1.5 steps) |
| 2 | bend | 0 | THRONE's slide is let go at bar 53 step 4 |
| 3 | `filter_freq` | **62** | 66 for wave one and to bar 36 (WALL has 60), ramped to 62 over bars 36–55 |
| 3 | `volume` | **78** | WALL's 88; 83 while the room was flooded (bars 20–29); ramped 88 → 78 over bars 51–55 |
| 3 | `reverb_send` | **40** | 50 → 112 by bar 20, 0 for bars 30–33, 84 from bar 33.7, ramped to 40 over bars 46–55 |
| 3 | `delay_send` | 0 | 0 → 60 over bars 5–20, 0 from bar 29 step 6 |
| 3 | `amp_release` | 36 | WALL has 60 |
| 3 | everything else | `WALL` | drive 110, `a_level` 92, attack 22, full sustain. The track is silent from about bar 56 step 6.5 |
| 3 | bend | 0 | |
| 4 | every key | `FAR` | set at bar 36. Bend 0 (let go at bar 26 step 4.5) |
| fx | `reverb_decay` | 100 | 112 from the cut, ramped back over bars 51–56 (ends on the boundary) |
| fx | `delay_feedback` | 36 | 36 → 48 by bar 20, ramped back over bars 30–33 |
| fx | everything else | `FX_START` | `reverb_highpass` 24 throughout |

**Effects.** Exactly `FX_START` again. The only thing in the reverb is the
wall's last chord; nothing has been sent to the delay since bar 29.

**Levels measured.** Row 0:58–1:27: −17.9 dBFS, speech band −26.1,
**12.1 dB under the voice**. Row 1:27–1:54: −19.9, speech band −28.8,
**14.3 under**. Four bars at a time, wave one is −17.2 to −17.8 as a
whole; wave two −18.8 to −20.5, then −22.5 (bars 51–54) and −25.6 (55–56).
Peak −4.2 dBFS in this take, −4.1 to −5.1 over five takes: it falls
wherever a kick, the bass and the wall start together in the flooded room
(bars 19–28), a different bar each take.

**Heard so far, and held back.** Heard now: THRONE as a line, complete,
eight times and then six; its slide; the full wall (drive 110, FM depth
92, the highest until 18:03); the kit at full weight in half-time, and a
kick off the bar line; the snare at full velocity; the shriek; the room
flooded (reverb send 112, delay send 60, feedback 48); CELL as a driven
riff rhythm in open fifths, four bars, cut off. Still held back: the kick
on every bar line (full time), hats, double kick; the open driven guitar
*in time* for more than those four bars, and with chugs between its hits
(`RIFF`); any pitch but G on CELL when driven; TEARS and every `FAR`
note; SWISH; the Bb; any lead; any major third; anything in a key but G.

**What `floor` is expected to do first.**

- Its bars 1–4: the wall's tail and the bass's G1. **The G1 is weight, not
  music** (octave 1, `volume` 54): with the wall gone the last bar of this
  section already measured −37.6 in the speech band. Track 3 is free from
  about `floor` step −1.5; set `CLEAN` (every key: `a_decay`, `a_end`
  too, and `filter_freq` 127, `volume`, `reverb_send`, `amp_release`, and
  `delay_send` 0) at step 0 or so and consider one picked note or the
  figure's first hit before bar 5, so that four bars under the voice are
  not a low note alone.
- Track 2 becomes `LINE` after its bar 4 step 1.5 and at least 1.5 steps
  before the G2 of bar 5: there are 6.5 steps for it. To have longer, the
  held note's length is one number in `03_flood.py` (`END + 24`).
- Track 1 is the kit at full weight: for the heartbeat set `volume` 100
  and `drive` 20 again (`KIT_SOFT` in `02_kneeling.py`), any time.
- Track 4 is already `FAR`.
- This section ends at about −26 as a whole and falling; the ladder's 3 is
  −28 with the speech band at −31.

## State at the end of `floor` (2:33, song bar 154)

Written 2026-12-19. Measured values are from the one take of the section,
`previews/floor.wav`, and from `previews/into-floor.wav` (the boundary
with `flood`).

**Harmony and tonal centre.** G, not moving. The bass played G2 for three
measures and Ab2 for one, four times (bars 5–36), then G2 (bars 37–38) and
G2 again, plucked (bar 39). The round's second half, with the Db, was not
played. The guitar: G3 D4 Ab4 (pickup D4) over G; Ab3 Eb4 Ab4 (pickup Eb4)
over Ab. Under TEARS the top note is left out: Ab3 Eb4 over the Ab of bars
35–36 (with the Bb5 above, that is once a stack of fifths), G3 D4 in bars
37–38. TEARS: **Bb5, Ab5, G5**: the piece's first Bb and first minor
third. The last pitched sounds are G2, G3 and the G5.

**Last phrase of each track.**

- 1 (the heart): lub-dub (G1, steps 0 and 3, 1.5 steps each) on the first
  bar line of every measure from bar 1 step 0 to bar 39. Lub velocities
  go round 72, 66, 70; the dub is 18 under its lub to bar 22 and 24 under
  from bar 23. The last: bar 39 step 0 (66) and step 3 (42), ending at
  step 4.5.
- 2 (`LINE`): G2 at bar 37 (14.5 steps, velocity 90); **G2 at bar 39 step
  0, 4 steps, velocity 86**. Silent from about bar 39 step 5.5.
- 3 (`CLEAN`): bars 37–38 the figure without its top note (G3 at step 0,
  D4 at step 6, pickup D4 at step 14); **bar 39 step 0: one G3, 3 steps,
  velocity 90**. Silent from about bar 39 step 4.5.
- 4 (`FAR`): TEARS, 14 steps each: Bb5 at bar 35 (velocity 56), Ab5 at
  bar 37 (52), **G5 at bar 39 step 0 (48)**.

**Ringing into `whisper`.** The G5 on track 4, held to `whisper` bar 1
step 6, then its release (70, about half a second) and its reverb (send
112). Nothing else: tracks 1, 2 and 3 are silent for the last 2.5 to 3.5
steps of the section and the guitar's room is dry. Measured: the last
half bar −37.2 as a whole, −37.6 in the speech band; the second after the
section (nothing played there) −45.0.

**Rhythmic cycles and their phase.**

- The measure: 16 steps from bar 1 step 0 (song bar 115). Bar 39 is the
  first bar of the twentieth measure, so **`whisper`'s bar 1 is the second
  bar of a measure on this grid**, the bar line CELL leaves to track 1.
  `whisper` starts its own grid there (the cue wins), so its kick on bar 1
  comes one bar after the heart of bar 39, where the listener has had it
  every two bars for 39 seconds: the heart comes early once. By design.
- The harmonic cycle: four measures (G G G Ab) from bar 5. A fifth cycle
  began at bar 37 and got through one and a half of its G measures. The
  lean (Ab2) was last heard at bars 35–36.
- The heart's velocities: a cycle of three measures; bar 39 had its
  second value (66), so 70 would be next.
- CELL on the guitar in every measure, bars 1–38; pickups left out in
  measures 14 (bars 27–28) and 17 (bars 33–34).

**Automated parameters at the boundary.** Nothing is moving: the last
ramp (track 3 `a_level`) ended at bar 35.

| Track | Parameter | Value | Note |
|---|---|---:|---|
| 1 | `a_level` | **70** | `KIT` has 40: more knock at the front of the heart |
| 1 | `volume`, `drive` | 100, 20 | the kit played soft, as in `kneeling` |
| 1 | everything else | `KIT`, on the **kick's** four parameters | set at local step −2. No snare since `flood` bar 28: for a rim on step 8, `common.drums` switches it |
| 2 | every key | `LINE` | set at bar 4 step 4 (`volume` 60, release 20) |
| 3 | `volume` | 76 | `CLEAN` has 72 |
| 3 | `reverb_send` | **0** | 60 at bar 1, ramped to 0 over bars 2–12 |
| 3 | `a_level` | **42** | `CLEAN`'s 50 until bar 13, ramped to 42 over bars 13–34 |
| 3 | everything else | `CLEAN` | set at bar 1 step 1 |
| 4 | `volume` | **62** | `FAR` has 46; set at bar 30 for TEARS. **A note is sounding** until about `whisper` bar 2 step 3: do not change the state before then |
| 4 | everything else | `FAR` | reverb send 112 |
| fx | everything | `FX_START` | untouched in this section |

No bend anywhere. No delay send has been used since `flood` bar 29.

**Effects.** `FX_START`. In the reverb: the three tears only.

**Levels measured.** Row 1:54–2:32: **−27.3 dBFS, speech band −30.5,
16.4 dB under the voice** (ladder's 3: −28 and −31). Four bars at a time
the speech band is −31.3 (bars 1–4), −30.7, −29.9, then −30.2 for bars
17–32, −30.0 and −30.9 under the first two tears, −32.3 in bar 39. The
thinnest bars: bar 1 (−36.8: the heart and two picked notes) and bar 16
(−32.7: the touched note). Section peak −13.0 dBFS (bar 37: heart, bass,
guitar and the Ab5 together). No clicks listed. Across the boundary with
`flood` (`into-floor`): its last bars −24.4, −28.0, then this section's
−28.7, −26.4, −25.4, −27.5, with the G1 held under the first three.

**Heard so far, and held back.** New here: TEARS and track 4's `FAR`
sound; the Bb; the heart as the only drum for a whole section; the figure
without its top note (the `bare` shape); a room with no reverb on the
guitar. Still held back: everything listed at the end of `flood`, and
also: the muted guitar without drive (`MUTED`) and any 8th-note pulse on
track 3; the rim; the bass as a quiet growl; SWISH; the delay on anything
but the wall; any key but G; the Db since `flood`.

**What `whisper` is expected to do first.**

- Track 3 is silent from bar 39 step 4.5 (local step −3.5 of `whisper`):
  set `MUTED` (every key; `reverb_send` is already 0, `a_level` is 42 and
  `volume` 76) at local step −2, the first chug at step 0. Its pitch, G3,
  is the note the guitar ended on here.
- Track 2 is silent from bar 39 step 5.5 (local −2.5): the growl's state
  at −1.75 or later allows a quiet G2 from step 0; the plan's first lean
  starts at bar 2.
- Track 1 needs nothing for a soft kick on bar 1; keep or drop the
  `a_level` 70. `common.drums` switches to the rim 1.5 steps before it.
- Track 4: the G5 is ringing; leave the track alone until bar 2 step 3.
  For TEARS at 3:00 "exactly as before" the state is already right
  (`volume` 62). It must be silent from bar 36 for SWISH.
- Level: this section is −27.3 with its speech band at −30.5; the
  ladder's 4 is −27 and −30. The step up is in what is played, not in
  level.

## State at the end of `whisper` (3:13, song bar 194)

Written 2026-12-19. Measured values are from the second take of the
section, `previews/whisper.wav` (the first differed in the bass's swells,
the rim's velocity and bar 40; its row measured the same to 0.1 dB).

**Harmony and tonal centre.** G, frozen. The guitar played one pitch, G3,
for forty bars. The only other pitches: the bass's lean G2 Ab2 G2 (three
times, out of time), and TEARS (Bb5, Ab5, G5) at 3:00. No Db, no fifth on
the guitar, no D at all in the section. The last pitched sounds are G3
(the chug) and G2 (the bass), both stopped half a bar before the boundary.

**Last phrase of each track.**

- 1 (the kit, soft): kick (G1, 1 step) on the first bar line of each
  measure and the rim (the snare, G3, 1 step) on the second, measures 1–4
  and 7–20 (none in bars 9–12). Kick velocities go round 84, 78, 82 (4
  more in bars 13–20); rim 58, 54, 60. The last: **kick at bar 39 step 0
  (82), rim at bar 40 step 0 (54)**, ending at step 1.
- 2 (`GROWL`): the third lean: G2 at bar 31 step 3.5, Ab2 at bar 33 step
  4.5, G2 at bar 34 step 7.5, swelling, sinking to its hold by bar 36 step
  4.5, fading from bar 38 and **let go at bar 40 step 4**. Its release
  (24) is about 1.5 steps: silent by about bar 40 step 6.
- 3 (`MUTED`): 8ths on G3 with CELL's accents (steps 0, 6, 10, 14 of the
  measure; 104, the second accent going round 104, 94, 99; the notes
  between at 74), every measure. Measure 20: bar 39 whole, then **bar 40
  steps 0, 2 and 4 (velocities 74, 98, 74, 0.7 steps each) and a cut**.
  Silent from about bar 40 step 5.
- 4 (`FAR`): TEARS, 14 steps each: Bb5 at bar 28 (velocity 56), Ab5 at
  bar 30 (52), G5 at bar 32 (48), ending at bar 33 step 6. Silent since
  (its release, 70, is over by about bar 34 step 3).

**Ringing into `dragged`.** Nothing. Measured: the second after the
section is digital silence (the preview stops the notes there, and every
send but track 4's is 0; the tears' reverb is long gone). The last bar
measured −30.5 as a whole, −32.3 in the speech band: three chugs, a rim
and the bass letting go, then three steps of nothing.

**Rhythmic cycles and their phase.**

- The measure: 16 steps from bar 1 step 0 (song bar 154). Forty bars are
  twenty whole measures, so **`dragged`'s bar 1 is the first bar of a
  measure on this grid**: for once the next section's grid is this one
  continued, and a figure with hits on steps 0 and 10 of the measure
  lands where the chug's accents were.
- CELL on the guitar in every measure. Measures 10 and 18 (bars 19–20,
  35–36) left out the note on step 12. The last measure stops after step
  12 (bar 40 step 4): its pickup, step 14, is not played.
- The second accent's velocity: a cycle of three measures (104, 94, 99);
  measure 20 had 94, so 99 would be next.
- The kick's velocity: a cycle of three over the measures that have a
  kick; the last was its third value (82).
- The lean: not a cycle. Its entries were at local steps 10.5, 21.5,
  34.5 | 97.5, 110.5, 127.5 | 243.5, 260.5, 271.5: spacings of 11 and 13
  (then a swell of 17), 13 and 17 (11), 17 and 11 (13). Never on a whole
  step. It is finished.

**Automated parameters at the boundary.** Nothing is moving: the last
ramps (track 3 `filter_freq`, track 2 `volume`) end at bar 40 step 0 and
step 4.

| Track | Parameter | Value | Note |
|---|---|---:|---|
| 1 | `a_level`, `volume`, `drive` | 70, 100, 20 | as `floor` left them: the kit played soft |
| 1 | the four kick/snare parameters | the **snare's** (`mix` 70, `b_level` 127, `feedback` 127, `lfo1_depth` 68) | the last hit was a rim. A state for `clank` must set all of them (every track 1 state has those keys) |
| 2 | `volume` | **14** | 30 at rest, 36 in the holds, up to 66 in the swells; faded 36 → 14 over bars 38–40 |
| 2 | `a_level` | 58 | swelled to 82–94 on each note of the lean; `VERDICT_BASS` has 62 |
| 2 | `drive`, `amp_release` | 55, 24 | `VERDICT_BASS` has 45 and 50 |
| 2 | everything else | `VERDICT_BASS` | attack 8, full sustain, no sends. Silent from about bar 40 step 6 |
| 3 | `filter_freq` | **87** | 85 at bar 1, 91 by bar 21, held, 87 by bar 40 |
| 3 | everything else | `MUTED` | `volume` 120, drive 0, `a_level` 75, decay 40, release 8, `reverb_send` 0, `delay_send` 0 |
| 4 | `volume` | 62 | `FAR` has 46 |
| 4 | everything else | `FAR` | reverb send 112, pan 64 |
| fx | everything | `FX_START` | untouched in this section |

No bend anywhere. No delay send has been used since `flood` bar 29.

**Effects.** `FX_START`. Only the tears went to the reverb.

**Levels measured.** Row 2:33–3:13: **−27.0 dBFS, speech band −29.1,
15.0 dB under the voice** (ladder's 4: −27 and −30). Four bars at a time
the speech band is −29.5 (bars 1–4), −29.6, −30.1 (bars 9–12, no kick or
rim), −28.7 (bars 13–16, the second lean), −29.1, −29.2 (bars 21–27),
−27.8 (bars 28–33, under the tears), −29.4 (bars 34–39), −32.3 in bar
40. Section peak −10.5 dBFS (a kick with a tear, bars 31–33). One click
listed, at bar 34 step 0.2: the rim's onset (the first take listed seven,
all on rims). The first bar is continuous with `floor`: bars −30.7 (its
bar 38), −28.7, then −27.6, −27.6.

**Heard so far, and held back.** New here: the muted guitar without
drive, and an 8th-note pulse on track 3; the rim; kick and rim as a
half-time pattern (kick on one bar line, rim on the next) without the
heart's dub; the bass as a growl (FM depth to 94 at a whisper's level),
out of time, alone against the band; four bars with no drum at all while
the guitar goes on; TEARS a second time, unchanged. Still held back:
SWISH and every noise but the rim's; the delay on anything but the wall;
a driven guitar *in time* for more than `flood`'s four bars; the march
(`clank`, plain quarters); the kick on every bar line; any key but G;
the Db since `flood`; the fifth on the guitar since `floor`.

**What `dragged` is expected to do first.**

- Its bar 1 step 0 (3:13): SWISH on track 4 and the clean guitar alone.
  Bass, kick and rim are already gone: nothing of this section sounds
  after bar 40 step 6.
- Track 3 is silent from about local step −3: set `CLEAN` (every key:
  `a_decay` and `a_end` too, `filter_freq` 127, `volume`, `amp_release`
  16, and the `reverb_send` the plan wants raised) at local step −2 for a
  note at step 0. `MUTED`'s `volume` is 120: a clean note played before
  the state is in place would be loud.
- Track 4 has been silent since bar 34: set `SWISH_STATE` at local step
  −2 (`common.swish` moves only pan, volume and reverb send; `mix`,
  `a_level`, the envelope and `filter_base` are the state's). Its
  `volume` is 62.
- Track 2 is at `volume` 14 and silent: its next state (`BASS_OPEN` at
  `dragged` bar 11) must set `volume`, `a_level`, `drive`, the envelope
  and `amp_release`.
- Track 1 is on the snare's parameters: `c.state(sec, 1, c.CLANK, …)`
  sets them all.
- The grid continues (see above). Level: this section is −27.0 with its
  speech band at −29.1; the ladder's 2 for the row 3:13–3:23 is −29 and
  −31.5, and the guitar alone must reach that.

## State at the end of `dragged` (3:58, song bar 239)

Written 2026-12-19. Measured values are from the fourth take of the
section, `previews/dragged.wav` (the third differed only in the last
chord's length, by a step; its rows measured within 0.3 dB).

**Harmony and tonal centre.** G, and back on it. Bars 1–10: the squeezed
figure, G3 D4 Ab4, alone (no bass, so no root under it but its own G3).
Bars 11–42: a descent in driven fifths, a root a phrase, twice: **G F Eb
D** (guitar G2+D3, F2+C3, Eb2+Bb2, D2+A2; bass G1, F1, Eb1, D1). Bars
43–45: G (G2+D3+G3 over G1). New pitches in the piece: F, Eb, C, A, and D
as a root. No Ab after bar 10, no Db at all. The second descent ended on
D, the fifth of G, and the G after it is far and without a third: it is a
return, not a cadence anyone played loudly.

**Last phrase of each track.**

- 1 (`CLANK`, D3, 1 step): a footfall on every bar line from bar 11 to
  **bar 43** (velocities round 108, 96, 102), and a second on step 4, 30
  softer, in bars 15–34. The last is bar 43 step 0 (velocity 108 at
  `volume` 66, reverb send 90). Silent since.
- 2 (`BASS_OPEN`): Eb1 twice for two bars (bars 35–38), D1 for four bars
  (bars 39–42, 31 steps), then **G1 from bar 43 step 0 to bar 45 step 4**
  (velocity 90). Release 14: silent by about bar 45 step 5.5.
- 3 (`MARCH`): Eb2+Bb2 twice for two bars, D2+A2 for four bars, then
  **G2+D3+G3 from bar 43 step 0 to bar 45 step 4** (velocity 92). Release
  16: silent by about bar 45 step 5.5, except in the reverb.
- 4 (`SWISH_STATE`): one SWISH, bar 1 step 0, 20 steps, centre to left.
  Silent since about bar 5.

**Ringing into `surge`.** No note. The last chord's reverb (send 104,
decay 100): measured, the last bar is −32.4 as a whole and the second
after the section −56.3. `surge`'s dry riff starts over a tail that is
there and very quiet.

**Rhythmic cycles and their phase.**

- The measure: continued from `whisper` (16 steps from bar 1 step 0, song
  bar 194). Bar 45 is the first bar of the twenty-third measure, so
  **`surge`'s bar 1 is the second bar of a measure on this grid**, and
  nothing has struck the grid since the clank of bar 43. `surge` starts
  its own (the cue wins).
- CELL was heard only in bars 1–10 (five measures of the figure). **The
  march was not CELL**: plain bar lines and, with the second foot,
  quarters. `surge`'s riff on CELL is the band taking the grid back.
- The march's phrase: 4 bars from bar 11; eight phrases to bar 42; the G
  of bars 43–45 is a ninth, cut at three bars.
- The chord's velocity went round the phrase's four bars (104, 92, 98,
  94); the clank's round three (108, 96, 102). Both have stopped.
- Harmonic rhythm: a root every four bars from bar 11.

**Automated parameters at the boundary.** Nothing is moving: every ramp
of the recession ends at bar 43 step 0.

| Track | Parameter | Value | Note |
|---|---|---:|---|
| 1 | every key of a track 1 state | `KIT` (`volume` 116, `drive` 60, `a_level` 40, `reverb_send` 0), on the **kick's** four parameters | set at bar 44 step 4. `floor`'s `a_level` 70 and the soft kit's `volume` 100 and `drive` 20 are gone: set them again for a soft kick |
| 2 | `volume` | **48** | `BASS` here was `BASS_OPEN` at 74; ramped 74 → 48 over bars 27–42 |
| 2 | everything else | `BASS_OPEN` | decay 96, sustain 80, release 14, `a_level` 58, drive 40, no sends |
| 3 | `filter_freq` | **61** | 66 at bar 11, 70 by bar 24, 61 by bar 43 |
| 3 | `volume` | **70** | 92 until bar 27 |
| 3 | `reverb_send` | **104** | 20 until bar 27. `surge`'s dry riff must set it |
| 3 | everything else | `MARCH` (in `06_dragged.py`) | attack 14, full sustain, release 16, `a_level` 86, drive 90, `a_decay`/`a_end` 100, `delay_send` 0 |
| 4 | every key | `SWISH_STATE` | put back at bar 8 after the SWISH (pan 64, `volume` 96, reverb send 30) |
| fx | everything | `FX_START` | untouched in this section |

No bend anywhere. No delay send has been used since `flood` bar 29.

**Effects.** `FX_START`. In the reverb: the last chord and, faintly, the
last clank.

**Levels measured.** Row 3:13–3:23: **−28.2 dBFS, speech band −32.1,
17.6 dB under the voice** (ladder's 2: −29 and −31.5). Bar by bar −25.9
(with the SWISH), −27.5, −27.1, then −27.2 to −28.7, and −30.2 in bar
10. Row 3:23–3:58: **−22.1, speech band −27.7, 14.2 under** (ladder's 6:
−22.5 and −28). The first descent is −21.5 to −22.2 in its G phrase and
−20.0 to −21.5 after; the second falls from −20.6 (bar 27) to −26.0 (bar
42); bars 43–45 are −25.9, −27.2, −32.4. Section peak −9.4 dBFS (bar 19,
a clank on a chord). The preview lists 33 "clicks": every one is a
clank's onset (bars 11–43, steps 0 and 4), as `instruments.md` says of
clanks. Across the boundary with `whisper`: its bars −27.9, −30.6, then
−25.9, −27.5 here.

**Heard so far, and held back.** New here: SWISH; the clean guitar with
no bass under it, in a wet room; `CLANK`; a drum on every bar line, and
on every quarter; sustained driven fifths *in time* for 32 bars (but not
on CELL, and not Amelia's); a progression of four roots, G F Eb D (the
contour 4–b3–b2–1 of `alone`, a fifth lower); the bass in octave 1 as a
line; distance made by level, filter, reverb and fewer strikes together.
Still held back: the driven guitar on CELL with chugs between its hits
(`RIFF`), and the mute coming off; kick and snare in full time; hats,
double kick; the delay on anything but the wall; any lead; any key but
G; the Db since `flood`; TEARS in any key but G.

**What `surge` is expected to do first.**

- Its bar 1 step 0 (3:58): the riff, muted 16ths on G2 with accents in
  fifths on CELL, bass on CELL, no kit for four bars.
- Track 3 is silent from about local step −2.5 and is in `MARCH` at
  `volume` 70 with **reverb send 104 and the filter at 61**: set `CHUG`
  or `GROOVE` (every key) at local step −2. That is half a step after
  the release ends; if a take shows the first chug wrong, shorten the
  last chord here (`sec.note(3, bar(43), …, 20, …)` in `06_dragged.py`).
- Track 2 is silent from about local step −2.5, `BASS_OPEN` at `volume`
  48: set `BASS_MUTED` (every key) at local step −1.75.
- Track 1 is already the kit at full weight on the kick's parameters;
  `common.drums` switches for the snare. Nothing to set before bar 5.
- Track 4 is `SWISH_STATE`, silent, ready for `verdict` bar 1.
- Level: the march's first descent measured −21 with its speech band
  near −27; the ladder's 7 is −20 and −26.5. `surge` begins muted (the
  ladder's 5 to 6) straight after three far bars at −26 to −32, so its
  first bar is a step up from what precedes it without anything further.

## State at the end of `surge` (4:29, song bar 270)

Written 2026-12-19. Measured values are from the second take of the
section, `previews/surge.wav`, and from `previews/into-surge.wav` (the
boundary with `dragged`).

**Harmony and tonal centre.** G throughout. Bars 1–12: G alone (muted
16ths on G2, accents G2+D3; bass G1). Bars 13–20: **G, Ab, G** on CELL's
three hits (G2+D3, Ab2+Eb3, G2+D3; bass G1 Ab1 G1): THRONE's lean, in
time, four times. Bar 21 (half a step early): **Db falling to G**
(Db3+Ab3 sliding down a tone, then G2+D3; bass Db2 into G1): VERDICT's two
notes, as THRONE plays them, the first Db since `flood`. Bars 23–31: G
only (bass G2). No third anywhere; no F, Eb or D as roots (the march's
descent is not referred to).

**Last phrase of each track.**

- 1 (kit, soft from bar 22 step 4): a kick (`G1`, velocity 72) at bars
  25, 27, 29 and **31**, step 0; one **rim** (the snare at velocity 58)
  at bar 30 step 0. The last hit is the kick of bar 31 step 0.
- 2 (`LEFT`, in `07_surge.py`: the muted bass with more FM depth, G2):
  CELL from bar 23, measures at bars 23, 25, 27, 29 (velocity scales 0.8,
  1.0, 0.96, 1.0; no pickup in bar 28), then **bar 31: G2 at step 0
  (velocity 94) and step 6 (83), 1.5 steps each**. The last note ends at
  bar 31 step 7.5; its decay is short (44).
- 3: the cut's G2+D3, held from bar 21 step 3 to **bar 24 step 4**, its
  level and filter falling. Silent since about bar 24 step 7.
- 4: silent for the whole section.

**Ringing into `verdict`.** Nothing. The second after the section
measured −106 dBFS. The cut's reverb and echoes are in bars 21–26 and
gone by the end.

**Rhythmic cycles and their phase.**

- The measure: 16 steps from this section's bar 1. Bar 31 is the first
  bar of the sixteenth measure, so **`verdict`'s bar 1 is the second bar
  of a measure on this grid**. `verdict` starts its own at its bar 1 (the
  cue at 4:29 wins): the listener hears CELL's hits at steps 0 and 6 of
  bar 31 and then a new step 0 one bar later, where step 8 would have
  been. That is the same hiccup `kneeling` made into `flood`.
- CELL: every measure of the section until the cut (guitar accents and
  bass, 10 measures less the last pickup), then on the bass alone from
  bar 23 (4.5 measures).
- The kit: none in bars 1–4; half-time in bars 5–12 (kick on the measure,
  snare on its second bar line); full time in bars 13–20 (kick on every
  bar line, snare on step 4); one kick with the cut; a soft kick on each
  measure from bar 25.
- THRONE was not running as a cycle: its last two notes were played once,
  at bar 21 step −0.5.
- The delay had the cut on it (send 30, feedback 36): echoes every 12
  steps from bar 21 step −0.5, out of time with the measure, faded.

**Automated parameters at the boundary.** Nothing is moving.

| Track | Parameter | Value | Note |
|---|---|---:|---|
| 1 | `volume`, `drive` | **100, 20** | `kneeling`'s soft kit, set at bar 22 step 4 |
| 1 | everything else | `KIT`, on the **kick's** four parameters | `common.drums` put them back for the kick of bar 31 |
| 2 | every key | `LEFT` = `BASS_MUTED` with `a_level` 84, `amp_decay` 44, `drive` 35, `volume` **110** | set at bar 22 step 6. Sounding until half a step before the boundary: `verdict` can play on in it, or must wait for a gap to change it |
| 2 | bend | 0 | bent a tone down under the Db of bar 21, let go at bar 21 step 3 |
| 3 | every key | `MUTED` (`volume` 120, filter 90, no drive), `delay_send` 0 | set at bar 27 step 0, in silence |
| 3 | bend | 0 | as track 2 |
| 4 | every key | `SWISH_STATE` | as `dragged` left it at its bar 8 |
| fx | everything | `FX_START` | untouched (`delay_feedback` 36, `reverb_decay` 100) |

Track 3's path through the section, for whoever uses these sounds again:
`GROOVE` (filter 70) at step −2; 45 % of the way to `RIFF` by bar 9; all
of `RIFF` by bar 13; `WALL` with release 36, filter 66, `volume` 94,
reverb send 100, delay send 30 at bar 20 step 5.75; filter 66 → 56 and
`volume` 94 → 72 over bar 21 step 4 to bar 24 step 4.

**Effects.** `FX_START`. Nothing left in the reverb or the delay.

**Levels measured.** Row 3:58–4:29: **−20.4 dBFS, speech band −27.3,
14.1 dB under the voice** (ladder's 7: −20 and −26.5). Bar by bar: bars
1–4 −22.9 to −24.5; bars 5–8 −22.0 to −21.4; bars 9–12 −20.5 to −19.1;
bars 13–20 −17.2 to −18.7 (bar 17, with the octave, −16.5 and the
section's peak, **−6.3**); bar 21 −16.6, bar 22 −18.5, bar 23 −22.3, bar
24 −28.3; bars 25–31 −26.8 to −28.1 (bar 28, with no pickup, −30.8).
Across the boundary with `dragged` (`into-surge`): its bars −27.2 and
−31.4, then −23.0 here. The preview lists 12 "clicks": snare and kick
onsets (bars 6–12 step 0, bars 13–20 step 4).

**Heard so far, and held back.** New here: the driven guitar on CELL
with chugs between its hits, and the mute coming off (`GROOVE` to `RIFF`
over eight bars); the whole `RIFF` sound, open for eight bars (the
concept allows nine before 18:03); kick and snare in full time for eight
bars; G–Ab–G as a riff in time; THRONE's Db↘G used as a single blow; the
delay on that blow; the bass alone on CELL in octave 2. Still held back:
MOUSE in any form with its tritone head (the riff here has two pitches, a
semitone apart); hats, double kick; any lead; any key but G; TEARS in any
key but G; VERDICT named (dry, alone, bass and guitar in octaves:
`verdict` bar 34).

**What `verdict` is expected to do first.**

- Its bar 1 step 0 (4:29): SWISH on track 4, from far and to one side to
  close and centred. Track 4 is in `SWISH_STATE` with `pan` 64, `volume`
  96, reverb send 30: the helper's curves set where it starts.
- Track 3 is in `MUTED`, silent since bar 24: it can play its muted 8ths
  from step 0 with nothing to set. If `verdict` wants `whisper`'s level
  for them, set `volume` at its step −2 or earlier.
- Track 2 plays until local step −0.5 in `LEFT` on G2. `verdict`'s bass
  on CELL's first hit can go on in that state (it measured, with the soft
  kick, −27 a bar, the ladder's 4). To change the state, do it after a
  note has died (decay 44, release 10: about a step and a half).
- Track 1 is the soft kit on the kick's parameters: a kick on the measure
  and the rim on step 8 need nothing set (`common.drums(..., kick="G1")`,
  kick 72 and rim 58 are what was played here).
- Level: this section's last seven bars are at −27 to −28, so `verdict`'s
  energy 4 (−27, speech band −30) begins level with them; what changes
  on the cue is the SWISH and the guitar coming back, not the loudness.
  The speech band of those seven bars is the bass alone and measured
  −30.4 to −31.3 a bar (`tools/win.py`; −34.0 in bar 28, which has no
  pickup): the ladder's 3 to 4, on one pitch. It is heard, but it is one
  note: the guitar should be in from `verdict`'s first step.

## State at the end of `verdict` (5:33, song bar 334)

Written 2026-12-19. Measured values are from the second take of the
section, `previews/verdict.wav`, and `tools/win.py` on it.

**Harmony and tonal centre.** G to the end, and the next floor named from
above. Bars 1–33: the G round on the muted guitar, a root a measure in
octave 3 (G G Ab G | G G Db G, then G G Ab G | G G and Db for five bars,
not falling). Bars 34–41: **VERDICT**, Db (Db2, Db3, Db4) for two bars,
G (G1, G2, G3) for two, and the G ringing. Bars 42–53: G and Ab, a root a
bar, then G. Bars 56–61: G2 held in the bass, G3 and Ab4 picked, and
TEARS above them in a new key: **E5, D5, C#5**. The last picked note,
Ab4 (bar 61 step 2 to step 7), sounded under the C#5 as G#4, its fifth.
From bar 62 the only pitch is C#5. First E natural in the piece; no B,
no F#. The G is never resolved to: it stops.

**Last phrase of each track.**

- 1 (the kit, soft): the groove's lub-dub, snare, dub in bars 42–49; a
  heartbeat (kick G1, steps 0 and 3) at bars 50, 52 and **54** (velocities
  62 and 42 at bar 54). Silent since bar 54 step 4.5.
- 2: `LEFT` plucks on G2 in bars 50–55 (bar 55: steps 0 and 3, the
  heart's rhythm); then `LINE`: G2 at bar 56 and bar 58 (14 steps,
  velocity 90) and **G2 at bar 60 step 0, 6 steps, velocity 80**. Silent
  from about bar 60 step 7.5.
- 3 (`CLEAN`): G3 at bars 56, 58, 60 step 0 (5 steps; 90, 90, 80) and Ab4
  at bars 57, 59, 61 step 2 (5 steps; 84, 84, 78). The last note ends at
  **bar 61 step 7**. Silent from bar 62 (release 16, about a step).
- 4 (`FAR`): E5 at bar 57 (14 steps, velocity 56), D5 at bar 59 (52),
  **C#5 at bar 61 step 0, velocity 48, held 38 steps: to `hull` bar 1
  step 6**.

**Ringing into `hull`.** The C#5 on track 4, a held note for six steps of
`hull`, then its release (70: about half a second, to roughly `hull` bar 2
step 3) and its reverb (send 112, decay 112). Nothing else: tracks 1, 2
and 3 have been silent for three bars and more. Measured: bar 62 −39.5,
bar 63 −43.8, bar 64 −46.7 (speech band a dB under each); L−R −1.8, −1.2,
−0.7. The preview stops the note at the boundary, so what rings past it
is not measured.

**Rhythmic cycles and their phase.**

- The measure: restarted at bar 42 (5:10). Measures are bars 42–43 …
  60–61, 62–63, and bar 64 is the first bar of the next: **`hull`'s bar 1
  is the second bar of a measure on this grid.** Nothing has struck the
  grid since bar 61 step 2, and nothing at all since the bass of bar 60
  was on a bar line. `hull` starts its own.
- CELL: the chug's accents in every measure of bars 1–32; the groove's
  accents and bass in bars 42–49; the bass alone in bars 50–54. In bars
  56–61 only CELL's first and third hits (steps 0 and 10 of the measure):
  the figure at its barest, as in `dragged` bars 1–2.
- TEARS: a note every 16 steps from bar 57, on the *second* bar of each
  measure: the C#5 began at bar 61 step 0. A fourth note would fall on
  `hull` bar 2.
- The heart: every bar in bars 42–49, every second bar 50–54, then the
  bass plays its rhythm once (bar 55) and it is gone.
- The lean is finished (entries at local steps 50.5, 61.5, 74.5 and
  113.5, 126.5, 143.5). THRONE was not played.

**Automated parameters at the boundary.** One line ends exactly on the
boundary (track 4 `volume`); nothing runs past it.

| Track | Parameter | Value | Note |
|---|---|---:|---|
| 1 | `volume`, `drive` | 100, 20 | the soft kit, as `surge` left it; `a_level` 40 |
| 1 | everything else | `KIT`, on the **kick's** four parameters | the last snare was at bar 49 step 0. `hull` has no track 1 |
| 2 | every key | `LINE` | set at bar 55 step 6 (`volume` 60, `a_level` 80, drive 35, release 20, no sends). For the hum `hull` must set `DRONE` (every key) |
| 3 | `volume` | 76 | `CLEAN` has 72 |
| 3 | `reverb_send` | **84** | `CLEAN` has 30 |
| 3 | everything else | `CLEAN` | set at bar 54 step 0; `delay_send` 0, `a_level` 50, filter 127 |
| 4 | `volume` | **40** | 62 for TEARS, ramped 62 → 40 over bars 62–64, ending on the boundary. `FAR` has 46 |
| 4 | `pan` | **50** | set at bar 60 step 7 (`FAR` has 64): at 64 the C#5 alone measured 5 dB heavier on the right, at 50 within 2 dB |
| 4 | everything else | `FAR` | reverb send 112. **A note is sounding** until about `hull` bar 2 step 3: change nothing but level before then |
| fx | `reverb_decay` | **112** | ramped 100 → 112 over bars 54–59 (`REVERB_VAST`) |
| fx | everything else | `FX_START` | `reverb_highpass` 24, `delay_feedback` 36 |

No bend anywhere. No delay send was used in this section.

Track 3's path through the section: `MUTED` at `volume` 114, filter 87 →
91 (bars 1–33); `NAMED` (in `08_verdict.py`: attack 14, full sustain,
release 16, `a_level` 86, drive 90, filter 68, `volume` 86, dry) at bar
33 step 6, cleaned over bars 38–40 to drive 30, `a_level` 78, filter 100,
`volume` 58; `GROOVE` with filter 72 at bar 41 step 6, opening to 77 over
bars 49–52; `CLEAN` at bar 54.

**Effects.** `FX_START` with `reverb_decay` 112. In the reverb: the three
tears and the last three measures of the clean guitar (send 84).

**Levels measured.** Row 4:29–5:10: **−26.4 dBFS, speech band −29.1,
15.0 dB under the voice** (ladder's 4: −27 and −30). Bars 1–33 −27.2 and
−29.3; the stuck Db (bars 29–32) −27.2 and −28.4; bar 33's second half
−34.8; VERDICT's Db −23.6 and −27.2, its G −22.8 and −27.2; the ringing G
−22.6 and −28.9 (bars 38–39), −26.4 and −33.9 (bars 40–41). Row
5:10–5:30: **−24.9, speech band −29.6, 16.0 under** (5 to 2). The groove
−23.0 and −28.9; bars 50–53 −25.9 and −29.5; bar 54 −26.8 and −30.4; bar
55 −28.1 and −31.4; bars 56–61 −27.4 and −30.4. Bars 62–64: −39.5,
−43.8, −46.7. Section peak −8.2 dBFS (the groove, a kick with an
accent). No clicks listed. The first bars are level with `surge`'s last
(−27.2, then −26.8).

**Heard so far, and held back.** New here: the muted guitar walking the
round, with a pickup that steps ahead; the SWISH arriving and turning;
the lean against a band that moves; VERDICT alone and named (guitar and
bass in octaves, driven, dry, 5:02); the `kneeling` groove taken apart
layer by layer; the heart's rhythm on a pitched bass; TEARS in a key
that is not the Queen's; a single note with nothing under it; the reverb
at decay 112 since `flood`. Still held back: everything listed at the end
of `surge` except VERDICT named; the hum (`DRONE`); the figure's open
shape and any true ninth; the figure at half speed; MASTS on track 4;
C# as a bass note; any drum on the ship.

**What `hull` is expected to do first.**

- Its bar 1 step 0 (5:33): the hum enters **under the ringing C#5**
  (C#1 with C#2, `DRONE`). Track 2 is in `LINE` and has been silent since
  bar 60: set `DRONE` at local step −2 or earlier; with its one-second
  attack the hum is not at level until bar 2.
- **The voice starts speaking at 5:33 and `hull`'s row is energy 3.** The
  hum is not in the speech band, and the C#5 is fading (about −47 by the
  boundary): the figure, planned from bar 3, should start sooner (bar 1
  or 2), or the first two seconds under the voice are a low note alone.
- Track 3 is `CLEAN` at `volume` 76 with reverb send 84, silent, ready:
  the first figure needs nothing set. The open figure is about 2 dB
  hotter in the speech band than the squeezed one at the same `volume`
  (`instruments.md`).
- Track 4: leave it alone until about bar 2 step 3, except its level.
  Its `volume` is 40 and its `pan` 50: for the MASTS notes set `FAR`'s 46
  (or more) and decide the pan by measurement: the C#5 of bar 9 is the
  same pitch that leaned right at pan 64.
- The reverb's decay is already 112; `reverb_highpass` is still 24.
- The G was not resolved. C#5 over the last G2 was a tritone: the hum's
  C# under the same C#5 is the first octave on the new floor.

## State at the end of `hull` (6:27, song bar 388)

Written 2026-12-19; rewritten the same day after the stage was run again
(phrase 6 had been built as B3 E4 A4; it is now B3 F#4 C#5, checked in
`song.toml`: 59, 66, 73, pickup 66). Measured values are from the third
take of the section, `previews/hull.wav`: the preview's own tables and
`./digitone.py analyze --group 1` on it (song bars: `hull` bar n is song
bar 333 + n). `tools/win.py` could not be run in this session, so there
are no speech-band figures per phrase for this take, only for the row.

**Harmony and tonal centre.** C#, a pedal: the hum (C#1 with C#2) from
bar 1 step 0 to bar 54 step 5, never moving. Above it the picked figure
at half speed, a shape a phrase (4 bars), from bar 3: open, open, minor,
open | open, b7–4–1, minor, open | open, open, minor, open | bare. Open is
C#4 G#4 D#5 (the first true ninth of the piece), minor C#4 G#4 E5,
b7–4–1 B3 F#4 C#5 with the pickup F#4 (bars 23–26: the only B and F# of
the section; in the source it is the open shape on B3), bare C#4 G#4.
Track 4: C#5, G#5, D#6 and an A#5. Pitches heard: C# D# E F# G# A# B. No
E#, no D natural, no A natural, no G.

**Last phrase of each track.**

- 1: silent for the whole section (last hit `verdict` bar 54).
- 2 (`DRONE`): one pair of notes, C#1 (velocity 64) and C#2 (60), held
  from bar 1 step 0 and **let go at bar 54 step 5**. Release 64: about
  half a second, so it is over about one step into `sails`.
- 3 (`CLEAN`): phrase 13, bars 51–54: C#4 at bar 51 step 0 (10 steps,
  velocity 96), G#4 at bar 52 step 4 (10 steps, 78), no top note, and
  **the pickup G#4 at bar 54 step 4, 4 steps, velocity 82, ending on the
  boundary**. Phrase 12 before it (bars 47–50) was the whole open figure.
- 4: the stub, A#5 at bar 49 step 0 (1.5 steps, dry). Before it the masts:
  C#5 bar 9, G#5 bar 21, D#6 bar 37, each 14 steps in `FAR`. Silent since
  bar 49 step 2.

**Ringing into `sails`.** The guitar's pickup G#4 ends exactly on the
boundary (release 16, about a step) and its reverb (send 100, decay 112)
rings on. The hum's release ends about a step in. Nothing held. Measured
after the last bar: −47.7 dBFS (the preview stops there).

**Rhythmic cycles and their phase.**

- The phrase: 32 steps, started at bar 3. Bars 51–54 are phrase 13, so
  **`sails` bar 1 step 0 is the start of a phrase and of a measure**: the
  grid carries straight on.
- CELL at half speed: hits at steps 0, 12, 20 of the phrase and the
  pickup at 28. At full speed again in `sails`, the pickup of bar 54 step
  4 is where the slow pickup falls; the fast figure's own pickup (step 14
  of a measure, bar 54 step 6) was not played.
- The shapes: a cycle of four phrases (open, x, minor, open), three times,
  and a thirteenth. The second hit's velocity: a cycle of three (78, 88,
  84).
- The far notes: step 16 of phrases 2, 5, 9 and 12 (bars 9, 21, 37, 49).
  Nothing is due at the boundary.
- The hum's breath (`volume`, 12 bars a cycle) made four cycles, bars
  1–48, and stopped at its low point.

**Automated parameters at the boundary.** Nothing is moving; the last
lines end at bar 53 (track 3 `a_level`) and bar 54 step 0 (track 3
`amp_decay`).

| Track | Parameter | Value | Note |
|---|---|---:|---|
| 1 | everything | as `verdict` left it | the soft kit (`KIT`, `volume` 100, drive 20) on the kick's parameters; untouched here |
| 2 | `volume` | **46** | `DRONE` has 64; breathed 46 ↔ 56, at 46 since bar 49 |
| 2 | `a_level` | **66** | `DRONE` has 56; ramped over bars 35–49 |
| 2 | everything else | `DRONE` | attack 100 (a second), release 64. For a line, set `LINE` (every key) once the release is over: `sails` step 1 or later, or accept setting it at step −0.5 inside the release (not tried) |
| 3 | `volume` | **68** | `CLEAN` has 72. At 80 the row was 3 dB too hot in the speech band |
| 3 | `reverb_send` | **100** | `CLEAN` has 30 |
| 3 | `amp_decay` | 70 | `CLEAN`'s; it was 84 for the slow figure until bar 51 |
| 3 | `a_level` | 50 | `CLEAN`'s; 64 at bar 38 |
| 3 | everything else | `CLEAN` | |
| 4 | every key | `FAR` | set at bar 50 step 0: `volume` 46, `pan` 64, reverb send 112 |
| fx | `reverb_decay` | 112 | unchanged |
| fx | everything else | `FX_START` | |

No bend. No delay send.

**Effects.** `FX_START` with `reverb_decay` 112 (`REVERB_VAST`). The
reverb holds the guitar (send 100) and the masts (112). The delay was not
used.

**Levels measured** (third take). Row 5:33–6:27: **−27.2 dBFS, speech
band −30.9, 17.4 dB under the voice** (ladder's 3: −28 and −31). Peak
−14.4. No problems listed. By phrase, the level of everything: −26.4,
−26.7, −27.8, −27.2, −26.2, **−28.7 (phrase 6, the b7–4–1)**, −27.5,
−26.8, −27.0, −27.3, −27.2, −27.5, −28.8 (the last, thinning: its bars
53–54 are −30.5 and −30.3). Phrase 6 is the quietest whole phrase, 1 to
2 dB under its neighbours: its root B3 is lower, it has no C#3, and it
falls on a low point of the hum's breath (bar 25). No single bar is
above −24.9 (bar 19) or below −30.5. Bars 1–2: −26.7 and −27.6, against
`verdict`'s last bars at −40 to −47: the step up at 5:33 is the cue.
From the second take, not measured again (the notes of phrase 6 apart,
nothing changed): by phrase the speech band was −30.0 to −32.2, bars
53–54 −33.9 and −33.7. The masts' pans (44, 84, 30) and the stub's (96)
do not show in left-minus-right (under 1 dB): what is recorded of them
is mostly reverb.

**Heard so far, and held back.** New here: the hum; C# as a floor; the
figure open (a true ninth) and at half speed; its minor and b7–4–1
shapes; MASTS as three far notes rising by fifths; the stub; a section
with nothing on track 1. Still held back: everything listed at the end
of `verdict` except those; the figure at full speed in C#; the running
arpeggio; the sail figure (the fourth C#5–F#5 as a melody: F# has only
been heard as F#4, the middle note and the pickup of the b7–4–1 shape,
bars 24, 25 and 26; F#5 has not been heard); the 1–4–b7 shape (C#4 F#4
B4: not used here); A natural; the major third E#; the
bass as a line on C#; any drum on the ship; the delay.

**What `sails` is expected to do first.**

- Its bar 1 step 0 (6:27): the arpeggio starts on the step, on C#4. The
  pickup G#4 of bar 54 step 4 leads to it. Track 3 needs nothing set for
  it to sound, but **its `volume` is 68 and reverb send 100**: the
  running arpeggio has about four times the notes of the slow figure, so
  measure before keeping either (the palette's arpeggio was −29.8 in the
  speech band at `volume` 72 with send 30).
- Track 2: the hum has stopped. For the soft line (C#2 on CELL's first
  and third hits) set `LINE` with a level chosen by measurement; `LINE`
  on C#2 is expected 2 to 3 dB weaker in the speech band than on G2
  (`instruments.md`). If `sails` wants the hum under its first bars
  instead, it has to strike it again (one-second attack).
- Track 4 is `FAR` and silent, centred: ready for the sail figure at bar
  5. The pitch C#5 leaned right at `pan` 64 in `verdict`.
- Track 1 has been silent since 5:22 and is in the soft kit on the
  kick's parameters; the plan's soft kick from bar 9 can use it as it is
  or set `KNOCK` (every key) first.

## State at the end of `sails` (7:10, song bar 431)

Written 2026-12-19. Measured values are from the third take of the
section, `previews/sails.wav` (song bars: `sails` bar n is song bar
387 + n). The only "problem" the preview lists is in `hull`'s bars
386–387 (a silent bar 386 in this recording, then the step up at
387); `sails` bar 1 is −28.5, no hole at the cue.

**Harmony and tonal centre.** C#, a pedal. Track 3 runs the 8th-note
arpeggio through the shape of the measure, a shape a phrase: open
(bars 1–8, C#4 G#4 D#5), 1–4–b7 (9–12, C#4 F#4 B4), open (13–16),
1–5–3 (17–24, C#4 G#4 E#5 — the piece's first major third, eight
bars), 1–4–b7 (25–28), open (29–32), 1–5–b3 (33–36, C#4 G#4 E5),
open thinning (37–43). Track 4: the sail figure C#5–F#5 at bars 5,
14 and 25, the last answered by G#5–D#6 at bar 27. Track 2: C#2 on
CELL's first and third hits (bars 3–38), then the hum (C#1 with
C#2) from bar 40. Pitches heard: C# D# E E# F# G# B (plus D2 as
the kick's body). No A natural, no G natural, no D natural as a
pitch; no pitch above D#6.

**Last phrase of each track.**

- 1 (`KNOCK`): the soft knock on the measure's first bar line, bars
  9, 11, …, 35 (D2, length 1.5, velocities 96/92/94, 6 quieter from
  bar 29). **Last hit bar 35; silent since.** `volume` ramped
  112 → 100 over bars 29–36.
- 2 (`DRONE`, `volume` 50, `a_level` 56): the hum, C#1 (velocity 64)
  and C#2 (60), struck bar 40, held 24 steps — **let go at bar 43
  step 0**, its release (64, about 4 steps) running into `list`'s
  first half-bar. The line before it was `LINE` (set at `sails`
  step 3, after the old hum's release); its last note is bar 38
  step 10, length 1, so the hum state could be set at bar 39
  step 6.
- 3 (`CLEAN`): bars 41–42 the plain open figure; **bar 43: the
  first two hits only** (C#4 step 0, G#4 step 6, both length 5,
  velocities about 88 and 77, no pickup, no top note). The second
  hit is still held 3 steps into `list` (release about a step more).
  `volume` 72 (raised from `hull`'s 68 at step −2), reverb send
  100, `a_level` ramped 50 → 42 over bars 30–40, `amp_decay` 70,
  everything else `CLEAN`.
- 4 (`FAR`): silent since the answer's D#6 ended at bar 29 step 0.
  `volume` 46, reverb send 112, **`pan` 48** (the third sail's pan;
  the answer kept it — there is no silent step between the two
  figures in which to move it).

**Ringing into `list`.** The guitar's G#4 (to `list` step ~4) and
the hum's release (to `list` step ~4). Nothing held past that.
Nothing is moving: every ramp ended by bar 40.

**Rhythmic cycles and their phase.**

- The measure grid: `sails` bar 1 step 0 was a measure start, but
  the section is **43 bars (odd) — `list` bar 1 step 0 is the
  second bar of a measure** (step 8 of the measure). `list`'s
  figure on CELL continues from there, as `hull`'s did.
- The arpeggio's velocity runs a cycle of three (1.0, 0.95, 0.98)
  by measure; the bass line's second hit is a shade softer every
  fourth measure. The shapes change by phrase, as above.
- The sail figure falls at bars 5, 14 and 25 (not a regular cycle:
  nine bars, then eleven). Nothing is due at the boundary.

**Automated parameters at the boundary.** Nothing moving.

| Track | Parameter | Value | Note |
|---|---|---:|---|
| 1 | everything | `KNOCK` | `volume` 100 (ramped from 112); silent since bar 35 |
| 2 | `volume` | **50** | `DRONE` has 64; the return is a settling, not a swell |
| 2 | everything else | `DRONE` | attack 100 (a second), release 64; struck bar 40, let go bar 43 step 0 |
| 3 | `volume` | 72 | `CLEAN`'s; `hull` left 68 |
| 3 | `reverb_send` | 100 | `CLEAN` has 30 |
| 3 | `a_level` | 42 | ramped down over bars 30–40 |
| 3 | everything else | `CLEAN` | `amp_decay` 70, release 16 |
| 4 | every key | `FAR` | `volume` 46, `pan` 48, reverb send 112 |
| fx | `reverb_decay` | 112 | unchanged |
| fx | everything else | `FX_START` | `delay_feedback` 36 |

No bend. No delay send used.

**Levels measured** (third take). Row 6:27–7:10: **−27.8 dBFS,
speech band −29.9, 15.2 dB under the voice** (ladder's 4: −27 and
−30; `hull`'s 3 was −27.2 and −30.9). Peak −14.0 (section table;
−13.2 for the preview file). No clicks listed. By bar: −25.9 to
−31.0; the recession shows in bars 421–426 (−28.2 to −31.0), and
the returning hum lifts the low band in bars 427–430 (9.0 against
−10 to −14 before) without lifting the row above its neighbours.

**Heard so far, and held back.** New here: the figure at full speed
as a continuous arpeggio; the 1–4–b7 shape (C#4 F#4 B4); the major
third E#5; the sail figure C#5–F#5 as a melody and its answer
G#5–D#6; the bass as a soft line on C#; the first drum on the ship.
Still held back: A natural, the 1–5–b3 shape in `list`'s bars
28–55 (heard here bars 33–36), the delay, the limp.

**What `list` is expected to do first.**

- Its bar 1 step 0 (7:10) is the second bar of a measure: the
  plain open figure continues. Track 3 needs nothing set for it to
  sound, but its `volume` is 72 and reverb send 100 and the G#4 of
  `sails` bar 43 rings into its first half-bar; the hum's release
  does too (both over by about `list` step 4).
- The hum is back and held; `list` keeps it (energy 3) and ends it
  at bar 60. Track 2 needs nothing set until then.
- Track 1 is `KNOCK` at `volume` 100, silent since `sails` bar 35;
  the plan's puffs (soft `tick`) come from bar 2, the soft kick
  from bar 28.
- Track 4 is `FAR` at `pan` 48 and silent; first note (a MASTS
  G#5) is at bar 50.

## State at the end of `list` (8:11, song bar 492)

Written 2026-12-19. Measured values are from the first take of the
section, `previews/list.wav` (song bars: `list` bar n is song bar
430 + n). The build has no PROBLEM lines and the preview lists no
problems.

**Harmony and tonal centre.** C#, a pedal, as in `sails`. The open
figure (C#4 G#4 D#5) every measure at full speed, except the limps
(bars 2–5, 10–13, 18–21: first two hits only) and the 1–5–b3 shape
(C#4 G#4 E5) in bars 32–35 and 48–51, one phrase in every four of the
steady part. Bar 1 carries only the third hit and the pickup of
`sails`'s last measure. Track 4: one MASTS G#5 at bar 50. Track 2:
the hum, C#1 with C#2. Track 1: C5 puffs, then D2 kicks. Pitches
heard: C# D# E G# (plus C5 and D2 on track 1). No A natural, no F#,
no E#; no pitch above G#5.

**Last phrase of each track.**

- 1 (`KNOCK`): the soft knock on the measure's first bar line, bars
  28, 30, …, 60 (D2, length 1.5, velocities 94/90/92). **Last hit
  bar 60 step 0; bar 61 silent.** State set at bar 25, `volume` 102
  set at bar 26 (a shade under `KNOCK`'s 112). Before that the
  puffs: `TICK` at volume 58, C5 length 1.5, velocities 52 and 44,
  on both bar lines of bars 6–7, 14–15 and 22–23.
- 2 (`DRONE`): the hum, C#1 (velocity 64) and C#2 (60), struck at
  step 0 — `sails` let the old hum go on this step, so it is struck
  again here. Held **to bar 60 step 0**, its release running into
  bars 60–61. `volume` ramped 50 → 46 over bars 1–56.
- 3 (`CLEAN`): the figure, `volume` 72, `a_level` 42, `amp_decay`
  70, reverb send ramped 100 → 30 over bars 56–61 (value 30 held
  from bar 61 step 0). **Bars 60–61: first two hits only** (C#4
  step 0, G#4 step 6, both ring 4, velocities about 87 and 76, no
  pickup). No bend, `pan` 64 (restored after the last limp).
- 4 (`FAR`): silent since the G#5 (bar 50, length 14, velocity 54).
  `volume` 46, **`pan` 80** (set four steps before bar 50), reverb
  send ramped 112 → 30 over bars 56–61.

**Ringing into `winches`.** The hum's release (bars 60–61), the
last figure notes (ring 4 plus release into bar 61), and the last
kick's release. Nothing is moving: every ramp ended by bar 61
step 0. No bend. No delay send used.

**Rhythmic cycles and their phase.**

- The measure grid: `sails` was 43 bars (odd), so `list` bar 1
  step 0 is the second bar of a measure; **measures start on even
  bars** (2–3, 4–5, …, 60–61). Bar 61 is the second bar of the
  last measure, so `winches` bar 1 is the *first* bar of a
  measure on this grid — unless `winches` starts its own, as
  `sails` did after `hull`. The kick is on every measure's first bar line, bars
  28–60; the figure is on every measure throughout.
- The limps are measure-aligned: bars 2–5, 10–13 and 18–21 (third
  hit out; bend to −0.12 and `pan` 64 → 42, 88, 42 over the limp's
  first bar; both restored over the correction measure's first
  bar, bars 6, 14, 22). The plan's starts 2, 11 and 19 are the
  bars carrying the first dropped third hit; 11 and 19 are second
  bars of their measures, so the limps here start one bar earlier
  and stay on the grid.
- Velocity cycle of three by measure (1.0, 0.95, 0.98); the
  pickup is dropped in measures m5, m10, m12, m17, m22 and m27
  (m0 = bars 2–3).

**Automated parameters at the boundary.** Nothing moving.

| Track | Parameter | Value | Note |
|---|---|---:|---|
| 1 | everything | `KNOCK` | `volume` 102; last hit bar 60 step 0 |
| 2 | `volume` | **46** | `DRONE` has 64; ramped 50 → 46 bars 1–56 |
| 2 | everything else | `DRONE` | attack 100 (a second), release 64; let go bar 60 step 0 |
| 3 | `volume` | 72 | `CLEAN`'s |
| 3 | `reverb_send` | 30 | ramped 100 → 30, bars 56–61 |
| 3 | `a_level` | 42 | `amp_decay` 70, release 16, `pan` 64, no bend |
| 4 | every key | `FAR` | `volume` 46, `pan` 80, reverb send 30 |
| fx | `reverb_decay` | 48 | ramped 112 → 48, bars 56–61 (`REVERB_ROOM`) |
| fx | everything else | `FX_START` | `delay_feedback` 36 |

**Levels measured** (first take). Row 7:10–7:37: **−27.1 dBFS,
speech band −30.0, 16.4 dB under the voice** (ladder's 3: −28 and
−31). Row 7:37–8:05: **−26.7, speech band −29.4, 15.7 under**
(ladder's 3: −28 and −31). Peak −12.6 dBFS. No clicks listed. By
four bars from 433 to 485: −26.5 to −27.6; the last chunk (489)
−29.5, which includes the first bar of `winches`. The air band is
−28 to −22 in the puff bars (the tick's hiss) and −60.3 once the
kick is in; left-minus-right reaches ±2 dB in the limp bars (the
pan drifts) and stays within ±0.6 in the steady part.

**Heard so far, and held back.** New here: the limp (a missing
third hit, a quarter-tone sag, a pan drift, corrected late with
two puffs); the first plainly regular part of the ship (whole
figure, kick on the measure, 28 bars); the E natural of 1–5–b3 in
the steady part; the room shrinking inside. Still held back: A
natural, F# (the sail figure), the delay, and the major third
(sails' E# only).

**What `winches` is expected to do first.**

- Its bar 1 is the first bar of a measure on `list`'s grid (bar 61
  was the second bar of the last measure) if the grid is kept; the
  plan starts its own work pattern there.
- Track 1 is `KNOCK` at `volume` 102, silent in bar 61; the plan
  changes it to `tick` (CELL clicks, no reverb send).
- Track 2 is `DRONE` at `volume` 46, let go at bar 60 step 0; the
  plan changes it to `line`, walking two notes a measure.
- Track 3 is `CLEAN` with reverb send already at 30, but still
  `amp_decay` 70 (ring 5 in the figure): the plan's dry 8ths
  with no ring need the attack/decay set while it is silent.
- Track 4 is `FAR` at `pan` 80, reverb send 30, silent since bar
  50; the plan brings it back at bar 47 of `winches`.
- The reverb is small (`reverb_decay` 48, held); no ramp is
  running into the section.
