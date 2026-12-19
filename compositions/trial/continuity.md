# Slack Water: continuity

What each section leaves for the next. "Measured" is from a recording; the
rest is what the score does, by design.

## State at the end of `sluice` (song bar 12, step 192)

**Harmony and tonal centre.** G. The last two bars (11-12) are P2, the dark
chord (Eb4 G4 A4), with F1 on step 10 of the bass. `current` bar 1 is P1
(D4) with G in the bass: the Eb falls back to D across the boundary. E has
sounded only on track 4 (E6); tracks 2 and 3 have not played E.

**Last phrase of each track.**

- Track 1: heartbeat in every bar, G1 at step 0 (velocity 110 since bar 9)
  and the low note at step 10. Bar 12: G1 step 0 length 3, F1 step 10
  length 4, velocity 94. It has never played step 4, 8 or 12.
- Track 2: all four onsets of `TIDE4` (steps 0, 3, 6, 8: G4 Bb4 A4 D5),
  bar-aligned, in every bar from 7 to 12, length 2, velocities at 0.82 of
  the motif's (about 79, 66, 72, 92 with differences of up to 4; the D5 is
  always 92). Bars 11 and 12 have no ghost ticks. **Step 12 and steps 9 to
  15 other than the two ghosts (bar 8 step 11, bar 10 step 14) have never
  had a played tick.**
- Track 3: G4 and A4 held since bar 3; the moving voice is Eb4 from bar 11,
  released one step before the boundary (local step 191).
- Track 4: E6 at bar 11 step 12, 12 steps long, velocity 62, ending at bar
  12 step 8. (The first was at bar 7 step 12, velocity 56.)

**Notes that ring into `current`.**

- Track 3, G4 and A4: one note struck at `sluice` bar 3, ending at
  `current` local step 47, one step before `current` bar 4. `current` must
  not strike G4 or A4 on track 3 before step 47. To hold them longer,
  change `HELD_INTO_CURRENT` in `sections/01_sluice.py` (and say so). They
  are two of the voices in use for those three bars.
- Track 3, Eb4: its release (`amp_release` 50) rings a little past the
  boundary under `current`'s D4.
- Track 4: nothing held; the reverb tail of the E6 that ended four beats
  earlier. Measured: -41 dBFS RMS in the bars after the section's last bar
  (all tails together).
- Track 1: the F1 of bar 12 step 10 ends at step 14.

**Rhythmic cycles and their phase.** Everything is bar-aligned, 16 steps.
The tick figure starts on step 0 of every bar; the heartbeat on steps 0 and
10. No 12-step cell is running: `current` starts it at its bar 1 step 0,
phase 0. The harmony has gone P1 x4, P2 x2, P1 x2, P2 x2 (bars 3 to 12);
`current`'s four-bar cycle (P1 x3, P2) starts fresh at its bar 1.

**Automated parameters at the boundary.**

| Parameter | Value | Moving? |
|---|---|---|
| fx `pattern_volume` | 116 since the final review (set at step 0 by `pin_levels`; it was 127). Read 116 for the 127 in the tables of `current` and `eddies` below | no |
| T2 `delay_send` | 20 (was 36 in bars 1-2, ramped down over bars 3-6) | no, at rest since bar 7 |
| T3 `filter_freq` | 70 (from 62, one line from bar 3) | ends at local step 191; free from `current` step 0 |
| T3 `a_level` | 45 (a swell to 62 from bar 11 step 2, back by bar 12 step 14) | no, at rest since step 190 |

Nothing else has been automated. In particular, at their `common.py`
starting values and untouched: track 1 `lfo1_depth` 64, `drive` 20,
`amp_decay` 80; track 2 `mix` 127, `filter_base` 60, `amp_decay` 26,
`amp_release` 8, `volume` 117, `reverb_send` 10, `pan` 64; track 3
`chorus_send` 0, `reverb_send` 30; track 4 everything (`VOICE_FAR`). No
gesture of `sluice` crosses the boundary.

**Effects.** As set in `common.py`: delay 3 steps, feedback 30, mix 100,
width centred; reverb decay 62, mix 100, lowpass 60. Not moved.

**What has been heard.** The thud and its limp (G, and F under the dark
chord). The bar-aligned 3+3+2 tick figure, assembled one onset at a time
and then complete for six bars. Echoes of the ticks at 3 and 6 steps, more
present in the first bars. The pad on D and on Eb, with one small swell
(peak 62). The lone E6 twice against Eb4.

**Still held back.** Any pitch in the ticks (process A is at 0). The kick's
pitch drop and beats 2, 3, 4. A tick on step 12. The motif's fifth note on
tracks 2 and 3. Track 4 below E6, its echoes (`delay_send` 0), any pan off
centre, chorus, a full-size swell (85), bass Bb and C, reverb or delay
movement, the pad filter above 70.

**Measured (second take, `previews/sluice.wav`).** RMS rises from -28.4
dBFS (bar 1, thud alone) to -23.3 (bar 12); bar peaks -19.3 (bar 1), -13.7
to -12.4 (bars 2-6), -11.8 to -10.7 (bars 7-12). Low band steady at 12.6 to
14.1 (1.5 lower in bars 6 and 10, where the limp is softened). Mid band
-10.9 without the pad, 8.8 at its entry in bar 3, 14.5 by bar 12. High and
air bands follow the number of ticks (-1.8, about 1.5, 3, 4.5). Stereo
balance within 0.2 dB of centre.

**What `current` is expected to do first.** At its bar 1 step 0: thud on
G1 (and now also step 8), the first tick of the 12-step cell, D4 on the
pad's moving voice (the held G4 and A4 are still sounding: do not restrike
before step 47). The first audible difference from `sluice` is by design
the tick at step 12 of bar 1 (the cell restarting) and the thud on step 8.
Begin process A (now `tick_line(sec, 0, 0.5, 0, sec.steps)`) and the `lfo1_depth` and
`drive` ramps from step 0; all of those parameters are free. Tick
velocities here were 0.82 of the motif's: full `TIDE4` velocities in
`current` are a step up, though measured velocity moves the noise tick's
level only slightly (see `progress.md`). Track 4 is silent in `current`
until its last beat.

## State at the end of `current` (song bar 28, step 448; local step 256)

**Harmony and tonal centre.** G. The four-bar cycle P1 P1 P1 P2 ran four
times; the last bar (16) is P2, the dark chord (Eb4 G4 A4), with F1 on step
10 of the bass. `eddies` bar 1 returns to P1 and G. Eb has sounded one bar
in four. Tracks 2 and 3 have still not played E; the bass has played only G
and F.

**Last phrase of each track.**

- Track 1: from bar 5, G1 on steps 0, 4, 8, 12 (velocities 98, 88, 94, 88
  from bar 8 on; beats 2 and 4 rose from 72 over bars 5-8) and the limp on
  step 10 (G1 velocity 82, length 2; 74 in the bar before a dark bar; F1
  velocity 90 in dark bars). Bar 16: steps 0, 4, 8 and F1 on step 10,
  length 4, **no beat 4**: step 12 is empty. Ghost kicks (G1, step 14,
  length 1) in bars 11 and 14 only. These velocities are about 14 below
  `common.kick`'s on purpose (see "Measured").
- Track 2: `TIDE4` every 12 steps from local step 0, never reset: 21 whole
  cells (numbers 0 to 20) and the first 4 steps of cell 21, which starts at
  local step 252: G4 at 252, Bb4 at 255. Velocities are the motif's (level
  1.0 since cell 8), the D5 always 112, the others varied by -4 to +3; the
  G4 of every fourth cell (0, 4, ... 20: the ones that start on a
  downbeat) has +8. Left out: the Bb4 of cell 13 (bar 10 step 15) and the
  G4 of cell 18 (bar 14 step 8). Ghost D5s (length 1, velocity 36 and 40)
  on cell step 11 of cells 10 and 17 (bar 9 step 3, bar 14 step 7).
