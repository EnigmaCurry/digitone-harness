# What a Weak Witch Can Do: continuity

The exact state each section leaves, for the section after it. "Measured"
is from that section's preview; everything else is what the score says.

## State at the end of `credits` (0:25, song bar 26)

**Harmony and tonal centre.** G. Heard: the drone G1, one move to Db2 and
back (VERDICT, slowed to a phrase per note), and over it G2, then G2+D3.
No Ab, no Bb, no third of any kind, no pulse.

**Last phrase of each track.**

- 1: has not sounded.
- 2: G1 from bar 13 to the stop (the second note of VERDICT, held as the
  drone), velocity 38.
- 3: G2 (from bar 5, velocity 46) and D3 (from bar 13, velocity 40), both
  to the stop.
- 4: has not sounded.

**Ringing into `kneeling`.** Nothing. Every note ends at bar 22 step 0
(0:21) with a short release. Measured: bar 22 −48.3 dBFS, bar 23 −91.9,
bars 24 and 25 digital silence. There is no reverb tail (see below).
`kneeling`'s first hit comes out of real silence.

**Rhythmic cycles.** None has started. No heartbeat, no tick, no CELL, no
THRONE cycle. `kneeling` sets its own measure grid from its bar 1.

**Automated parameters at the boundary.** Nothing is moving; every gesture
of `credits` has ended.

| Track | Parameter | Value | Note |
|---|---|---:|---|
| 1 | every key of a track 1 state | `IMPACT` | set at `credits` bar 24 step 4 (1.5 bars before the boundary), track silent. `kneeling` can strike its impact at step 0 without setting anything |
| 2 | `volume` | 64 | `DRONE`'s value; it was faded from 22 over bars 1–6 |
| 2 | `a_level` | 56 | `DRONE`'s value; it was 64 under the Db |
| 2 | `amp_release` | 64 | `DRONE`'s value; it was 12 for the stop, restored at bar 23 |
| 3 | `filter_freq` | 50 | `PAD`'s value; it ran 40 → 50 → 47 and was reset at bar 23 |
| 3 | `amp_release` | 56 | `PAD`'s value; restored at bar 23 |
| 3 | `reverb_send` | 50 | `PAD`'s value; it rose to 112 by bar 21 and was reset at bar 25 step 0 |
| 4 | | `FAR` | untouched: the starting state |

So tracks 2, 3 and 4 are exactly in `DRONE`, `PAD` and `FAR`, and track 1
is exactly in `IMPACT`. No bend anywhere.

**Effects.** Untouched: `FX_START` (reverb decay 100, delay time 95,
feedback 36). No delay send has been used. Measured: the dark pad (filter
40 to 50, G2 and D3) leaves no measurable reverb tail even with its send
at 112; the reverb's high-pass (24) passes almost nothing of two near-sines
at 98 and 147 Hz. A sound needs content above that to be heard in the
room: `kneeling`'s driven chord and impact have it.

**Levels measured.** Row 0:00–0:21: −34.4 dBFS (ladder 2 is −35), speech
band −53.9, 40 dB under the voice. Held level in bars 13–21 about −32.5 to
−33.5; peak −24.5. Row 0:21–0:25: −49.4.

**Heard so far, and held back.** Heard: G as a floor; the fall Db → G,
once, soft, in the bass; the pad sound clean and dark. Held back:
everything else. Track 1 in any form, track 4 in any form, drive, the
delay, any rhythm, the semitone Ab, THRONE's other notes.

**What `kneeling` is expected to do first.** At its bar 1 step 0 (0:25):
one impact on track 1 (already in `IMPACT`), G1 on the bass and G2+D3 on
track 3 with a little drive. Track 3 is in `PAD` with drive 0: `kneeling`
must set the drive itself, and track 2's `volume` if it wants more than
`DRONE`'s 64. The row 0:25–0:31 is energy 3 (−32) and must measure above
`credits`' −34.4; `credits`' held level is already about −33, so the hit
has little room below it and plenty above.

## State at the end of `kneeling` (0:58, song bar 59)

**Harmony and tonal centre.** G. Heard in this section: G1 (impact, drone,
heartbeat), the fifth G2+D3, and for twelve bars **Ab2** against the G2:
the first Ab of the piece, the flattened second, held, never as a moving
line. No Db here, no Bb, no third.

**Last phrase of each track.**

- 1: the heartbeat, lub-dub on steps 0 and 3 of every bar since bar 19
  (G1, velocities about 94 and 72). The last is bar 33: steps 0 and 3,
  each 1.5 steps long. Nothing after step 4.5 of bar 33.
