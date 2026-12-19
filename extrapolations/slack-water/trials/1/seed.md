# The seed: track 1

110 bars of 16 steps at 120 bpm, 3:40.0 in all. Steps are counted from 0, bars from 1: bar N starts at step 16 x (N - 1).

This file is written by `extrapolate.py`. The seed itself is in `seed.toml`.

## Sound

Where it differs from the plain starting sound (a sine wave):

`phase_reset = 1`, `level = 127`, `volume = 126`, `amp_decay = 80`, `amp_sustain = 0`, `amp_release = 15`, `drive = 20`, `lfo1_dest = 42`, `lfo1_wave = 4`, `lfo1_mode = 3`, `lfo1_speed = 127`, `lfo1_mult = 4`, `a_level = 40`

Automated over the song:

- `amp_decay`: starts at 80, ends at 80, between 66 and 80; moving between bar 13 and bar 91
- `drive`: starts at 20, ends at 20, between 20 and 90; moving between bar 13 and bar 95
- `lfo1_depth`: starts at 64, ends at 64, between 64 and 76; moving between bar 13 and bar 91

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

- 370 notes, from F1 to C2; at most 1 struck together
- pitch classes, by how often they are struck: G 87%, C 6%, F 5%, Bb 1%
- lengths in steps: 1 to 5, typically 2
- velocities: 52 to 112
- voices: the seed alone uses up to 2 of the Digitone's 8
- where in the bar notes start (step in the bar: how many): 0: 95, 10: 92, 8: 67, 4: 54, 12: 52, 14: 10
- bars in which it holds or strikes no note: 49-58, 106-110

## In groups of 4 bars

| bars | notes struck | pitches |
|---|---:|---|
| 1-4 | 8 | G1 |
| 5-8 | 8 | F1 G1 |
| 9-12 | 8 | F1 G1 |
| 13-16 | 12 | F1 G1 |
| 17-20 | 20 | F1 G1 |
| 21-24 | 21 | F1 G1 |
| 25-28 | 20 | F1 G1 |
| 29-32 | 20 | F1 G1 Bb1 |
| 33-36 | 20 | F1 G1 Bb1 |
| 37-40 | 20 | F1 G1 Bb1 |
| 41-44 | 20 | F1 G1 Bb1 |
| 45-48 | 14 | F1 G1 |
| 49-52 | 0 |  |
| 53-56 | 0 |  |
| 57-60 | 10 | G1 |
| 61-64 | 20 | G1 |
| 65-68 | 23 | G1 C2 |
| 69-72 | 22 | G1 C2 |
| 73-76 | 21 | G1 C2 |
| 77-80 | 20 | G1 C2 |
| 81-84 | 16 | G1 C2 |
| 85-88 | 13 | G1 C2 |
| 89-92 | 10 | G1 C2 |
| 93-96 | 7 | G1 C2 |
| 97-100 | 8 | G1 C2 |
| 101-104 | 8 | G1 |
| 105-108 | 1 | G1 |
| 109-110 | 0 |  |
