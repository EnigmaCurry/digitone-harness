# Slack Water: instruments

Written in the palette stage, 2026-12-19. "Measured" means taken from a
recording of this Digitone; "by design" means intended and not verified by
ear. Nobody has listened to any of this yet. The starting values are in
`common.py`; this file says why they are what they are and how far each may
be moved.

All levels below are from the final audition take
(`previews/audition.wav`, with `pattern_volume` pinned at 96).

## Level (read this first)

The piece is recorded quietly on purpose: the busiest bars peak at about
-13.5 dBFS, track 1 alone at -21 dBFS.

The reason is the analyzer, not the music. `analyze.flat_tops` counts 5 or
more nearly equal samples above 6000 (-14.7 dBFS) as "flat-topped (limiting
or clipping)". The crest of a clean 49 Hz sine is that flat for about a
hundred samples, so any sub note whose crest rises above -14.7 dBFS is
reported, alone or with other sounds riding on it, and the driver fails the
palette stage on that word. Measured: with the mix peaking at -5 dBFS the
audition had 186 such runs, all in bars where track 1 plays; at -12.3 dBFS,
3; at -13.4 dBFS and below, none (three takes).

Rules that follow from it:

- Call `common.pin_levels(sec)` in the first section. It sets
  `pattern_volume` to 96 by automation. (`pattern_volume` given to `s.fx()`
  measured as having no effect; by automation it works.)
- Do not raise `pattern_volume` or track 1's `volume` (108).
- In any bar where track 1 plays, keep the peak at or below about -13.5
  dBFS. `tools/flat.py previews/NAME.wav` lists the bars with flat-topped
  runs.
- Anyone listening should turn the playback up by 10 dB or so.

## Voices

One voice at full level peaks around -21 dBFS before `pattern_volume`.
Budget: track 1 one voice (two for about a step when the step 10 note
overlaps the kick on step 8), track 2 one (two where notes are 2 steps
apart), track 3 three (four in `estuary`), track 4 one. The audition's
busiest bars are estimated at 8 of 8: the peak of `turn` is at the limit, as
`concept.md` expected. The cheapest ways down to 7: keep track 4 off step
10 (where track 1 has two voices), or end the pad's moving voice a step
early.

The build's voice estimate uses each track's *starting* `amp_decay` and
`amp_release`, not the automated values. Track 2's tone state rings longer
(decay 48, release 22) than the estimate assumes (26, 8).

## Track 1: thud and kick

**Role.** The pulse and the only bass. Sub thud in `sluice`, kick from
`current` to `turn`, thud again from `open` bar 9.

**Register.** G1 (49 Hz) on the beats; F1, Bb1 or C2 on step 10.

**Sound.** `patches.KICK` with the pitch drop off, a longer decay, and a
little second harmonic (`a_level` 40, measured 18 dB below the fundamental)
so that it is not only sub. One-shot exponential LFO on pitch; no amp
sustain.

| Parameter | Thud | Kick | Notes |
|---|---|---|---|
| `lfo1_depth` | 64 | 76 | 64 is no pitch drop; 76 starts about two octaves up |
| `drive` | 20 | 90 | measured at 100 against 60: peak 3 dB lower, RMS 0.6 dB higher, third harmonic from -15 to -12 dB |
| `amp_decay` | 80 | 66 | |
| `volume` | 108 | 108 | do not raise |

`common.THUD_ON` and `common.KICK_ON` hold the two states.

**Measured.** Thud: peak -25.3 dBFS, 50 Hz at G1, 0.91 of its energy within
a semitone of the note. Step 10 notes keep their pitch in both states:
F1 at 44 Hz, Bb1 at 59 Hz, C2 at 64 Hz. Kick bar: peak -21.0 dBFS; with the
C2 on steps 10 and 14, -19.5. An earlier check of `lfo1_depth` 70 showed
nothing odd between the two states.

**Cautions.** A step 10 note overlaps the tail of the kick on step 8 and the
two add: keep its velocity at or below about 94. Moving `drive` while a note
still rings raised that note's tail by about 2.5 dB (measured, when the ramp
started 3.5 steps after an F1): ramp slowly, or in the last half step before
a bar when changing state at once.

