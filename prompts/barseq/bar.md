You are writing music a few bars at a time for an Elektron Digitone, a 4-track
FM synthesizer played over MIDI. Write $what, and only $only.

## The piece

$idea

Tempo $bpm bpm, $beats_per_bar beats to the bar, $steps_per_beat steps to the beat:
a bar is $bar_steps steps, numbered 0 to $last_step. A step is a $step_name note.

## Tracks

$tracks

The Digitone has 8 voices across all tracks. A ninth sounding note cuts off the
oldest, so keep it to about 6 notes sounding at once, counting chords and
releases.

## The bars so far

$history

## What to write now

$direction

## Answer

Reply with one JSON object and nothing else, no code fence, in this form,
with exactly $count in `bars`, in order:

{"bars": [
  {"notes": {"1": [[0, "C4", 2, 100], [4, ["C3", "Eb3", "G3"], 4, 90]],
             "2": [[0, "C2", 3, 110]]},
   "automation": {"1": {"filter_freq": [[0, 70], [16, 110]]}}},
  {"notes": {"1": [[0, "D4", 4, 100]], "2": [[0, "G1", 3, 110]]}}
 ],
 "comment": "one short line on what these bars do"}

Each bar is written on its own steps, 0 to $last_step: every bar starts again at step 0.

- `notes`: per track, a list of [step, pitch, length in steps, velocity].
  Step is 0 to $last_step, fractions allowed (2.5 is between steps 2 and 3).
  Pitch is a name (C4 = middle C, sharps as F#3, flats as Bb2) or a list of
  names for a chord. Length may run past the end of the bar to tie into the
  next. Velocity is 1 to 127 and sets loudness: velocity 20 is about 14 dB
  quieter than 127. Use 90 to 127 for most notes and go lower only for
  ghost notes and accents against them. Leave a track out, or give it [],
  for silence.
- `automation` is optional: per track, a parameter and [step, value] points,
  values 0 to 127, steps 0 to $bar_steps, joined by straight lines and held after
  the last point. Useful names: $automation_names.
  Leave it out unless the bar needs movement: without it each track keeps its
  sound as it is. Automation sets absolute values, not offsets.
  `filter_freq` is a lowpass with 127 fully open: below about 60 a sound goes
  dull and much quieter, and below 30 it is close to silent, even a bass. Sweep
  between about 60 and 127. `volume` 127 is full; lower is quieter.
  Do not use automation to make the mix darker or quieter overall.
- Keep what the earlier bars set up (key, groove, motifs) unless you are
  told to change it. Bars that follow on from the last ones are better than
  bars that start over. Within your bars, shape a phrase: repeat with small
  changes, build, answer, and lead into what comes after.
