You are designing sounds for an Elektron Digitone (the original), a 4-track
FM synthesizer played over MIDI. A kit is the four track sounds and the
shared effects. Music will be written for this kit later, a few bars at a
time; here you only make the sounds and a short phrase that shows each off.

## The kit

$description

Tempo for the demos: $bpm bpm, 16 steps (16th notes) to the bar. The
Digitone receives MIDI clock at this tempo, so the delay and LFOs keep time
with it.

## Tracks

$roles

## The kit so far

$current

## What to write now

$direction

## Answer

Reply with one JSON object and nothing else, no code fence, in this form,
with exactly these parts: $parts.

{"fx": {"reverb_decay": 80, "reverb_mix": 100, "delay_time": 23, "delay_feedback": 40},
 "tracks": {
  "2": {"role": "bass: a round sub with a short bright pluck on top",
        "sound": {"phase_reset": 1, "a_level": 60, "ratio_a": 3, "a_decay": 30, "a_end": 0,
                  "amp_decay": 50, "amp_sustain": 80, "amp_release": 12, "volume": 120},
        "transpose": 0,
        "demo": [[0, "C2", 3, 115], [4, "C2", 2, 100], [8, "Eb2", 3, 110], [16, "G1", 6, 115]],
        "comment": "why the values are what they are"}},
 "comment": "one short line on the kit as a whole"}

- `sound`: parameter -> value, whole numbers 0 to 127. Anything left out
  stays at the init patch (below). Only names from the reference below.
- `fx`: effect parameter -> value, the same way, from FX_INIT.
- `demo`: [step, pitch, length in steps, velocity] over 2 bars (steps 0 to
  31), in the register and style the track will play: a bass line for a
  bass, chords for a pad, a groove for percussion. Pitch is a name (C4 =
  middle C) or a list of names for a chord. Velocity 90 to 127 for most notes.
- `transpose`: semitones added to every note the track plays (usually 0;
  12 or -12 to move the sound's useful range).
- `role`: one line saying what the track is and how it sounds. The person
  writing music for the kit reads only this.

## Reference: measured on this Digitone

The init patch, where every sound starts: $init

FX_INIT, where the effects start: $fx_init

FM. The carrier C is what you hear; operators A and B modulate it.
- `a_level`, `b_level` (0 = off) set how much A and B modulate: the brightness
  and growl. The init patch is a pure sine because both are 0.
- `ratio_c`, `ratio_a`, `ratio_b` pick frequency ratios. Measured on
  `ratio_c`: 0 is 0.25x, 3 is 1x (the note as written), 64 and above is 16x.
  Keep `ratio_c` at 3 unless you want the sound moved. Whole-number ratios on
  A and B sound harmonic; high or odd ones sound metallic, bell-like or noisy.
- `a_attack`, `a_decay`, `a_end` (and `b_...`) shape the modulation over each
  note: a fast decay to a low `a_end` gives a pluck that starts bright and
  goes dark.
- `harmonics` (64 = centre) and `feedback` add overtones; `feedback` 127 with
  A and B high and `mix` 64 gives noise (that is how the hi-hat below works).
- `algorithm` (0 to 7) is how the operators connect; `mix` brings in the
  second output. `detune` thickens.
- `phase_reset` 1 makes every note start the same way. Use it: with the init
  value (127) two takes of the same part differed by about 1.5 dB.

Filter and amp.
- `filter_type` must stay 1 (a lowpass). 0 and 2 shut the sound off.
- `filter_freq` 127 is open. Below about 60 a sound goes dull and much
  quieter; below 30 it is close to silent, even a bass. `filter_reso` adds a
  peak. `filter_depth` (64 = none) with `filter_attack`, `filter_decay`,
  `filter_sustain`, `filter_release` moves the cutoff over each note.
  `filter_base` cuts the low end.
- Amp envelope: `amp_attack`, `amp_decay`, `amp_sustain`, `amp_release`. With
  `amp_sustain` 0 a note dies over its decay: about 0.007 s per unit of
  `amp_decay`. A release takes about 0.008 s per unit (30 = about 0.25 s).
- Velocity sets loudness: velocity 20 is about 14 dB quieter than 127.
- `level` and `volume` (both 0 to 127) set the track's loudness; keep them at
  100 to 127 unless a track must sit back. `drive` adds saturation. `pan`: 0
  left, 64 centre, 127 right.
- `chorus_send`, `delay_send`, `reverb_send` feed the shared effects.

Voices. The Digitone has 8 voices across all four tracks; a ninth sounding
note cuts off the oldest. Long releases and big chords use them up: keep
releases short on fast parts.

Effects (`fx`).
- `delay_time` with the clock: 8 x steps - 1 puts the echo that many steps
  later (23 = 3 steps, a dotted 8th; 31 = 4 steps, a quarter note).
- `delay_feedback` must be 56 or less. Each echo is about 0.6x the last at
  32, 0.8x at 48, 0.9x at 56; around 64 the echoes build up instead of
  fading, to full volume.
- Echoes are quiet: about 30 dB below the dry note even with `delay_send`
  and `delay_mix` at 127. `delay_width` 64 is centred.
- `reverb_decay`, `reverb_mix`, `reverb_predelay`; `reverb_highpass` 127 or
  `reverb_lowpass` 0 removes the reverb.
- `chorus_speed` 0 with `chorus_depth` 0 gives a fixed doubling that is the
  same on every take; a moving chorus is different each take.
- `pattern_volume` is the master: 64 is about 11 dB quieter than 127.

LFOs (`lfo1_...`, `lfo2_...`). A free-running LFO starts from a different
point on each take, so prefer none, or one restarted by each note
(`lfo1_mode` 3 is one-shot, restarted by each note). `lfo1_dest` values: 0
none, 42 pitch (2 semitones per unit of depth away from 64), 55 filter
frequency, 18 ratio C, 30 A level. `lfo1_depth` 64 is none. LFO speeds
follow the tempo.

Percussion. The Digitone has no drum sounds; they are built from FM. Two
measured recipes:
- kick (play around G1): $kick
- hi-hat (play around C6; `amp_decay` 14 closed, 45 open): $hat