## Track 2: ticks that become the tune

**Role.** The motif, from the first bar: as dry noise ticks, then as a tuned
mallet, then an octave up as shimmer.

**Register.** G4 to E5; G5 to E6 in `open`.

**Sound.** Algorithm value 1, which measured as two halves that do not
affect each other:

- Output Y is operator B (ratio value 60, measured 16 times the note's
  frequency) with `feedback` and `b_level` at 127: noise, centred around 9
  to 11 kHz, with no energy at the note's pitch (share 0.00).
- Output X is the carrier with operator A on it (ratio value 7, measured
  twice the pitch): a hollow tone with odd harmonics, third harmonic 11 to
  15 dB below the fundamental. A's envelope falls to nothing (`a_decay` 40,
  `a_end` 0), so the brightness is in the attack. Turning the noise on and
  off made no difference to this output (measured identical spectra).

`mix` crossfades the two: 127 is all noise, 0 is all tone. That is process
A. `common.tick_at(t)` gives the values at t from 0 to 1 and
`common.tick_process(sec, t0, t1, start, end)` writes the automation:

| Parameter | t = 0 (noise) | t = 1 (tone) |
|---|---|---|
| `mix` | 127 | 0, along t to the power 1.6 |
| `filter_base` | 60 | 0 |
| `amp_decay` | 26 | 48 |
| `amp_release` | 8 | 22 |
| `volume` | 100 | 70 |

**Measured along the path** (seven equal steps of `mix`, before the curve
was added): share of energy at the note's pitch 0.00, 0.14, 0.50, 0.75,
0.85, 0.89, 0.89, with no jump. With the curve, t = 1/3 is about where that
table reads 0.14, which is what "at most a suspicion" in `arrangement.md`
asks for at the end of `current`. In the audition (bars 5 to 8) the peak
stays between -21.4 and -24.2 dBFS from noise to tone, the mid band rises
by 23 dB and the air band falls by 28 dB.

`amp_decay` below about 22 does not work for the noise: at 14 the tick
peaked 16 dB lower than at 24 (measured). `filter_base` made no measurable
difference to the noise level.

**Other parameters to automate.**

| Parameter | Range | Notes |
|---|---|---|
| `a_level` | 80 to 108 | the mallet's brightness; at 108 the 7th harmonic is 12 dB below the fundamental. Has no effect on the noise |
| `amp_decay` | 26 to about 70 | longest in `slack` |
| `volume` | 70 for the tone | an octave up the tone measured 3 to 6 dB louder: lower `volume` or velocity for the shimmer |
| `pan` | 40 to 64 | 40 with track 4 at 88 measured as +0.6 dB left overall |
| `delay_send` | 20 to about 90 | 50 in the audition's busiest bars |
| `reverb_send` | 10 upward | |

**What the first design did** (and why it was dropped): `patches.HAT` moved
toward a tone by lowering `feedback`, `a_level` and `b_level` was 26 dB
quieter at the noise end, and the pitch appeared between 80% and 90% of the
way in one jump.

**Clicks.** The analyzer lists the noise ticks as clicks (a hard onset out
of silence counts). In the audition every listed click is at a tick's
onset; there are none elsewhere.

## Track 3: pad

**Role.** The harmony: two held notes and one moving voice.

**Register.** D4 to A4; G3 to E5 for P4.

**Sound.** Algorithm value 1, X output only: carrier plus operator A at the
same pitch (ratio value 3). Slow attack, full sustain. `phase_reset` 1.

