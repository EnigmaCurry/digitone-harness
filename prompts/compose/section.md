# This stage: compose section {index} of {count}, `{section}`

Write `{file}`: `def compose(sec, s)`, {bars} bars long.

The section before is `{previous}`; the one after is `{next}`.

{cues}
## Before you write

Read, in this order:

1. `{dir}/concept.md` and `{dir}/arrangement.md`: what this section is for.
2. `{dir}/instruments.md`, `{dir}/motifs.md` and `{dir}/common.py`: the
   material you have to work with.
3. `{dir}/continuity.md`: the exact state the previous section left.
4. The source of the previous section (in `{dir}/sections/`): its actual
   notes and automation, not just the description of them.
5. The plan for the next section, so that you can prepare it.
6. `{dir}/progress.md`, for anything earlier stages wanted you to know,
   including notes from the person who listened.

## Composing it

Compose the section as a small piece in its own right, with a beginning, a
process of change, and an arrival or a departure, while keeping its place in
the whole. The brief in `{dir}/brief.md` describes the music; read the parts
on timescales, repetition, negative space and transitions again now.

Things that are easy to get wrong:

- **Inherit, do not reset.** Start every automated parameter from where the
  previous section left it (`sec.ramp` does this when you give no `frm`).
  Pick up its harmony, its rhythmic cycles and their phase. If a cycle of 24
  steps was running, work out where in the cycle this section begins.
- **Prepare the next section.** If the plan says the next section brings in
  something new, let it be foreshadowed here, and leave room for ramps the
  next section will start: a ramp of yours that runs past this section's end
  blocks the next section from touching that parameter until it finishes.
- **Change on several timescales at once.** Small variation between
  repetitions, phrases of 4 to 16 bars, and a slow change across the whole
  section. Write the slow changes as automation over many bars.
- **Do not fill the length by tiling one bar.** Use `sec.repeat` with `vary`,
  cycles of different lengths, notes left out, and deliberate stretches where
  nothing changes. Equally, do not randomise everything: a groove needs an
  anchor.
- **Count voices.** Chords, long releases and echoes of dense passages add
  up. `./compose.py build {name}` reports the bars where the count goes over
  eight.
- **Write music a reader can follow.** Name phrases, use the phrase
  functions, and comment what each block is for, bar by bar. The reviewer and
  the later stages read this file.

## Check it

1. `./compose.py build {name}` until there are no PROBLEM lines.
2. `./compose.py preview {name} --section {section}` and read the
   measurements against what you intended. Does the level follow the energy
   planned for this section, relative to the sections already recorded
   (their measurements are in `{dir}/previews/`)? Is each track's band
   present when that track plays? Any clicks, silence you did not intend, or
   a peak near 0 dBFS? Is the first bar continuous with the end of the
   previous section?
3. Revise and preview again until the measurements match the intention. Two
   or three rounds is normal.

## Before you finish

Rewrite the "State at the end of `{section}`" entry in `{dir}/continuity.md`
(keep earlier sections' entries): harmony and tonal centre, the last phrase
of each track, notes that ring into the next section, each rhythmic cycle and
its phase at the boundary, the value of every automated parameter at the
boundary and whether it is still moving, the state of the effects, what has
been heard and what is still being held back, and what the next section is
expected to do first.

Add an entry to `{dir}/progress.md`: what you composed, what the
measurements showed, what you are unsure of.
