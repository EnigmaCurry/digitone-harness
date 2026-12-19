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