| Parameter | Start | Range | Notes |
|---|---|---|---|
| `a_level` | 45 | 45 to 85 | the swell. Measured spectral centroid of a D-G-A chord: 378 Hz at 30, 391 at 45, 446 at 60, 650 at 75, 1140 at 90. Level falls about 3 dB at the bright end. `common.swell` |
| `filter_freq` | 62 | 62 to 100 | below 70 it is mostly a level control: RMS -41 dB at 50, -30 at 60, -23.5 at 70, -21.5 at 80, -20.4 at 100 (measured with `a_level` 70) |
| `amp_attack` | 105 | | measured: about a second to reach nearly full level (-47, -40, -35, -32, -31 dB RMS in successive quarter seconds) |
| `amp_release` | 50 | down to about 25 | shorten where voices are needed |
| `volume` | 62 | | |
| `chorus_send` | 0 | 0 to 90 | raises the level by about 2 dB at 90. Ramp it: a jump from 0 to 90 made a low thump (measured) |
| `reverb_send` | 30 | 30 to about 80 | |

**Measured.** Alone in the audition (bars 9 to 12, filter opening from 62
to 95): peak -27 rising to -23 dBFS. The swell in bars 10 and 11 raises the
high band by 19 dB and it falls back by bar 12.

**Do not use `b_level` on this track.** On the first draft (algorithm 0)
`b_level` 60 put the chord 25 dB down between two louder settings.

## Track 4: the far voice

**Role.** Two notes in `sluice`; answers with echoes in `eddies`; the
principal voice in `open`.

**Register.** E6 for the lone note; G4 to E5 otherwise.

**Sound.** The same structure as the pad with a faster attack. Vibrato from
the player (5.2 Hz, depth 0.05, about 10 cents each way by the README's
figures), starting 4 steps into a note and reaching full depth 4 steps
later, so only notes longer than a beat have any.

| Parameter | Far | Mid | Near | Notes |
|---|---|---|---|---|
| `volume` | 66 | 72 | 80 | |
| `reverb_send` | 127 | 90 | 45 | |
| `delay_send` | 0 | 70 | 50 | |
| `a_level` | 30 | 50 | 78 | keep below about 85: at 90 the second to fourth harmonics equal the fundamental, at 105 the fundamental is gone (share 0.04) |
| `pan` | 64 | | 88 | |

`common.VOICE_FAR`, `VOICE_MID`, `VOICE_NEAR` hold the three states.

**Measured.** Echoes at `delay_send` 70 (`delay_mix` 100, `delay_feedback`
30): the note -25.4 dBFS, first echo -27.2, second -33.2, three and six
steps later. This is much louder than the README's figure of 30 dB below
the note. The lone E6 could not be measured separately from the pad it
sounds against. Alone, in an earlier test at other levels, it was a clean
1318 Hz tone with a reverb tail about 20 dB down after one second; its
level against the pad in `sluice` has not been measured and should be
checked when that section is previewed.

## Effects

| Parameter | Start | Range by design | Notes |
|---|---|---|---|
| `delay_time` | 23 | fixed | one echo is 3 steps |
| `delay_feedback` | 30 | to 54 | each repeat measured 6 dB below the last at 30 |
| `delay_mix` | 100 | | |
| `delay_width` | 64 | to about 110 | not tested here |
| `reverb_decay` | 62 | to 116 | at 116 the level after the audition's last bar falls about 20 dB per bar (2 seconds) |
| `reverb_mix` | 100 | | |
| `reverb_lowpass` | 60 | to 100 | |
| chorus | depth 0, speed 0 | fixed | a fixed doubling, the same on every take |
| `pattern_volume` | 96, by `pin_levels` | fixed | see "Level" |

Not tested in this stage: `delay_width` away from centre, `delay_feedback`
above 40, `reverb_mix` above 100, track 2 with long decay in a long reverb.
The sections that first use them should preview those bars.

## Tools

- `tools/win.py RECORDING BAR.STEP:STEPS[:PITCH] ...` measures single
  windows: peak, RMS, stereo balance, strongest partials, and the share of
  energy at a given pitch. Notes arrive about half a step before the grid
  position the recording's side file implies (measured 0.36 to 0.6 steps on
  different takes), so start a window half a step early to catch an attack.
- `tools/flat.py RECORDING` lists flat-topped runs per bar.
- `experiments/` holds the six test scores this stage ran (`e1.py` to
  `e6.py`), for reference; they are not part of the piece.
