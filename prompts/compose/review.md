# This stage: review the whole piece

The piece is complete and the transitions have been worked on. The driver
has just recorded the whole thing: `{dir}/previews/full.wav`, with
measurements in `{dir}/previews/full.txt`, including a summary per section.

Review it as a producer would, with the limits of your position in mind: you
can read the score and the measurements, and you cannot hear it.

## What to check

Against the arrangement's plan, from the measurements:

- Does the level per section follow the planned energy curve? Where is the
  loudest stretch, and is it the moment the concept says matters most?
- Does the balance between bands move over the piece as the concept intends
  (for example, a space that opens up should show in the high bands)?
- Any peak above -3 dBFS, flat-topped samples, clicks away from drum hits,
  silent bars that were not planned, level steps of 9 dB or more?
- Is the ending given enough time to decay?

From the score:

- Are there stretches that exist only to fill time? Find the longest run of
  bars in which nothing changes on any timescale, and decide whether it is
  deliberate.
- Does the second half develop material from the first, or just add new
  material?
- Is the central motif recognisable where the concept says it returns?
- Is the most interesting sound given room, or always covered?

## What to do

Revise the weakest passages: at most three, chosen for how much they matter
to the whole. Build after each change and preview the bars you changed
(`./compose.py preview {name} --bars A:B`). Do not re-record the whole piece;
the driver's recording stands for everything you did not touch.

## What to write

`{dir}/listening-guide.md`: a timestamped guide for a listener, section by
section: what happens, what to listen for, where the long processes can be
noticed. Use the real times from `./compose.py build {name}`.

`{dir}/retrospective.md`: what the piece is, what worked by the
measurements, what you changed in this stage, and the weaknesses that
remain. Be specific about what only a listener can settle, and list those
points first: that list is what the person will check when they play it.

Add a final entry to `progress.md`.
