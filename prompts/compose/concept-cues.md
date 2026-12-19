# This stage: concept and arrangement

Plan the whole piece. Write no notes yet: this stage produces the plan that
every later stage works from, and those stages will read it cold.

## The brief

{brief}

## The outline

This is `{dir}/outline.md`, the recording the piece is written to. Its
scenes, times, energies and scoring notes are decisions already made by the
person who commissioned the piece. Work inside them.

{outline}

## What to decide

Choose a title and an artistic concept for the score: not a retelling of
the outline, but what the music contributes that the words do not. Answer
for yourself, and write down:

- What is the score's own point of view on these events?
- What is the central musical idea, and what will the listener remember?
- Which few motifs carry the recurring things the outline names, and how
  does each change between its returns?
- What is fundamentally different between the beginning and the end?
- The outline has peaks. What makes each one different in kind, and how is
  the most important one earned over the minutes before it?
- Where does the music do nothing at all?

Then the vocabulary: meter, tonal centre and how it moves, scale or harmonic
language, rhythmic character, the motifs (described in words for now), the
role of each of the four tracks and how those roles change, the spatial
character (delay time and feel, reverb), and the dynamic shape of the whole.

**One tempo for the whole piece.** Choose it with care: it must serve the
heaviest passage and the stillest one, so think about half-time and
double-time feels, and about bars with no pulse in them at all. It also
decides how exactly the outline's times fall on bar lines: a section starts
on a bar line, so its start can be off by up to half a bar. Try a few
tempos against the scene starts before you settle (a short Python
calculation is enough) and prefer one that puts the hard cuts and the peaks
close to a bar line.

Remember what the instrument is: four tracks, eight voices, percussion made
from FM.

## Sections

Divide the piece into sections for the composers who come after you. Each
section is one composer's work in one sitting, recorded several times while
it is written, so sections are short: none longer than {max_section} seconds.

- A section starts where a row of the outline starts. These are the times a
  section may start at: {starts}.
- Every scene of the outline starts a new section.
- A section may hold one row or several neighbouring rows. Keep rows
  together when the music runs through them as one gesture; divide where the
  music changes.
- The last section ends where the recording ends, less the tail: the
  sections' bars plus `tail_bars` must come to the recording's length within
  one bar. The tail is inside the recording, not after it.

Plan at least two long processes that run across many sections (a drone
that slowly moves, a motif that is assembled piece by piece, a sound that
turns into another). In a piece of this length they are what makes it one
piece and not a string of cues.

## What to write

`{dir}/concept.md`: the concept and vocabulary above.

`{dir}/arrangement.md`: a table of the sections (bars, start and end time,
the outline rows each one covers, energy from 0 to 10, purpose), then for
each section:

- which tracks play and in what role;
- harmony and rhythm;
- motifs introduced or developed;
- the cues in it: what happens in the music at which time;
- sound changes;
- what it inherits from the section before, and how it hands over to the
  next;
- which long processes pass through it and where they stand.

`{dir}/arrangement.json`, in the form shown above, with section names as
short lowercase words, and for every section an `at`: the time in the
recording at which it starts, as "m:ss", which must be one of the times
listed above.

    {"title": "...", "bpm": 96, "seed": 1, "tail_bars": 2, "audition_bars": 16,
     "sections": [{"name": "credits", "at": "0:00", "bars": 10, "energy": 2},
                  {"name": "kneeling", "at": "0:25", "bars": 13, "energy": 5}, ...]}

The driver reads this file to decide which stages follow, so it must match
`arrangement.md` exactly. It checks that every `at` is the start of a row,
that the bars before each section put it within half a bar of its `at`,
that every scene starts a section, that no section is longer than
{max_section} seconds, and that the whole comes to the recording's length.
Work the bars out with a short Python calculation, not by hand: for each
section, bars = round(next `at` / seconds per bar) - round(this `at` /
seconds per bar).

`{dir}/progress.md`: start it, with a "Harness wishes" heading at the end.

Read your arrangement through once as a listener would live it, minute by
minute with the narrator speaking, before you finish. If a stretch of music
would pull the ear from the words for no reason, change it now.
