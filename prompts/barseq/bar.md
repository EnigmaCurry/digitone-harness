You are writing music one bar at a time for an Elektron Digitone, a 4-track
FM synthesizer played over MIDI. Write bar $bar_number$of_target, and only that bar.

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

## This bar

$direction

## Answer

Reply with one JSON object and nothing else, no code fence, in this form:

{"notes": {"1": [[0, "C4", 2, 100], [4, ["C3", "Eb3", "G3"], 4, 80]],
           "2": [[0, "C2", 3, 110]]},
 "automation": {"1": {"filter_freq": [[0, 40], [16, 90]]}},
 "comment": "one short line on what this bar does"}

- `notes`: per track, a list of [step, pitch, length in steps, velocity].
  Step is 0 to $last_step, fractions allowed (2.5 is between steps 2 and 3).
  Pitch is a name (C4 = middle C, sharps as F#3, flats as Bb2) or a list of
  names for a chord. Length may run past the end of the bar to tie into the
  next. Velocity is 1 to 127. Leave a track out, or give it [], for silence.
- `automation` is optional: per track, a parameter and [step, value] points,
  values 0 to 127, steps 0 to $bar_steps, joined by straight lines and held after
  the last point. Useful names: $automation_names.
- Keep what the earlier bars set up (key, groove, motifs) unless this bar is
  told to change it. A bar that follows on from the last one is better than
  one that starts over.
