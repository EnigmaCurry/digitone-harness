# The seed: track 3

110 bars of 16 steps at 120 bpm, 3:40.0 in all. Steps are counted from 0, bars from 1: bar N starts at step 16 x (N - 1).

This file is written by `extrapolate.py`. The seed itself is in `seed.toml`.

## Sound

Where it differs from the plain starting sound (a sine wave):

`phase_reset = 1`, `algorithm = 1`, `a_level = 45`, `filter_freq = 62`, `filter_reso = 10`, `amp_attack = 105`, `amp_decay = 127`, `amp_release = 50`, `volume = 72`, `reverb_send = 30`

Automated over the song:

- `a_level`: starts at 45, ends at 45, between 45 and 85; moving between bar 11 and bar 93
- `amp_release`: starts at 50, ends at 120, between 32 and 120; moving between bar 58 and bar 105
- `chorus_send`: starts at 0, ends at 80, between 0 and 80; moving between bar 33 and bar 91
- `filter_freq`: starts at 62, ends at 66, between 62 and 95; moving between bar 3 and bar 105
- `reverb_send`: starts at 30, ends at 56, between 30 and 56; moving between bar 49 and bar 105
- `volume`: starts at 72, ends at 48, between 48 and 72; moving between bar 91 and bar 105

## Effects (shared by all four tracks, and fixed)

`delay_time = 23`, `delay_feedback = 30`, `delay_mix = 100`, `delay_width = 64`, `reverb_decay = 62`, `reverb_mix = 100`, `reverb_lowpass = 60`, `chorus_depth = 0`, `chorus_speed = 0`, `chorus_mix = 100`, `pattern_volume = 127`

Automated over the song:

- `delay_feedback`: starts at 30, ends at 40, between 30 and 52; moving between bar 29 and bar 98
- `delay_width`: starts at 64, ends at 104, between 64 and 104; moving between bar 59 and bar 89
- `pattern_volume`: starts at 116, ends at 127, between 116 and 127; moving between bar 50 and bar 58
- `reverb_decay`: starts at 62, ends at 112, between 62 and 112; moving between bar 13 and bar 98
- `reverb_lowpass`: starts at 60, ends at 90, between 60 and 90; moving between bar 29 and bar 91
- `reverb_mix`: starts at 100, ends at 106, between 100 and 112; moving between bar 49 and bar 98

## Notes

- 48 notes, from G3 to E5; at most 2 struck together
- pitch classes, by how often they are struck: D 38%, E 21%, Eb 19%, G 11%, A 11%
- lengths in steps: 15 to 436, typically 31
- velocities: 62 to 100
- voices: the seed alone uses up to 5 of the Digitone's 8
- where in the bar notes start (step in the bar: how many): 0: 45, 12: 2, 2: 1
- bars in which it holds or strikes no note: 1-2, 58, 98, 106-110

## In groups of 4 bars

| bars | notes struck | pitches |
|---|---:|---|
| 1-4 | 3 | D4 G4 A4 |
| 5-8 | 1 | Eb4 |
| 9-12 | 2 | D4 Eb4 |
| 13-16 | 4 | D4 Eb4 G4 A4 |
| 17-20 | 2 | D4 Eb4 |
| 21-24 | 2 | D4 Eb4 |
| 25-28 | 2 | D4 Eb4 |
| 29-32 | 4 | D4 Eb4 G4 A4 |
| 33-36 | 2 | D4 Eb4 |
| 37-40 | 2 | D4 Eb4 |
| 41-44 | 2 | D4 Eb4 |
| 45-48 | 0 |  |
| 49-52 | 0 |  |
| 53-56 | 0 |  |
| 57-60 | 3 | E4 G4 A4 |
| 61-64 | 2 | D4 E4 |
| 65-68 | 2 | D4 E4 |
| 69-72 | 2 | D4 E4 |
| 73-76 | 2 | D4 E4 |
| 77-80 | 2 | D4 E4 |
| 81-84 | 4 | D4 E4 G4 A4 |
| 85-88 | 2 | D4 E4 |
| 89-92 | 2 | D4 E4 |
| 93-96 | 2 | D4 E4 |
| 97-100 | 4 | G3 D4 A4 E5 |
| 101-104 | 0 |  |
| 105-108 | 0 |  |
| 109-110 | 0 |  |
