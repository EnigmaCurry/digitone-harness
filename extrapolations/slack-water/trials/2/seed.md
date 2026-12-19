# The seed: track 2

110 bars of 16 steps at 120 bpm, 3:40.0 in all. Steps are counted from 0, bars from 1: bar N starts at step 16 x (N - 1).

This file is written by `extrapolate.py`. The seed itself is in `seed.toml`.

## Sound

Where it differs from the plain starting sound (a sine wave):

`phase_reset = 1`, `algorithm = 1`, `level = 127`, `ratio_a = 7`, `a_level = 95`, `a_decay = 40`, `a_end = 0`, `ratio_b = 60`, `b_level = 127`, `feedback = 127`, `mix = 127`, `filter_base = 60`, `amp_decay = 26`, `amp_sustain = 0`, `amp_release = 8`, `volume = 117`, `delay_send = 20`, `reverb_send = 10`

Automated over the song:

- `a_level`: starts at 95, ends at 95, between 95 and 103; moving between bar 59 and bar 82
- `amp_decay`: starts at 26, ends at 48, between 26 and 62; moving between bar 13 and bar 102
- `amp_release`: starts at 8, ends at 22, between 8 and 22; moving between bar 13 and bar 45
- `delay_send`: starts at 36, ends at 20, between 20 and 84; moving between bar 3 and bar 102
- `filter_base`: starts at 60, ends at 0, between 0 and 60; moving between bar 13 and bar 45
- `mix`: starts at 127, ends at 0, between 0 and 127; moving between bar 13 and bar 45
- `pan`: starts at 64, ends at 64, between 40 and 64; moving between bar 31 and bar 102
- `reverb_send`: starts at 10, ends at 64, between 10 and 64; moving between bar 13 and bar 93
- `volume`: starts at 117, ends at 82, between 70 and 117; moving between bar 13 and bar 102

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

- 393 notes, from G3 to E6; at most 1 struck together
- pitch classes, by how often they are struck: D 25%, A 25%, G 24%, Bb 19%, E 7%
- lengths in steps: 1 to 8, typically 2
- velocities: 33 to 123
- voices: the seed alone uses up to 2 of the Digitone's 8
- where in the bar notes start (step in the bar: how many): 0: 70, 8: 66, 6: 56, 12: 54, 3: 36, 4: 25, 14: 15, 11: 14, 7: 14, 15: 12, 2: 12, 10: 12
- bars in which it holds or strikes no note: 1, 96-102, 104-110

## In groups of 4 bars

| bars | notes struck | pitches |
|---|---:|---|
| 1-4 | 5 | G4 A4 |
| 5-8 | 14 | G4 A4 Bb4 D5 |
| 9-12 | 17 | G4 A4 Bb4 D5 |
| 13-16 | 22 | G4 A4 Bb4 D5 |
| 17-20 | 21 | G4 A4 Bb4 D5 |
| 21-24 | 21 | G4 A4 Bb4 D5 |
| 25-28 | 22 | G4 A4 Bb4 D5 |
| 29-32 | 20 | G4 A4 Bb4 D5 |
| 33-36 | 21 | G4 A4 Bb4 D5 |
| 37-40 | 22 | G4 A4 Bb4 D5 |
| 41-44 | 20 | G4 A4 Bb4 D5 |
| 45-48 | 21 | G4 A4 Bb4 D5 |
| 49-52 | 11 | G4 A4 Bb4 D5 |
| 53-56 | 10 | G3 A3 Bb3 D4 G4 A4 Bb4 D5 |
| 57-60 | 12 | G4 A4 Bb4 D5 E5 |
| 61-64 | 20 | G4 A4 Bb4 D5 E5 |
| 65-68 | 21 | G4 A4 Bb4 D5 E5 |
| 69-72 | 20 | G4 A4 Bb4 D5 E5 |
| 73-76 | 19 | G4 A4 Bb4 D5 E5 |
| 77-80 | 16 | G4 A4 D5 E5 G5 A5 D6 |
| 81-84 | 13 | G4 D5 E5 G5 A5 D6 |
| 85-88 | 9 | G5 A5 D6 E6 |
| 89-92 | 7 | G5 A5 D6 |
| 93-96 | 5 | G5 A5 E6 |
| 97-100 | 0 |  |
| 101-104 | 4 | G4 A4 Bb4 D5 |
| 105-108 | 0 |  |
| 109-110 | 0 |  |