- 2: one G1, velocity 80, from bar 1 step 0 to the boundary.
- 3: G2 (velocity 58, from bar 1) and D3 (velocity 48, from bar 27), both
  ending at bar 33 step 4, half a bar before the boundary.
- 4: has not sounded in the piece.

**Ringing into `flood`.** The drone G1 ends exactly on the boundary, so
its release (64, about half a second) lies under `flood`'s first hit.
Measured: the second after the section's last bar, with nothing new
played, is at −38.0 dBFS. The pad's release (30, about a quarter second,
from bar 33 step 4) is by design over before the boundary. The last
heartbeat is over by step 5 of bar 33. No reverb tail worth the name: the
heart's send is 6 and the dark pad returns nothing (see `credits`).

**Rhythmic cycles and their phase.**

- Heartbeat: every bar (8 steps), lub on step 0, dub on step 3, since bar
  19; before that every measure from bar 7 (bars 7, 9, … 17). The next lub
  would fall on `flood` bar 1 step 0, which is where `flood` cuts it off.
- The drone's tremor: a dip in track 2's `volume` every 24 steps from bar
  9. Eight dips; the last ended at bar 33 step 0. It is **over**, not
  mid-cycle: the line is flat through bar 33.
- No CELL, no THRONE cycle yet. `flood` starts THRONE's 27 steps at its
  own step 0.

**Automated parameters at the boundary.** Nothing is moving: the last
gesture to end is the tremor, at bar 33 step 0.

| Track | Parameter | Value | Note |
|---|---|---:|---|
| 1 | every key of a track 1 state | `HEART` | set at bar 6 step 4. `flood` must set `IMPACT` itself: track 1 is silent from bar 33 step 5, so local step −2 or −1 is safe |
| 2 | `volume` | 73 | 50 under the title, 68 at bar 9, 73 from bar 27, with dips of up to 8 |
| 2 | everything else | `DRONE` | attack 100, release 64, `a_level` 56, drive 0 |
| 3 | `drive` | 0 | 45 at the hit, out by bar 6 |
| 3 | `a_level` | 35 | 60 at the hit, `PAD`'s value by bar 6 |
| 3 | `filter_freq` | 47 | 56 at the hit, 44 at bar 7, 52 in bars 22–26, 47 from bar 30 |
| 3 | `volume` | 52 | 72 at the hit; **not** `PAD`'s 72 |
| 3 | `reverb_send` | 50 | 80 at the hit |
| 3 | `amp_attack` | 96 | 10 for the hit, `PAD`'s from bar 2 |
| 3 | `amp_release` | 30 | set at bar 32 for the early stop; **not** `PAD`'s 56 |
| 4 | | `FAR` | untouched |

So track 3 is `PAD` except `volume` 52, `filter_freq` 47 and `amp_release`
30; `c.state(sec, 3, c.WALL, at=-1)` sets every one of them. Track 2 is
`DRONE` except `volume` 73. No bend anywhere.

**Setting states across the boundary works.** `kneeling` set track 3's
chord sound and track 2's `volume` at its local step −1, in `credits`'
silence, and the preview (which plays two bars of lead-in) had them in
place for the hit.

**Effects.** Untouched: `FX_START`. No delay send has been used yet. The
reverb has had the impact at bar 1 (send 70) and the half-driven chord
(send 80, falling) and nothing since.

**Levels measured (second take).** Row 0:25–0:31: −30.1 dBFS, speech band
−43.7, 30.4 dB under the voice. Row 0:31–0:58: −26.3, speech band −51.1,
36.8 under the voice. The hit bar −25.6, peak −16.7; bars 2–6 −31.5 to
−32.5; the last twelve bars −25.3 to −26.2 with peaks about −16.5 (the
heartbeat). Section peak −15.8.

**Heard so far, and held back.** Heard: the impact (once, at velocity 60,
far from full); the heartbeat; the drone at about −27; track 3 with a
little drive for one chord (drive 45 of `WALL`'s 110, `a_level` 60 of 92);
the semitone Ab over G, as a held pad note. Held back: track 4 entirely;
the delay; the full wall; any note out of time (everything so far is on a
bar line); THRONE as a line; the Db since `credits`; anything above the
speech band (the air band has been empty for 58 seconds).

**What `flood` is expected to do first.** At its bar 1 step 0 (0:58): the
cut. Impact, bass G1 and wall G2+D3 at full level with no fade. Before
it, in bar 33 of `kneeling`: set track 1 to `IMPACT` and track 3 to
`WALL` at local step −1 (both silent by then). Track 2 still holds the
drone until step 0: setting `VERDICT_BASS` under it at −1 would jump its
level and drive one step early, so set it at step 0 or −0.25, or accept
that. `flood`'s level 8 (−17) is 9 dB over this section's last bars; the
contrast is there without any dip before it.
