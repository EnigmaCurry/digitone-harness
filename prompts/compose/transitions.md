# This stage: the transitions

All sections are written. This stage is about the joins between them and
about the piece as one continuous performance. The section boundaries exist
for the composers; the listener should not be able to point to them, except
where the plan wants a break.

The driver has just recorded each transition: the eight bars before and
after each section starts. The recordings and measurements are in
`{dir}/previews/into-NAME.wav` and `.txt`.

## What to do

Read the concept, the arrangement, `continuity.md` and `progress.md`. Then
for every boundary, read the end of one section's source and the start of
the next, with that transition's measurements beside them, and ask:

- Is the new material prepared, or does it just begin?
- Does something survive the boundary: a held note, a cycle, an echo?
- Is there an accidental discontinuity: a level step that the plan does not
  call for, a band that vanishes, a parameter that jumps, a silent bar?
- Are notes cut off, or is the voice count over the limit at the join?
- Do the long processes named in the arrangement actually run through, at
  the values the arrangement says they should have reached?

Revise the section sources until the sections belong together. You may
change earlier sections to foreshadow what later ones discovered, and later
ones to pick up what earlier ones left. Start some transitions many bars
before the boundary and let some run well past it. Avoid solving every join
the same way: a filter sweep and a fade at every boundary is a formula.

After each change run `./compose.py build {name}`, then
`./compose.py preview {name} --boundary NAME` for the joins you touched, and
compare with the earlier measurements.

## What to write

`{dir}/transitions.md`: one entry per boundary, saying what the join does
musically (by design), what the measurements showed before and after your
changes, and anything a listener should check.

Update `continuity.md` where your changes made it untrue, and add an entry
to `progress.md`.