- Track 3: moving voice D4 for three bars, Eb4 for one, four times; the
  last Eb4 ends at local step 255. G4 and A4 were struck again at bar 4
  (velocity 88) and are still held.
- Track 4: silent until bar 16 step 12, then one note (added by the
  transitions stage): D5, 3 steps, velocity 60, at `VOICE_FAR` and centre,
  ending at local step 255. Measured: -30 dBFS at D5 on those steps (the
  pad's G4 is at -28), -36 falling to -43 on the first four steps of
  `eddies`.

**Notes that ring into `eddies`.**

- Track 3, G4 and A4: one note struck at `current` bar 4, ending at
  `eddies` local step 27, one step before beat 4 of its bar 2, where
  `eddies` strikes them again. (Changed by the `eddies` stage: it was step
  31. `HELD_INTO_EDDIES` in `sections/02_current.py` sets it.) Measured at
  the restrike in `current` bar 4: the mid band falls 1.4 dB for that one
  bar (14.2 to 12.8) and is back in the next.
- Track 3, Eb4: its release rings a little past the boundary.
- Track 1: the F1 of bar 16 step 10 ends at step 14; nothing after it.
- Track 2: the Bb4 tick at local step 255 (length 2) crosses the boundary
  by one step, and its echoes fall on `eddies` steps 2 and 5.
- Track 4, D5: ended at local step 255; its release (`amp_release` 40,
  about 2.5 steps) and its reverb cross the boundary. `eddies` must not
  change track 4's sound before its step 8 (it does so on step 8).

**Rhythmic cycles and their phase.**

- Tick cell, 12 steps: at the boundary it is **4 steps into cell 21**.
  `eddies` continues it: A4 on its local step 2, D5 on step 4, and the next
  cell (22) starts on local step 8. Cells then start at 8 + 12k; the first
  to start on a downbeat is cell 24, at `eddies` bar 3 step 0. If `eddies`
  keeps the lean on the G4 of cells that meet the bar line, those are the
  cells whose number is divisible by 4, counting on from 22.
- Kick, 16 steps, bar-aligned. Harmony, 4 bars, ended a cycle exactly at
  the boundary. The 20-step accent cycle has not started.

**Automated parameters at the boundary.**

| Parameter | Value | Moving? |
|---|---|---|
| T1 `lfo1_depth` | 76 | no, at rest since bar 9 |
| T1 `drive` | 70 (not the 90 of `KICK_ON`) | no, at rest since bar 9 |
| T1 `amp_decay` | 66 | no, at rest since bar 9 |
| T2 `mix` | 105.1 (`tick_at(1/3)`) | process A: its line ends exactly at local step 256; `eddies` continues from its step 0. One curve over both sections (`common.tick_line`): no corner here |
| T2 `filter_base` | 40 | the same |
| T2 `amp_decay` | 33.33 | the same |
| T2 `amp_release` | 12.67 | the same |
| T2 `volume` | 105.33 | the same |
| T2 `reverb_send` | 18 (from 10) | ends at local step 255; free |
| T2 `delay_send` | 20 | not touched here |
| T3 `filter_freq` | 78 (from 70) | ends at local step 255; free |
| T3 `a_level` | 45 (swells to 58, 63, 67, 71 in bars 4, 8, 12, 16) | at rest since bar 16 step 15 |
| fx `reverb_decay` | 70 (from 62) | ends at local step 255; free |
| fx `pattern_volume` | 127 | no |

Untouched and at their `common.py` values: track 2 `pan` 64, `a_level` 95;
track 3 `chorus_send` 0, `reverb_send` 30, `amp_release` 50; track 4
everything (`VOICE_FAR`: `eddies` must move it to `VOICE_MID` before its
first note in bar 3; it is silent, so that can be done at once); fx
`delay_feedback` 30, `delay_width` 64, `reverb_mix` 100, `reverb_lowpass`
60. No gesture of `current` crosses the boundary; the process A lines end
on it.

**Effects.** Delay 3 steps, feedback 30, centred. Reverb decay 70, mix 100,
lowpass 60.

**What has been heard.** Everything in `sluice`, and: the thud with a pitch
drop, then four beats; the tick figure as a 12-step cell that meets the bar
line every third bar; the first ticks on steps 9 to 15; swells up to 71; a
ghost kick on step 14 twice; one bar without beat 4 (the last), and in
that beat the far voice once, on D5. By design
the ticks are still noise with at most a suspicion of pitch (process A at
1/3; not measured in this section, see `progress.md`).

**Still held back.** The motif's fifth note on tracks 2 and 3. Track 4
at any distance but far (one far D5 since `sluice`), its echoes. Any
pan off centre, chorus, `delay_feedback` above 30, a full swell (85), bass
Bb and C, the kick at full velocity (about 14 more) and the last 20 of
`drive`, the pad filter above 78, the 20-step accent cycle.

**Measured (final takes: `previews/bars-1-28.wav`, bars 1 to 28 with the
held pad notes sounding; `previews/current.wav`, the section with two bars
of lead-in).** RMS -23.4 dBFS in bar 1 (the same as `sluice`'s last bar),
rising without a step back to -20.8 by bar 9 and within 0.2 dB of that to
bar 15; bar 16 is -21.1 (no beat 4). Bar peaks -10.2 to -9.4 in bars 1-5,
-9.1 to -7.1 after; the highest are single bars (6, 7, 12 or 15, different
on each take) where a noise tick meets a kick. Low band 14.9 rising to 18.0
at bar 9, flat after, 17.3 in bar 16. Mid band 13.8 to 15.8. Stereo within
0.1 dB of centre. 122 clicks listed for bars 1 to 28, which is exactly the
number of ticks played (36 in `sluice`, 86 here).

**Measured again in the transitions stage (`previews/bars-16-36.wav`, song
bars 16 to 36, the held pair sounding, with the far D5 and process A as
one curve).** RMS in bars 21 to 28 -20.9 to -20.7, bar 28 -20.9, `eddies`
bar 1 -20.8, bar 2 -20.7, bar 3 -20.3. Mid band 15.4 (bar 28), 15.7, 14.8,
16.2. Low band 17.4, 18.0, 19.1 (the Bb), 18.7. No step at the boundary.

**What `eddies` is expected to do first.** Bar 1 step 0: the full kick
pattern again (beat 4 returns), D4 on the pad (not G4 or A4 before step
27), the cell continuing at phase 4 (A4 on step 2). Continue process A
with `tick_line(sec, 0.5, 1, 0, sec.bar(17))`. Start the 20-step accent
cycle at step 0. Track 4's first note, D5, belongs on bar 3 step 0, where
cell 24 and the bar line meet: the place the missing beat 4 of `current`
bar 16 pointed at. The kick is the anchor in `eddies`; if it is to be
louder than here (energy 6 against 4), raise its velocities on one line
over the first bars, not in a step at the boundary.

## State at the end of `eddies` (song bar 48, step 768; local step 320)

**Harmony and tonal centre.** G, on its dark side. The four-bar cycle P1 P1
P2 P2 ran three and a half times; from bar 15 the pad's moving voice is Eb4
and it does not go back: six bars of P2 (15-20), the longest Eb in the
piece. The bass's step 10 went G, Bb, F, F four times, then F in bars 17,
18, 19; bar 20 has no bass note. Bb was in the bass in bars 2, 6, 10, 14
and nowhere else. Tracks 2 and 3 have still not played E, and track 4 has
played only D5, C5, A4, G4 here. `slack` has neither Eb nor E.

**Last phrase of each track.**

- Track 1: G1 on steps 0, 4, 8, 12 and the bass note on step 10 in every
  bar to bar 18, with no variation (velocities 106, 96, 102, 96 from bar 6;
  103, 93, 99 in bar 17; 99, 89, 95 in bar 18). Bar 19: steps 0 and 8 (96,
  92) and F1 on step 10, length 5, velocity 84: the last bass note. Bar 20:
  G1 on step 0, length 3, velocity 96: **the last kick until `turn`**.
- Track 2: the 12-step cell, never reset: the last two notes of cell 21
  (A4 on step 2, D5 on step 4), then cells 22 to 47 complete, starting at
  local steps 8 + 12k. The last, cell 47: G4 at 308, Bb4 at 311, A4 at 314,
  D5 at 316 (length 3; the other notes are length 2), ending on the last
  step. Left out: the Bb4 of cell 26 (bar 4 step 11), the G4 of cell 31
  (bar 8 step 4), the D5 of cell 34 (bar 11 step 0, played by track 4
  instead), the Bb4 of cell 38 (bar 13 step 11). Ghost D5s on cell step 11
  of cells 29 and 36 (bar 7 step 7, bar 12 step 11). Velocities: the
  motif's, scaled from 1.0 at bar 5 down to 0.84 at bar 17 and after, plus
  the accent cycle (below), plus 8 on the G4 of cells that start on a
  downbeat, plus -2 to +2. Bars 17-20 are complete cells, nothing left out.
- Track 3: the moving voice was D4 in bars 13-14 and is Eb4 from bar 15
  step 0 to local step 319 (one note). G4 and A4 were struck again at bar 2
  step 12 (velocity 88) and are still held.
- Track 4: D5 at bar 20 step 12 (local 316), velocity 66 (76 before the
  transitions stage), in unison with
  the tune's last D5, still held. Before it: "ebb" at half speed from bar
  15 (D5, C5, A4, and G4 through bar 17), then silence in bars 18 and 19.

**Notes that ring into `slack`.**

- Track 4, D5: ends at `slack` local step 32 (the end of its bar 2), as
  arrangement.md asks. `LAST_D_INTO_SLACK` in `sections/03_eddies.py`.
- Track 3, G4 and A4: one note struck at `eddies` bar 2, ending at `slack`
  local step 144, which is bar 10 step 0, where arrangement.md releases the
  pad. `slack` must not strike G4 or A4 on track 3 before then; to end them
  elsewhere change `HELD_INTO_SLACK` in `sections/03_eddies.py` (and say
  so). **This pair is the whole of `slack`'s pad (P0), and it is already
  sounding: `slack` writes no pad notes unless it wants a restrike.**
- Track 3, Eb4: ends at local step 319; its release rings a little past
  the boundary.
- Track 2, D5 at 316: ends at 319. Its echoes (track 2 `delay_send` 48,
  `delay_feedback` 45) fall on local step 319 and on `slack` steps 2, 5, 8
  and on, each weaker; the later echoes of the A4 (314) fall on `slack`
  steps 0 and 3, and the third echo of the Bb4 (311) on step 0.
- Track 1: the G1 of bar 20 step 0 is long over.

**Rhythmic cycles and their phase at the boundary.**

- Tick cell, 12 steps: **phase 0**. Cell 47 ended on the last step, so a
  statement begins on `slack` bar 1 step 0 (576 steps since `current` bar 1
  is 48 cells). `slack` plays it at half speed (24 steps).
- Accent cycle, 20 steps, from `eddies` step 0: also at phase 0 (16 cycles).
  The offsets by beat of the five-beat cycle were +14, -10, -2, +8, -16 at
  full depth from bar 9 (0.3 of that at bar 1). `slack` need not continue
  it; if it does, it starts a cycle at its step 0.
- Kick, 16 steps: stopped. Its last note was bar 20 step 0.
- All three cycles started together once, at bar 6 step 0, and would again
  at `slack` bar 1 step 0, where only the cell goes on.
- Harmony: the four-bar cycle is broken (it should have turned to P1 at bar
  17 and did not).

**Automated parameters at the boundary.**

| Parameter | Value | Moving? |
|---|---|---|
| T1 `lfo1_depth`, `drive`, `amp_decay` | 76, 70, 66 | not touched in `eddies`; no track 1 gesture exists after `current` bar 9 |
| T2 `mix`, `filter_base`, `amp_decay`, `amp_release`, `volume` | 0, 0, 48, 22, 82 (`tick_at(1)`: the tuned mallet) | process A is complete; at rest since bar 17 step 0 |
| T2 `pan` | 54 (a little left; from 64 over bars 3-16) | at rest since bar 17 |
| T2 `delay_send` | 48 (20 to 30 over bars 5-16, 30 to 48 over bars 17-20) | ends at local step 319; free |
| T2 `reverb_send` | 30 (from 18) | ends at local step 319; free |
| T3 `filter_freq` | 85 (from 78) | at rest since bar 17 |
| T3 `chorus_send` | 20 (from 0, over bars 5-16) | at rest since bar 17 |
| T3 `a_level` | 45 (swells to 70, 73, 76 in the dark pairs, then 76 in bar 16, 64 in bar 17, 82 at bar 19 step 4) | ends at local step 318; free |
| T4 `volume`, `reverb_send`, `delay_send`, `a_level` | 84, 90, 70, 50 (`VOICE_MID`) | set at step 8; at rest |
| T4 `pan` | 72 (a little right) | set at step 8; at rest |
| T4 `amp_release` | 25 (40 in `common.py`) | set at step 8; at rest |
| fx `delay_feedback` | 45 (from 30, over bars 1-16) | at rest since bar 17 |
| fx `reverb_decay` | 80 (from 70) | ends at local step 319; free |
| fx `reverb_lowpass` | 68 (from 60) | ends at local step 319; free |
| fx `pattern_volume` | 127 | no |

No gesture of `eddies` crosses the boundary. Untouched and at their
`common.py` values: track 2 `a_level` 95; track 3 `reverb_send` 30,
`amp_release` 50; fx `delay_width` 64, `reverb_mix` 100, `delay_time` 23.

**Effects.** Delay 3 steps, feedback 45, centred. Reverb decay 80, mix 100,
lowpass 68. Pad chorus send 20.

**What has been heard.** Everything before, and: the kick at 8 more
velocity than in `current`; bass Bb; the ticks as a tuned mallet (process A
complete at bar 17), eased in velocity as they gained pitch; the 20-step
accent cycle; track 4 at mid-distance and a little right, in fragments of
"ebb" growing from one note to four, then "ebb" at half speed; the tick's
D5 handed to track 4 once (bar 11); track 2 a little left; a little chorus
on the pad; swells up to 82 and one four bars long; the tune without the
kick (bar 20), trailing echoes.

**Still held back.** The motif's fifth note on tracks 2 and 3 (the piece's
main event, `turn` bar 1). The kick at full velocity (6 to 8 more) and the
last 20 of `drive`. The tune at the motif's full velocities (0.84 now).
Bass C. The bright chord P3 and any E below E6. A full swell (85). Track 4
near (`VOICE_NEAR`), and its rising phrase `FLOW`. `delay_width` off
centre, `delay_feedback` above 45, `reverb_mix` above 100, pans further
than 54 and 72, chorus above 20, the pad filter above 85, the octave above
for track 2.

**Measured (third take, `previews/eddies.wav`, with two bars of lead-in;
second take `previews/bars-16-48.wav`, bars 16 to 48 with the held pad
notes sounding).** By bar of the section, RMS dBFS: bar 1 -20.9 (second
take; `current`'s last bar is -21.1, its plateau -20.8), bars 3-5 -20.4,
bars 7-10 -20.0 to -19.8, bars 11-16 -19.0 to -18.6 except bar 12 at -19.6,
bar 17 -19.6, bar 18 -19.9, bar 19 -20.8, bar 20 -21.8; after the last bar
-35.0. Section RMS -19.9 against -21.5 for `current`. Section peak -6.9
(bar 11); most bars -9 to -7.5. Low band 18.2 to 19.1, about 1.3 higher in
the Bb bars, 16.7 in bar 19 and 13.1 in bar 20. Mid band 15.9 in bar 3,
19.7 in bars 13-14, 17.2 to 18.5 in bars 17-20. Air band from +6 down to
-18 or lower (the noise leaving). Stereo within 0.4 dB of centre in every
bar (track 2 left and track 4 right balance; by bar 18, with track 4
silent, +0.3 to +0.4 left).

**Measured again in the transitions stage (`previews/bars-30-56.wav`, two
takes, with track 4's last D5 at velocity 66 and the earlier fade in
`slack`).** `eddies` bars 19 and 20: -21.0, -21.6 (both takes). `slack`
bars 1 to 3: -22.0, -22.9, -25.6 and -22.7, -22.7, -25.6 (before: -21.5,
-22.1, -24.5). Mid band in `slack` bar 1: 19.3 and 18.5 (before 20.2;
`eddies` bar 20 is 18.1). Stereo in bar 1: -0.7 and -0.8 (before -1.0).
The two takes differ by up to 1.5 dB in single bars of `slack` where
nothing was changed (bars 6 and 7: -23.4, -22.7 against -23.8, -24.2, and
-25.6, -24.6 in the earlier take): wherever two tracks sound the same
pitch (the tune's G4 and A4 against the pad's, the tune's D5 against
track 4's) the sum depends on how the two happen to line up in that take.

**What `slack` is expected to do first.** Nothing on track 1. On track 2,
G4 on bar 1 step 0, the first note of the half-speed cell (onsets 0, 6, 12,
16 of 24 steps), at about the velocity level the tune has now (0.84 of the
motif's) or below; the sound is the tuned mallet and needs no change,
though the plan lengthens `amp_decay` there. No pad notes (the pair is
sounding, see above) and no track 4 note before its step 32. Every effect
and send parameter is free from step 0: the plan's first gestures are
reverb decay and mix up over bars 1-4, track 2 `reverb_send` up, pans back
to centre by bar 8 (from 54 and 72), `delay_feedback` to about 50 and back
to 35, pad `filter_freq` down a little from 85. To hear the pad in a
preview of `slack`, use `--bars 30:58` (the pair was struck in song bar
30); `--section slack` will play `slack` without its pad.

## State at the end of `slack` (song bar 58, step 928; local step 160)

**Harmony and tonal centre.** G, with nothing to say which G: for ten bars
the pad was G4 and A4 only (P0), there was no bass, and neither Eb nor E
sounded anywhere. The tune supplied Bb and D; statement 5 put a D4 where
the pad's moving voice used to be. The last Eb was `eddies` bar 20. Tracks
2 and 3 have still never played E. `turn` bar 1 is P3 (E4 G4 A4) over G.

**Last phrase of each track.**

- Track 1: nothing since `eddies` bar 20 step 0. Ten bars of silence.
- Track 2: the four-note motif at half speed (onsets 0, 6, 12, 16 of a
  24-step cell; notes 4 steps long), seven statements from local steps 0,
  24, 48, 72, 96, 120, 144, at 0.84, 0.78, 0.74, 0.76, 0.80, 0.60, 0.70 of
  the motif's velocities. Statement 3 has no D5 (local 64 is empty).
  Statement 4's D5 (local 88) is 8 steps long. Statement 5 is an octave
  down (G3 Bb3 A3 D4). Statement 6 is behind the grid (G4 at 120, Bb4 at
  126.25, A4 at 132.5, D5 at 136.5). **Statement 7 is unfinished: G4 at 144
  (velocity 67), Bb4 at 150 (56), A4 at 156 (62, ending at local 160). Its
  D5 belongs on local step 160, which is `turn` bar 1 step 0, and is not
  written.**
- Track 3: no note was struck in `slack`. The G4 and A4 from `eddies` bar 2
  ended at local step 144 (bar 10 step 0).
- Track 4: the D5 from `eddies` ended at local step 32, faded by `volume`.
  One note since: A4 at bar 6 step 12 (local 92), 8 steps, velocity 58,
  ending at local 100. Silent for the last 60 steps.

**Notes that ring into `turn`.**

- Track 2, A4 at local 156: ends exactly on the boundary; its decay
  (`amp_decay` 62) and release (22) ring past it, and its echoes
  (`delay_send` about 38, `delay_feedback` 35) fall on `turn` steps 2, 5
  and 8. The echoes of the Bb4 (local 150) fall on local 153, 156, 159 and
  `turn` step 2.
- Track 3: nothing held. The pair was released 16 steps (2 seconds) before
  the boundary with `amp_release` 50, into a reverb of decay 96. Measured:
  bar 10 at RMS -28.2 dBFS against -25.7 in bar 9, and the two bars after
  the section (nothing played) at -42.9 and -74.9, so about 15 dB of tail
  remain one bar later. All three pad voices are free for P3.
- Tracks 1 and 4: nothing.

**Rhythmic cycles and their phase at the boundary.**

- Half-speed cell, 24 steps, from `slack` step 0, never reset: at the
  boundary it is **16 steps into statement 7** (144 + 16 = 160), exactly
  where its D5 is due. The original 12-step cell, had it kept running, would
  be at phase 4 (736 steps since `current` bar 1). `turn` plays the D5 on
  its step 0, the E5 on step 8, and from its bar 2 the 16-step cell locked
  to the bar: nothing needs counting after bar 1.
- The cell met the bar line at `slack` bars 1, 4, 7 and 10.
- No kick cycle, no accent cycle (the 20-step cycle of `eddies` was not
  continued), no harmonic cycle. `turn` starts all of them fresh at its
  bar 1.

**Automated parameters at the boundary.** Every gesture of `slack` ends by
local step 159; nothing is moving and every parameter is free from `turn`
step 0.

| Parameter | Value | Moving? |
|---|---|---|
| T1 `lfo1_depth`, `drive`, `amp_decay` | 76, 70, 66 | untouched since `current` bar 9 |
| T2 `mix`, `filter_base`, `amp_release`, `volume` | 0, 0, 22, 82 (the tuned mallet) | at rest since `eddies` bar 17 |
| T2 `amp_decay` | 62 (from 48, over bars 1-4) | at rest since bar 5 |
| T2 `reverb_send` | 58 (from 30, over bars 1-4) | at rest since bar 5 |
| T2 `pan` | 64, centre (from 54, over bars 1-7) | at rest since bar 8 |
| T2 `delay_send` | 38 (from 48, over bars 9-10) | ends at local step 159 |
| T3 `filter_freq` | 77 (from 85, over bars 1-8) | at rest since bar 9 |
| T3 `reverb_send` | 50 (from 30, over bars 1-8) | at rest since bar 9 |
| T3 `chorus_send`, `a_level` | 20, 45 | not touched in `slack` |
| T4 `volume` | 77 (84 to 58 by bar 1 step 12, to 40 by bar 2 step 14, under the held D5; 40 to 77 over bar 3 step 8 to bar 6) | at rest since bar 6 |
| T4 `reverb_send` | 112 (from 90, bar 3 step 8 to bar 6) | at rest since bar 6 |
| T4 `pan` | 64, centre (from 72, over bars 1-7) | at rest since bar 8 |
| T4 `delay_send`, `a_level`, `amp_release` | 70, 50, 25 | not touched in `slack` |
| fx `reverb_decay` | 96 (from 80, over bars 1-4) | at rest since bar 5 |
| fx `reverb_mix` | 112 (from 100, over bars 1-4) | at rest since bar 5 |
| fx `delay_feedback` | 35 (45 to 50 through bar 8, then down over bars 9-10) | ends at local step 159 |
| fx `reverb_lowpass` | 68 | not touched in `slack` |
| fx `delay_width` | 64 | not touched |
| fx `pattern_volume` | 127 (final review: 116 on entry, one line from bar 2 to the last step but one) | no |

**Effects.** Delay 3 steps, feedback 35, centred. Reverb decay 96, mix 112,
lowpass 68: the deepest room so far, and everything in it at centre.

**What has been heard.** Everything before, and: ten bars without kick or
bass; the pad as two notes; the tune alone and plainly tuned, at half
speed, stopping on D five times and once before it; the tune an octave
down; the tune behind the grid; track 4 fading under the tune, then one A4
from far off on step 12 of a bar, with echoes; `reverb_mix` above 100 (112)
and `reverb_decay` 96; near-silence in bar 10.

**Still held back.** The motif's fifth note, E5, on any track but the lone
E6 of `sluice`: the main event, `turn` bar 1 step 8. The D5 that finishes
statement 7. The kick at full velocity (`common.kick`: 6 to 8 above
`eddies`) and the last 20 of `drive`. The tune at the motif's full
velocities (0.84 at most so far; 0.70 in the last statement). The bright
chord P3, bass C, a full swell (85), `FLOW`, track 4 near. Any width:
`delay_width` off centre, pans beyond 54 and 72 (both now 64), chorus above
20, the pad filter above 85, `reverb_lowpass` above 68, track 2's octave
above.

**Measured (second take, `previews/bars-30-60.wav`: song bars 30 to 60 with
two bars of lead-in, so the pad's held pair and track 4's D5 are
sounding).** RMS dBFS by bar of the section: -21.5, -22.1, -24.5, -25.3,
-26.9, -25.6, -24.6, -24.6, -25.7, -28.2; the last bar of `eddies` in the
same take -21.7. Section RMS -24.5 (`sluice` -25.1, `eddies` -19.9).
Section peak -11.5 (bar 1); bars 3 to 10 peak between -16.4 and -14.1. Low
band 30 to 65 dB below `eddies`: nothing is there. Mid band 20.2 falling to
14.5 in bar 5 (the refused D), 16.8 and 17.0 in bars 7 and 8 (the low
statement), 13.4 in bar 10. Stereo: -1.0 (right) in bar 1 while track 4's
D5 fades at pan 72 moving in, then within 0.5 dB of centre. Three clicks
listed in the section, each on a scored D5 of track 2 (bar 2 step 0, bar 3
step 8, bar 6 step 8). The two bars after the section, with nothing
played: -42.9 and -74.9.

**What `turn` is expected to do first.** On its bar 1 step 0: the kick, G1,
at full strength, and on track 2 the D5 that statement 7 owes (the plan:
then E5 on step 8, long). The pad's P3 may be struck at once; all three
voices are free. Then undo the room as far as it wants, each from step 0 or
later, all free: track 2 `amp_decay` 62 (the plan shortens it from bar 2),
`reverb_send` 58, `delay_send` 38; pad `filter_freq` 77 and `reverb_send`
50; `reverb_mix` 112 and `reverb_decay` 96 (the plan lets the mix fall back
so the kick has room: a kick has not yet been recorded in this reverb, and
track 1 has no reverb send, so only the other tracks' tails are at stake);
pans from centre outward. Track 4 is a far voice (`volume` 77,
`reverb_send` 112, `delay_send` 70, `a_level` 50, `amp_release` 25, pan 64)
and silent: set it where the counter-melody needs it before `turn` bar 5.
The tune's first full statement in `turn` bar 2 follows statement 7 at 0.70
of the motif's velocities; the step up to 1.0 is by design part of the
arrival. A preview of the boundary needs no early start: nothing struck
before `slack` bar 10 is still held, so `--boundary turn` is truthful.

## State at the end of `turn` (song bar 82, step 1312; local step 384)

**Harmony and tonal centre.** G, on its bright side. P3 (E4 G4 A4) and P1
(D4 G4 A4) alternated every two bars, P3 first, six times; the last two
bars (23-24) are P1, so `open` bar 1 is P3. The bass's four beats are
always G1; its step 10 was G1 in bars 1-8 and from bar 9 is C2 in the P3
bars (9-10, 13-14, 17-18, 21-22) and G1 in the P1 bars. A second C2 on step
14 in bars 9, 10, 13, 14, 17, 18 only. No Eb anywhere. E has now sounded on
track 2 (E5, every bar), track 3 (E4) and track 4 (E5, once, bar 16).
Track 2 has not played Bb since bar 16; track 4 played one Bb4 (bar 19).

**Last phrase of each track.**

- Track 1: G1 on steps 0, 4, 8, 12 and the step 10 note in every bar,
  except that bar 16 has no beat 4 and bar 8 has a ghost G1 on step 14.
  Velocities 108, 100, 106, 100 (bars 1-8), 112, 104, 110, 104 (bars 9-16),
  then falling on one line: bar 23 is 105, 78, 101, 78 and **bar 24 is 104,
  74, 100, 74, with G1 on step 10 (length 2, velocity 88)**. Beats 2 and 4
  are 26 to 30 below beats 1 and 3: `open` drops them.
- Track 2: bar 1 is D5 on step 0 (length 4, velocity 104) and E5 on step 8
  (length 8, velocity 110). From bar 2 the five-note motif, `TIDE5`, every
  16 steps on the bar line, velocities from 0.92 of the motif's (bar 2) to
  1.0 (bars 9-16) to 0.80 (bar 24). From bar 17 it has no Bb4. Notes thrown
  up an octave at 0.72 of their velocity: A5 (bar 19), D6 (21), G5 (22), A5
  and D6 (23), G5 and A5 (24). **Bar 24: G5 on step 0 (velocity 63), A5 on
  step 6 (50), D5 on step 8 (90), E5 on step 12 (length 3, velocity 83).**
  Bar 23: G4, A5, D6, E5. E6 has not been played by track 2.
- Track 3: the moving voice E4 or D4, two bars each, 31 steps long; the
  last D4 is struck at bar 23 step 0 and ends at bar 24 step 8. G4 and A4
  were held from bar 1 step 0 to bar 24 step 11 and struck again at bar 24
  step 12 (velocity 90).
- Track 4: "flow" three times (bars 5-8: G4, A4, C5; bars 9-12: G4, A4, C5,
  D5; bars 13-16: G4, A4, C5, D5, E5), then G4, Bb4, A4 at bar 19 steps 4
  and 10 and bar 20 step 0. **Its last note is that A4 (length 6, velocity
  72), ending at bar 20 step 6. Silent for the last 74 steps.**

**Notes that ring into `open`.**

- Track 3, G4 and A4: struck at `turn` bar 24 step 12, ending at `open`
  local step 240 (its bar 16 step 0). `open` must not strike G4 or A4 on
  track 3 before then; to end them elsewhere change `HELD_INTO_OPEN` in
  `sections/05_turn.py` (and say so). They are two of the voices in use for
  the whole of `open` bars 1-15. Their attack takes about a second
  (measured in the palette), so they reach full level about on `open`'s
  downbeat. A `--section open` preview has them, because its two bars of
  lead-in include the restrike.
- Track 3, D4: ended at bar 24 step 8; gone. All of the moving voice is
  free for `open`'s E4 on its step 0.
- Track 2: the E5 of bar 24 step 12 ends at step 15. Its echoes (track 2
  `delay_send` 62, `delay_feedback` 46, three steps apart) fall on bar 24
  step 15 and on `open` steps 2, 5, 8 and on; those of the D5 (step 8) on
  `open` steps 1, 4, 7. These are the strongest echoes the tune has had.
- Track 1: the kick of bar 24 step 12 is over by the boundary.
- Track 4: nothing.

**Rhythmic cycles and their phase at the boundary.**

- Tune cell, 16 steps, locked to the bar since bar 2: phase 0. Nothing
  slips.
- The three-bar lean (the tune's first note +8 in `turn` bars 3, 6, ... 24,
  where the old 12-step cell would have met the bar line): bar 24 was a
  leaned bar, so if `open` keeps it, the next are `open` bars 3, 6, 9, 12,
  15. It is a small thing and may be let go.
- Kick, 16 steps. Harmony, 4 bars (P3 P3 P1 P1): a cycle ended exactly on
  the boundary; `open` bar 1 starts one (P3, C2 on step 10).
- No accent cycle. No off-grid notes in the section.

**Automated parameters at the boundary.** Every gesture ends by local step
383, except track 1 `lfo1_depth`, whose last point is on local step 384 (as
the plan asks); a gesture of `open` may start on its step 0.

| Parameter | Value | Moving? |
|---|---|---|
| T1 `lfo1_depth` | 70 (from 76, over bars 17-24) | ends on the boundary; `open` continues to 64 at its bar 9 for the same slope |
| T1 `drive` | 80 (70 to 90 over bars 1-8, 90 in bars 9-16, down over bars 17-24) | ends at local step 383 |
| T1 `amp_decay` | 66 | untouched since `current` bar 9 |
| T2 `mix`, `filter_base`, `amp_release`, `volume` | 0, 0, 22, 82 | at rest since `eddies` bar 17 |
| T2 `amp_decay` | 46 (from 62, over bars 2-4) | at rest since bar 5 |
| T2 `reverb_send` | 34 (from 58, over bars 1-4) | at rest since bar 5 |
| T2 `pan` | 46, left (from 64, over bars 1-4) | at rest since bar 5 |
| T2 `delay_send` | 62 (38 to 50 over bars 2-5; 50 to 62 over bars 17-24) | ends at local step 383 |
| T2 `a_level` | 95 (to 103 by bar 13, back over bars 17-24) | ends at local step 383 |
| T3 `filter_freq` | 95 (77 to 90 over bars 1-4, to 95 by bar 9) | at rest since bar 9 |
| T3 `reverb_send` | 36 (from 50, over bars 1-4) | at rest since bar 5 |
| T3 `chorus_send` | 50 (from 20, over bars 1-8) | at rest since bar 9 |
| T3 `amp_release` | 32 (set at step 0; 50 before) | at rest |
| T3 `a_level` | 45 (swells to 68, 74, 85, 85, 72, 62 in the P3 pairs) | at rest since bar 23 step 0 |
| T4 `volume`, `reverb_send`, `delay_send`, `a_level` | 93, 45, 50, 78 (`VOICE_NEAR`; they were 88, 70, 60, 62 while it played) | ramped in silence, bar 21 step 8 to bar 24 step 0; at rest |
| T4 `pan` | 88 (80 while it played) | the same |
| T4 `amp_release` | 25 | untouched since `eddies` |
| fx `reverb_mix` | 100 (from 112, over bars 1-3) | at rest since bar 4 |
| fx `reverb_decay` | 96 | untouched since `slack` bar 5 |
| fx `reverb_lowpass` | 80 (from 68, over bars 1-8) | at rest since bar 9 |
| fx `delay_feedback` | 46 (35 to 40 over bars 1-4; 40 to 46 over bars 17-24) | ends at local step 383 |
| fx `delay_width` | 84 (from 64, over bars 1-8) | at rest since bar 9 |
| fx `pattern_volume` | 127 | no |

**Effects.** Delay 3 steps, feedback 46, width 84 (off centre for the first
time). Reverb decay 96, mix 100, lowpass 80. Pad chorus send 50.

**What has been heard.** Everything before, and: the fifth note, E5, on the
tune, in every bar from bar 2; the tune locked to the bar and at the
motif's full velocities; the kick at `common.kick`'s velocities and `drive`
90; the bright chord P3 and the breath D to E; bass C2, on steps 10 and 14;
full swells (85), twice; "flow" growing to five notes, with track 4's first
E below E6; a bar without beat 4; `delay_width` off centre; pans at 46 and
80; chorus 50; the pad filter at 95; the tune without its Bb; single notes
of the tune an octave up (G5, A5, D6); track 4 taking the Bb and the head
of the motif at half speed.

**Still held back.** E6 on any track since `sluice` (the lone E: `estuary`
bar 5; the plan also allows `open` one E6 on track 4 or the shimmer). The
whole motif on track 4. The tune wholly an octave up. Track 4 heard at
`VOICE_NEAR` (it is set there, but has not played a note there). The thud
without a pitch drop since `current`. P4 and any pad chord of four notes.
`delay_width` beyond 84, `delay_feedback` above 50, `reverb_decay` above
96, `reverb_lowpass` above 80, chorus above 50, pans beyond 46 and 88.
"Ebb" in its falling form since `eddies`.

**Measured (second take, `previews/turn.wav`, with two bars of lead-in).**
RMS dBFS by bar of the section: -19.5 (bar 1), -18.9, -19.0, -19.0, -18.9,
-18.8, -19.2, -18.7 (bars 2-8); -18.0, -17.7, -18.8, -18.3, -18.3, -18.0,
-18.7, -19.0 (bars 9-16); -18.3, -18.8, -18.9, -19.1, -19.3, -19.4, -20.3,
-20.5 (bars 17-24); the bar after, with nothing played, -40.7. The last bar
of `slack` in the same take: -29.5. Section RMS -18.8 (`eddies` -19.9).
Section peak -6.2 (bar 10); bar peaks between -9.2 and -6.2. Low band 19.1
to 19.7 in bars 1-8; 20.5 to 20.8 in the C bars 9, 10, 13, 14 and 17, and
19.8 to 19.9 in the G bars between them; 19.9 to 20.1 in the C bars 18, 21
and 22 (softer, and the last two with one C); 18.5 in bar 16 (no beat 4),
18.4 in bars 23-24.
Mid band 18.4 to 20.1, 17.1 and 16.8 in the last two bars. Air band rises
from -3.8 (bar 2) to +0.9 (bar 15) and falls to -2.7. Stereo +0.0 to +0.6
(left) in every bar. 83 clicks listed, every one on a scored note of track
2 (steps 0, 3, 6, 8, 12 and the ghost on bar 12 step 11).

**What `open` is expected to do first.** On its bar 1 step 0: the kick on
beats 1 and 3 only, with C2 on step 10 (bar 1 is P3); E4 on the pad's
moving voice (not G4 or A4: they are sounding); track 4, already near and
at `pan` 88, begins the motif at half speed with G4; track 2 goes on an
octave up, thinner. Continue `lfo1_depth` with
`sec.ramp(1, "lfo1_depth", to=64, start=0, end=sec.bar(9))`. Track 1's
`drive` (80) and `amp_decay` (66) are free from step 0. Track 2 is at
`delay_send` 62 with `delay_feedback` 46: the plan takes both higher
(feedback to about 52), and the octave above measured 3 to 6 dB louder in
the palette, so watch the level of bars 1-4; this section played the
octave notes at 0.72 of their velocity. The last bars here measured -20.3
and -20.5 dBFS RMS and `open` is planned at energy 6 (`eddies` was -19.9):
track 4's entry at `VOICE_NEAR` is the one thing that is louder in `open`
bar 1 than in `turn` bar 24, by design. Track 4's `amp_release` is still 25
(40 in `common.py`); a principal voice in long notes may want it longer, and
the track is silent, so it can be set at step 0. The pad's `amp_release` is
32; `estuary` may want 50 back before its last chord.

## State at the end of `open` (song bar 98, step 1568; local step 256)

**Harmony and tonal centre.** G, bright side, about to lose its bass C. The
two-bar breath went on: P3 (E4) in bars 1-2, 5-6, 9-10; P1 (D4) in bars 3-4,
7-8, 11-12; P3 in bars 13-15. The bass's step 10 is C2 in the P3 bars
(including bar 16) and G1 in the P1 bars; bar 12 has no step 10. **The last
bass note is C2 on bar 16 step 10**, so `estuary`'s first G1 is a fall of a
fourth from it (C to G, by design the piece's only cadence in the bass). No
Eb. E in every voice: E4 (pad), E5 (track 4, and track 2 once), E6 (track
2, twice). Bb only on track 4 (Bb4, five times).

**Last phrase of each track.**

- Track 1: bars 1-8 G1 on steps 0 and 8 and the step 10 note; beat 3 goes
  98, 96, 94, 92, 86, 76, 66, 56 and is not played from bar 9; a ghost G1 on
  bar 4 step 14. Bars 9-16 the heartbeat alone, notes 3 steps long: step 0
  at 102 falling to 96, step 10 at 86 to 90. **Bar 16: G1 on step 0
  (velocity 96), C2 on step 10 (length 3, velocity 88).** It is a thud
  again: `lfo1_depth` 64 from bar 9.
- Track 2: G5, A5, D6 only (the cell an octave up, without Bb), two a bar,
  which two rotating every three bars (bars 1, 4, 7: G5 and D6; bars 2, 5,
  8: A5 and D6; bars 3, 6, 9: G5 and A5), then one a bar (bar 10 D6, bar 11
  A5, bar 12 G5). Three notes outside that: E5 on bar 1 step 12 (its last
  note in the old octave), E6 on step 12 of bars 4 and 12 (length 3,
  velocities 50 and 42). **Its last notes are G5 (bar 13 step 0.25, velocity
  33) and A5 (bar 13 step 6.12, velocity 34, ending about 56 steps before
  the boundary). Silent from there.**
- Track 3: the moving voice, 31 steps each: E4, D4, E4, D4, E4, D4, then E4
  from bar 13 step 0 to bar 16 step 0. G4 and A4 (struck in `turn` bar 24)
  also end on bar 16 step 0. **Nothing is held on track 3 after bar 16 step
  0.**
- Track 4: the motif at half speed four times (bars 1-8; G4 Bb4 A4 D5 E5 on
  steps 0, 6, 12, 16, 24 of each two bars; the second, bars 3-4, has no
  E5), "ebb" at half speed (D5 bar 9 step 0, C5 bar 9 step 8, A4 bar 10
  step 4, G4 bar 11 step 0 to bar 12 step 4), then the motif at quarter
  speed: G4 bar 13 step 0, Bb4 bar 13 step 12, A4 bar 14 step 8, D5 bar 15
  step 0 (length 14), **E5 on bar 16 step 0, length 20, velocity 58.**

**Notes that ring into `estuary`.**

- Track 4, E5: struck at bar 16 step 0, **ends at `estuary` bar 1 step 4**
  (release 25, about 1.6 steps more). It has vibrato (longer than a beat).
  Its echoes (`delay_send` 50, feedback 40 at the boundary) follow at 3-step
  intervals from its start; a held note makes no separate echoes one can
  count, only the last of them after it ends, at about steps 7 and 10.
- Track 1, C2: struck at bar 16 step 10, 3 steps long with `amp_decay` 80;
  by the player's estimate it has faded about 1.5 steps into `estuary`. The
  G1 on `estuary` step 0 lands on its tail (two voices on track 1 for a
  moment, as at every step 10 since `current`).
- Track 3: nothing. All three voices were let go on bar 16 step 0 with
  `amp_release` 90 (about 0.7 s, 6 steps, by the player's estimate), so
  they are free ten steps before the boundary. Measured: bar 16 is 1 dB
  below bar 15, mid band 1.2 dB lower.
- Track 2: nothing held. Its last echoes (of bar 13, at feedback 52) are
  three bars old at the boundary.

**Rhythmic cycles and their phase at the boundary.**

- Everything is on the bar line. Track 4's quarter-speed statement (64
  steps) ended its last onset on bar 16 step 0; the heartbeat is at phase 0.
- The three-bar period (the old slipping cell's meeting with the bar line,
  kept in `turn` as a lean and here as the rotation of the shimmer, with a
  leaned G5 in bars 3, 6, 9, 12): counted on, it falls on `open` bar 15
  (silent), **`estuary` bars 2 and 5**. `estuary` bar 5 is the bar of the
  one tick statement: it is in phase with a cycle that has run since
  `current` bar 1.
- Harmony: the four-bar cycle (P3 P3 P1 P1) stopped at bar 13; P3 was held.
- Off-grid notes: from bar 5 some of track 2's notes are 0.12 or 0.25 step
  late (seeded). Nothing else.

**Automated parameters at the boundary.** Every gesture ends by local step
255. Nothing is moving; `estuary` may start any gesture on its step 0.

| Parameter | Value | How it got there |
|---|---|---|
| T1 `lfo1_depth` | 64 (thud) | 70 to 64 over bars 1-8 |
| T1 `drive` | 20 | 80 to 40 over bars 1-8, to 20 over bars 9-12 |
| T1 `amp_decay` | 80 | 66 to 80 over bars 5-8. Track 1 is `THUD_ON` exactly |
| T2 `mix`, `filter_base`, `amp_release`, `a_level` | 0, 0, 22, 95 | not touched here |
| T2 `volume` | 70 (82 is the tone's own level) | 82 to 70 over bars 1-8 |
| T2 `amp_decay` | 36 | 46 to 36 over bars 1-6 |
| T2 `delay_send` | 84 | 62 to 84 over bars 1-8 |
| T2 `reverb_send` | 64 | 34 to 64 over bars 1-10 |
| T2 `pan` | 40, left | 46 to 40 over bars 1-4 |
| T3 `filter_freq` | 72 | 95 to 72 over bars 9-16 |
| T3 `volume` | 62 (72 before) | 72 to 62 over bars 9-16 |
| T3 `chorus_send` | 80 | 50 to 80 over bars 1-8 |
| T3 `a_level` | 45 | swells to 62, 58, 50 in bars 1-2, 5-6, 9-10; at rest from bar 11 |
| T3 `amp_release` | 90 (32 before) | 32 to 90 over bars 13-14 |
| T3 `reverb_send` | 36 | not touched here |
| T4 `volume` | 82 | 93 to 82 over bars 9-16 |
| T4 `reverb_send` | 76 | 45 to 76 over bars 9-16 |
| T4 `a_level` | 64 | 78 to 64 over bars 9-16 |
| T4 `pan` | 74 | 88 to 74 over bars 9-16 |
| T4 `delay_send`, `amp_release` | 50, 25 | not touched here |
| fx `delay_feedback` | 40 | 46 to 52 over bars 1-4, 52 to bar 12, to 40 over bars 13-16 |
| fx `delay_width` | 104 | 84 to 104 over bars 1-6 |
| fx `reverb_decay` | 112 | 96 to 112 over bars 1-16 |
| fx `reverb_mix` | 106 | 100 to 106 over bars 5-16 |
| fx `reverb_lowpass` | 90 | 80 to 90 over bars 1-8 |
| fx `pattern_volume` | 127 | no |

**Effects.** Delay 3 steps, feedback 40, width 104. Reverb decay 112 (the
longest in the piece), mix 106, lowpass 90. Pad chorus send 80.

**What has been heard.** Everything before, and: track 4 at `VOICE_NEAR`
carrying the whole motif, at half and at quarter speed; "ebb" falling, over
the bright chord; the tune wholly an octave up and then gone; E6 on track 2,
twice, on step 12; the thud without a pitch drop, and the bare heartbeat,
for the first time since `sluice`; a bar of heartbeat with no step 10 (bar
12); the pad let go altogether (bar 16), which has happened only once
before (`slack` bar 10); `delay_feedback` 52, `delay_width` 104,
`reverb_decay` 112, chorus 80, track 2 at pan 40.

**Still held back.** P4, any four-note chord, and G3 (nothing in the piece
has sounded between C2 and D4 except track 2's low statement in `slack`).
E6 on track 4 since `sluice` (the plan's optional E6 in the third half-speed
statement was not used, so the lone E in `estuary` bar 5 is the first on
that voice since bar 11). Track 2 in its own octave since `open` bar 1,
and the bar-aligned four-note figure (onsets 0, 3, 6, 8 with
nothing else in the bar) since `sluice`. Track 4 far away.

**Measured (fourth take, `previews/open.wav`, the final score, with two bars
of lead-in).** RMS dBFS by bar of the section: -21.1, -20.9, -22.0, -21.7,
-21.8, -21.2, -22.6, -22.3 (bars 1-8); -22.0, -21.9, -24.1, -25.1 (bars
9-12); -24.1, -23.7, -23.4, -24.4 (bars 13-16); after the last bar, with
nothing played, -43.1. The last two bars of `turn` in the same take: -21.3,
-21.4. Section RMS -22.5, peak -9.3 (bar 1; -8.5 on another take, bar 2).
Low band 17.8 falling to 16.2 (bars 1-6), 14.6 and 14.0 (bars 7-8, beat 3
fading), 13.1 to 14.8 from bar 9 (heartbeat), 11.6 in bar 12 (no step 10).
Mid band 16.2 to 17.8 through bar 10, 14.3 to 15.6 after. Air band -3.3 in
bar 4 and -6.2 in bar 12 (the two E6s) against -7 to -19 around them;
below -36 from bar 14 (track 2 has stopped). Stereo -0.8 to +0.1 dB
(right) through bar 14, -0.8 in bar 15, -1.4 in bar 16. Clicks: 7 listed,
none after bar 2 of the section, all on scored onsets of track 2 with the
kick (`turn` bar 23 steps 8, 12; bar 24 steps 6, 8, 12; `open` bars 1 and 2
step 8).

**What `estuary` is expected to do first.** Strike P4 (G3 D4 A4 E5) on its
bar 1 step 0 with the heartbeat's G1, under track 4's E5, which sounds
until step 4: the pad's top note is that same E5, so the voice's last note
is taken into the chord. Voices at that moment: 4 + 1 (2 with the C2's
tail) + 1 = 6 or 7. The pad as it stands is quiet and dark (`volume` 62,
`filter_freq` 72, `chorus_send` 80, `amp_release` 90, `a_level` 45), which
by design suits four voices at energy 1; it has never been measured with
four voices in this state, so preview bar 1 first. `amp_release` 90 gives
the release at the end of bar 7 about 6 steps; lengthen it further only
while the chord is held if the tail should be longer. Track 1 is the thud
(`THUD_ON` values) and needs nothing. Track 2 is silent and still set as
shimmer: before its statement in bar 5, in silence, give it back `volume`
82, `amp_decay` 48, `pan` 64, a low `delay_send` and whatever `reverb_send`
the statement wants (the echoes at `delay_send` 84 would blur the four
ticks; the last echoes of `open` have gone by then). Track 4 is at
`volume` 82, `reverb_send` 76, `a_level` 64, `pan` 74, `delay_send` 50:
after its E5 ends (bar 1 step 4, tail to about step 6) move it to
`VOICE_FAR` and `pan` 64 in silence, before the lone E6 on bar 5 step 12.
`delay_feedback` is 40 and the plan asks for no delay gesture. A preview of
`estuary` with the usual two bars of lead-in contains everything that
rings into it (nothing struck before `open` bar 15 is still held).

## State at the end of `estuary` (song bar 106, step 1696; local step 128)

This is the end of the piece: what follows is the four bars of tail, in
which nothing is played. Written for the transitions and review stages.

**Harmony and tonal centre.** G, with no third: one chord for the whole
section, P4 (G3 D4 A4 E5, fifths). The bass plays only G1; its first note
is a fall of a fourth from `open`'s last C2. The only Bb is the second tick
of bar 5 (Bb4). E sounds as E5 (track 4 to bar 1 step 4, then the pad's top
note) and as E6 (track 4, bars 5-6). No Eb.

**Last phrase of each track.**

- Track 1: G1 on step 0 of bars 1-7, 3 steps long, velocities 94, 91, 87,
  83, 80, 74, 66. G1 on step 10 of bars 1-6: velocities 84, 80, 76, 64, 72,
  58; length 3, but 2 in bars 4 and 6. **Its last note is bar 7 step 0.**
- Track 2: one statement, bar 5: G4, Bb4, A4, D5 on steps 0, 3, 6, 8,
  velocities 58, 48, 53, 67 (0.6 of the motif's), length 2, the D5 3. On
  the bar line, nothing else in the bar on this track: the figure of
  `sluice` bars 7-12. Nothing before it since `open` bar 13, nothing after.
- Track 3: G3 (velocity 62), D4 (84), A4 (84) struck on bar 1 step 0, E5
  (100) on bar 1 step 2; all four end at local step 112, the end of bar 7.
- Track 4: the E5 from `open` ends at bar 1 step 4. **E6 on bar 5 step 12,
  20 steps, velocity 62, ending at the end of bar 6** (`sluice` had it 12
  steps long, at 56 and 62).

**Notes that ring into the tail.** None is held. The pad's release
(`amp_release` 120, about a second by the player's estimate) is over by
the middle of bar 8. What remains is the reverb (decay 112, mix 106).
Measured: bar 8 -37.1 dBFS RMS, the bar after it -44.1.

**Rhythmic cycles and their phase.** Everything on the bar line. The
three-bar period fell on bars 2 (unmarked) and 5 (the statement). Nothing
is running at the end.

**Automated parameters at the end.** Nothing moves after local step 111.
Every parameter not listed is as in the `open` table.

| Parameter | Value | How it got there |
|---|---|---|
| T2 `volume`, `amp_decay`, `pan`, `delay_send` | 82, 48, 64, 20 | from 70, 36, 40, 84 over bars 2-3, in silence |
| T2 `reverb_send` | 64 | not touched |
| T3 `filter_freq` | 66 | 72 to 66, bar 2 to the last step of bar 7 |
| T3 `volume` | 48 | 62 to 48, the same span |
| T3 `reverb_send` | 56 | 36 to 56 over bars 1-6 |
| T3 `amp_release` | 120 | 90 to 120 over bars 3-6, under the held chord |
| T3 `chorus_send`, `a_level` | 80, 45 | not touched |
| T4 `volume`, `reverb_send`, `delay_send`, `a_level`, `pan` | 77, 127, 0, 30, 64 (`VOICE_FAR`, centre) | from 82, 76, 50, 64, 74 over bars 2-3, in silence |
| T1 `lfo1_depth`, `drive`, `amp_decay` | 64, 20, 80 | not touched |
| fx `delay_feedback`, `delay_width`, `reverb_decay`, `reverb_mix`, `reverb_lowpass` | 40, 104, 112, 106, 90 | not touched |

**Effects.** As `open` left them. No effect parameter moves in `estuary`.

**Heard for the first time.** P4, a four-note chord, and G3. The bass
falling from C to G. The bar-aligned four ticks as pitches. The lone E as a
chord tone. Track 4 far away again.

**Held back.** Nothing is owed. Never used in the piece: `delay_feedback`
above 52, a swell after `open` bar 10, any Eb after `eddies`.

**Measured (fourth take, `previews/estuary.wav`, the final score with the
D5 tick 3 steps long, two bars of lead-in; the lead-in lacks the pad notes
struck before it, so its two bars read about 2 dB lower than `open` really
ends). Every figure in this paragraph is from this one take.** RMS dBFS by
bar: -26.0, -26.2, -26.8, -27.9, -26.1, -27.6, -30.8, -37.1; after the last
bar -44.2. (`open` bar 16, with its pad, measured -24.5 in
`previews/open.wav`.) Section RMS -27.6, peak -14.6 (bar 5). Low band 12.8
falling to 7.7 in bar 7 (9.9 in bar 4, 11.4 in bar 5), nothing in bar 8.
Mid band 11.2 falling to 9.4 (bar 4), 12.8 in bar 5, then 11.1, 7.4, 4.3.
High band 1.7 in bar 5 (the ticks), -10.7 in bar 6, below -43 in bars 2-4.
Stereo within 0.2 dB of centre through bar 5, +0.7 to +1.1 (left) in bars
6-8. No clicks (`tools/clicks.py`: 0) and no other problem listed.

Pitch levels, one step at a time (`tools/partials.py`, dB for a sine at
that pitch; positions about half a step late, as everywhere). Bar 5: G4
-28 on steps 0-1 and -41 on step 2; Bb4 -30, -29 on steps 3-4 and -41 on
step 5; A4 -26, -25 on steps 6-7; **D5 -27, -27, -30 on steps 8, 9, 10**
and -38 on step 11: the three-step note holds a step longer than the other
three, which are 11 to 13 dB down on their third step. E6 -31 on step 12;
through bar 6 it wavers between -27 and -39 from step to step (vibrato and
reverb), present throughout. The chord in bar 8 steps 4-7 (release and
reverb only): D4 8.5, A4 6.5 and E5 14.5 dB below G3. Voices: 6 at most
with the real envelope values (`tools/voices_real.py 6 99 107 80 48 22 120
40`, run before the D5 was lengthened; one more step of one tick does not
overlap anything new, the E6 enters on step 12); the build's 8 of 8 comes
from earlier sections.
