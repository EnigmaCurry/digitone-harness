# This stage: sounds and motifs

Read `{dir}/concept.md` and `{dir}/arrangement.md` first. Then design the
four instruments and the thematic material, and make a short audition for a
person to listen to. After this stage a person listens to the audition and
either approves it or sends notes back; the sections are only composed after
that.

## Sounds

Design four sounds that leave room for each other: think about each one's
register, envelope, brightness and place in the stereo field, and how many
voices it needs. Study the sounds in `songs/*.toml` and `patches.py`; the
songs' comments explain why their values are what they are.

Experiment on the Digitone rather than guessing. Write a small
`{dir}/audition.py`, run `./compose.py preview {name} --audition`, read the
measurements, change one thing, run it again. A sound that measures at
-40 dBFS or has no energy where you meant it to have some is a sound that
does not work, whatever the parameter values suggest.

Each run takes as long as the music it plays, and this stage should take
about fifteen minutes in all. Keep experiments to a few bars, test several
questions in one run rather than one per run, and plan on about six runs.
Spend them on what the concept depends on most; note what you did not get to
test rather than testing everything.

For each sound decide which parameters will be automated over the piece and
between what limits, and check the extremes of those ranges in the audition,
not only the starting point.

Put the starting sounds and effects in `{dir}/common.py` (`def setup(s)`).

## Motifs

Write the thematic material as phrases in `common.py`: a main motif, an
answering phrase, a bass movement, a rhythmic figure, the harmony. A few
related ideas are better than many unrelated ones. They need to be
distinctive enough to stay recognisable when they are displaced, stretched,
inverted, thinned out, or moved to another instrument, because the sections
will do exactly that.

## The audition

Finish with an `audition.py` of about 16 bars (set `audition_bars` in
`arrangement.json` if you need another length) made for a listener who will
judge the palette in under a minute:

- each sound alone for a bar or two, in the register it will be used in;
- the main motif on the instrument that will carry it;
- a few bars of everything together at the energy of the busiest section;
- the two or three most important automated changes, compressed (for example
  the pad's filter opening over four bars).

The driver records it as `{dir}/previews/audition.wav`.

## What to write

`{dir}/instruments.md`: for each track, its role, register, envelope, voices
needed, starting values and why, the parameters to automate and their ranges,
and what the measurements showed.

`{dir}/motifs.md`: each motif in words and as notes, what it is for, and the
transformations you expect to be useful.

`{dir}/common.py`, `{dir}/audition.py`, and an entry in `{dir}/progress.md`
that tells the listener what to listen for in the audition and what you are
least sure of.
