# This stage: concept and arrangement

Plan the whole piece. Write no notes yet: this stage produces the plan that
every later stage works from, and those stages will read it cold.

The piece must last {minutes} minutes.

## The brief

{brief}

## What to decide

Choose a title and an artistic concept. Answer for yourself, and write down:

- What place or environment does the music evoke?
- What journey does the listener take through it?
- What is the central musical idea, and what will the listener remember?
- What is fundamentally different between the beginning and the end?
- What is the most important moment, and how is it earned?

Then the vocabulary: tempo, meter, tonal centre, scale or harmonic language,
rhythmic character, the main and secondary motifs (described in words for
now), the role of each of the four tracks and how those roles change, the
spatial character (delay time and feel, reverb), and the dynamic shape of the
whole.

Remember what the instrument is: four tracks, eight voices, percussion made
from FM. A kick, a bass, hats and a pad already use all four tracks, so
decide what the piece can do without, and when a track changes role.

Then divide the piece into sections, usually six to twelve, of different
lengths. Every section needs a purpose that the piece would miss. Do not give
every section the same length or the same build-and-release shape. Plan at
least two long processes that run across several sections (a sound slowly
becoming a melody, two cycles drifting into alignment, a space opening up).

## What to write

`{dir}/concept.md`: the concept and vocabulary above.

`{dir}/arrangement.md`: a table of the sections (bars, start and end time,
energy from 0 to 10, purpose), then for each section:

- which tracks play and in what role;
- harmony and rhythm;
- motifs introduced or developed;
- sound changes;
- what it inherits from the section before, and how it hands over to the
  next (the transition is part of the plan, not an afterthought);
- which long processes pass through it and where they stand.

`{dir}/arrangement.json`, in the form shown above, with section names as
short lowercase words. The driver reads this file to decide which stages
follow, so it must match `arrangement.md` exactly. The driver checks that the
total length is within {minutes} minutes: bars x beats per bar x 60 / bpm,
including `tail_bars` of silence at the end for the echoes.

`{dir}/progress.md`: start it, with a "Harness wishes" heading at the end.

Read your arrangement through once as a listener would live it, minute by
minute, before you finish. If a stretch has no reason to exist, cut or change
it now.
