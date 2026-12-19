# The seed: track 4

110 bars of 16 steps at 120 bpm, 3:40.0 in all. Steps are counted from 0, bars from 1: bar N starts at step 16 x (N - 1).

This file is written by `extrapolate.py`. The seed itself is in `seed.toml`.

## Sound

Where it differs from the plain starting sound (a sine wave):

`phase_reset = 1`, `algorithm = 1`, `a_level = 30`, `amp_attack = 25`, `amp_decay = 127`, `amp_release = 40`, `volume = 77`, `reverb_send = 127`

Vibrato: rate 5.2, depth 0.05, delay 4, fade 4

Automated over the song:

- `a_level`: starts at 30, ends at 30, between 30 and 78; moving between bar 29 and bar 102
- `amp_release`: starts at 40, ends at 25, between 25 and 40; moving between bar 29 and bar 29
- `delay_send`: starts at 0, ends at 0, between 0 and 70; moving between bar 29 and bar 102
- `pan`: starts at 64, ends at 64, between 64 and 88; moving between bar 29 and bar 102
- `reverb_send`: starts at 127, ends at 127, between 45 and 127; moving between bar 29 and bar 102
- `volume`: starts at 77, ends at 77, between 40 and 93; moving between bar 29 and bar 102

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

- 64 notes, from G4 to E6; at most 1 struck together
- pitch classes, by how often they are struck: D 23%, A 22%, G 19%, C 14%, E 12%, Bb 9%
- lengths in steps: 3 to 36, typically 5
- velocities: 40 to 101
- voices: the seed alone uses up to 2 of the Digitone's 8
- where in the bar notes start (step in the bar: how many): 0: 22, 12: 12, 10: 11, 4: 6, 8: 6, 6: 4, 14: 3
- bars in which it holds or strikes no note: 1-6, 9-10, 13-27, 29-30, 32-33, 35, 37-38, 40, 46-47, 51-53, 56-62, 65, 76, 79-82, 100-102, 105-110

## In groups of 4 bars

| bars | notes struck | pitches |
|---|---:|---|
| 1-4 | 0 |  |
| 5-8 | 1 | E6 |
| 9-12 | 1 | E6 |
| 13-16 | 0 |  |
| 17-20 | 0 |  |
| 21-24 | 0 |  |
| 25-28 | 1 | D5 |
| 29-32 | 1 | D5 |
| 33-36 | 3 | C5 D5 |
| 37-40 | 3 | A4 C5 D5 |
| 41-44 | 7 | G4 A4 C5 D5 |
| 45-48 | 2 | G4 D5 |
| 49-52 | 0 |  |
| 53-56 | 1 | A4 |
| 57-60 | 0 |  |
| 61-64 | 2 | G4 A4 |
| 65-68 | 3 | G4 A4 C5 |
| 69-72 | 4 | G4 A4 C5 D5 |
| 73-76 | 3 | C5 D5 E5 |
| 77-80 | 3 | G4 A4 Bb4 |
| 81-84 | 5 | G4 A4 Bb4 D5 E5 |
| 85-88 | 9 | G4 A4 Bb4 D5 E5 |
| 89-92 | 8 | G4 A4 Bb4 C5 D5 E5 |
| 93-96 | 4 | G4 A4 Bb4 |
| 97-100 | 2 | D5 E5 |
| 101-104 | 1 | E6 |
| 105-108 | 0 |  |
| 109-110 | 0 |  |
