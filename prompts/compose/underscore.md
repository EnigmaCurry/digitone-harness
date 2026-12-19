## This piece is a score under a recording

The piece is not free-standing. It is written to a recording that already
exists and is {length} long ({seconds} seconds), and it is played from that
recording's first second to its last. `{dir}/outline.md` is the scoring
outline: the recording divided into scenes and rows, each row with its
times, what happens in it, an energy from 1 to 10 and an emotion. Read it in
full before anything else. `{dir}/cues.json` is the same rows as data.

What that changes:

- **The form is given.** You do not choose how long the piece is or where
  its turns fall. You choose how the music meets each one.
- **Time is fixed to the bar.** The piece has one tempo, so every second of
  the recording is a bar and a step: step 0 of the piece is 0:00 of the
  recording. `./compose.py at {name} 3:13 4:29` prints where any times fall
  (section, bar, step). Use it instead of working it out by hand.
- **A row's energy is a level you will be measured on.** Every preview ends
  with a table "Against the outline": each row in the recording, its planned
  energy and what the music measured there. Two rows whose energy differs by
  {energy_step} or more must differ in level the same way, or the stage fails.
- **Events in the outline are cues.** Where it names a moment (a scream cut
  off, a silence, a word that returns), something in the music happens at
  that step: a hit, an entry, a stop, a change of colour. A cue that lands a
  beat late reads as a mistake. Anticipating one by a beat or a bar is a
  choice; say so in a comment when you make it.
- **Silence is material.** The outline says where the recording goes quiet
  on purpose. Decide for each such gap whether the music stops with it or is
  the only thing left, and write that down in the arrangement.

{voice}
