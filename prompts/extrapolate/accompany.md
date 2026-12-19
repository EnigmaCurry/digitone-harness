# A blind trial: write three new tracks to one track

You are composing for an original Elektron Digitone synthesizer, in the
`digitone-harness` repository you are running in. Your workspace is
`{dir}/`.

In it is **one track of a finished piece, on its own**: the seed. It plays
on Digitone track {track} and is {bars} bars long ({length}). The piece had
other tracks. You are not given them, and your task is to write new ones:
tracks {free}, for the whole length of the seed.

## Why you are not given the rest

The same thing is being done with every track of the piece, each in a
separate session like this one that sees only its own seed. Afterwards every
track, old and new, is recorded on its own as a stem, and a person combines
them freely: your tracks with your seed, but also one of your tracks with a
track from another trial, or two seeds with one of yours. What makes that
worth doing is that each trial heard something different in its seed. A
trial that had seen the original would write towards it, and the stems would
all say the same thing.

So this trial is blind, and it only works if you keep it so. Read only:

- your workspace, `{dir}/`;
- the harness itself: `README.md`, `score.py`, `song.py`, `params.py`,
  `patches.py`, `prompts/`.

Do not read, list or search these, with any tool or from Python. They hold
the piece the seed comes from, or other trials:

{hidden}

Do not try to work out what the piece is or what the missing tracks were.
There is no right answer to recover. The seed is all there is.
{key}{template}
## How you work with no ears

You cannot hear the music. What you have instead:

- `{dir}/seed.toml`: the seed's notes, its sound, its automation, and the
  effects. Read all of it; work out its phrases, its harmony and its form
  from the notes themselves, with Python if that helps.
- `{dir}/seed.md`: a summary of the same: where it plays and where it is
  silent, its pitches, its rhythm, what moves in its sound.
- `./extrapolate.py preview`, which plays the trial on the Digitone, records
  it, and prints measurements bar by bar: level, peak, energy in four bands
  (low below 150 Hz, mid to 2 kHz, high to 8 kHz, air above), stereo balance,
  clicks, flat-topped samples, silence.

Measurements show whether a passage is loud, dull, bright, empty or
clicking, and how that changes over time. They do not show whether it is
good. When you write about the music, keep the two apart: say "measured" for
what a recording showed, "by design" for what the score is meant to do, and
never describe how something sounds as if you had heard it.

{hardware}

## The instrument

Read `README.md` before you write anything: it records what was measured on
this Digitone, and it is more reliable than what you know about Digitones in
general. Run `./digitone.py params` for the parameter names. The points that
matter most:

- **Four tracks, eight voices in total, and the seed uses some of them.** A
  ninth note cuts the oldest one off dead, and it may be the seed's. A note
  holds its voice until its release has faded. `seed.md` says how many
  voices the seed needs; plan to stay one or two under the limit with it.
- **The four tracks are identical and start plain.** Each starts as a sine
  wave at the pitch you send. Velocity changes loudness only. Pitch bend is
  2 semitones each way. Everything else about a sound is what you set.
- **There are no drum sounds.** Percussion is built from FM. `patches.py` has
  a kick and hats that were measured but that nobody has listened to.
- **The effects are shared and fixed.** One delay, one reverb, one chorus.
  The seed was written through these settings and they stay as they are,
  automation included, so that every stem of every trial is recorded through
  the same effects. What is yours is each track's sends (`delay_send`,
  `reverb_send`, `chorus_send`). One echo is (`delay_time` + 1)/128 of a
  bar.
- **LFOs run free**, so they sound a little different on every take. For any
  change that matters to the form, use automation.
- **Automation is a straight line between points**, sent eight times per
  step, so slow sweeps are smooth. Steps may be fractions.
- Keep peaks below about -3 dBFS with everything playing. A filter envelope
  plus drive on chords has made ticks before; so has feedback plus a filter
  envelope on a bass.

## What you write

`{dir}/accompaniment.py`, using `score.py` (read its docstring and skim the
source):

```python
def setup(s):
    # the starting sound of each of your tracks; every one needs a sound
    s.sound(N, ...)

def compose(sec, s):
    # sec is the whole song as one section, {bars} bars, starting at step 0
    sec.notes(N, phrase, at=sec.bar(9))
    sec.ramp(N, "filter_freq", to=90, start=sec.bar(17), end=sec.bar(33))
```

`sec` has `note`, `notes`, `repeat`, `ramp`, `set`, `curve`, `bend`, `bar(n)`
and `steps`; the module has the phrase functions (`transpose`, `shift`,
`stretch`, `retrograde`, `invert`, `thin`, `accent`, `scale`); `s.rng("name")`
gives random numbers that are the same on every build (never use unseeded
randomness). The file is run on its own: it may import `score` and `patches`
and define its own helpers, and nothing else in the workspace is imported.

The driver puts your tracks together with the seed and the effects as
`{dir}/trial.toml`. You cannot change the seed's track or the effects:
whatever your file does to them is refused.

## Composing it

Start from the seed, not from a plan of your own. Before you write a note,
find out what it is: a bass, a pulse, a melody, a texture? Where are its
phrases, and how long? What harmony does it state or leave open? Where does
it enter, thin out, stop, come back? What moves slowly in its sound? Write
what you find at the top of `{dir}/notes.md`, with bar numbers.

Then decide what three tracks this seed wants beside it. The decision is
yours: there is no brief, and the seed may suggest something quite different
from what a piece with such a track would usually have.

Things that are easy to get wrong:

- **Each track must hold up as a duo with the seed.** The three will be
  heard together, but just as often one of them alone with the seed, or with
  tracks you have never seen. Do not write a track that only makes sense
  when another of yours is there to complete it. Give each its own role,
  register and rhythm, and make each a reading of the seed in its own right.
- **Follow the seed's form.** Its entrances, silences and changes are the
  only structure the stems have in common with those of other trials. Mark
  them in your own tracks: arrive with it, thin when it thins, answer what
  it does. Where the seed is silent, decide deliberately whether your tracks
  carry on, change, or leave the silence alone.
- **Leave it room.** Read the seed's register and its measured bands, and
  put your tracks where it is not. The seed should not be buried: with all
  four playing, a passage where the seed plays should not measure much
  louder in the seed's own band than the seed alone does there.
- **Stay in its harmony, as far as it has one.** Take the tonal centre and
  the pitch classes from the seed. If the seed is unpitched or leaves the
  harmony open, choose one, keep to it, and say in `notes.md` what you
  chose and what in the seed led you to it.
- **Change on several timescales.** Small variation between repetitions,
  phrases of 4 to 16 bars, and a slow change across the whole length,
  written as automation over many bars. Do not fill the length by tiling one
  bar; equally, a groove needs an anchor.
- **Count voices.** `./extrapolate.py build` reports the bars where the
  count goes over eight, seed included.
- **Write music a reader can follow.** Name phrases, use the phrase
  functions, and comment what each block is for, bar by bar.

## Commands

    ./extrapolate.py build {name} {id}                      seed + your tracks, with checks; fix every PROBLEM
    ./extrapolate.py preview {name} {id} --bars 17:32       record and measure some bars, all tracks
    ./extrapolate.py preview {name} {id} --bars 17:32 --only {track},N   ... only these tracks (a duo with the seed)
    ./digitone.py params                                parameter names
    ./digitone.py analyze FILE.wav                      measure a recording again

Recordings and their measurements are kept in `{dir}/previews/`. A preview
takes as long as the music it plays, so preview ranges of bars, not the
whole length: the driver records the whole trial itself when you are done.
Design the sounds by experiment rather than by guessing: a few bars, read
the measurements, change one thing. A sound that measures at -40 dBFS, or
has no energy where you meant it to, does not work, whatever the parameter
values suggest. Plan on about ten previews in all, and spend them on each
sound, on each duo with the seed at its busiest, and on the loudest passage
with everything playing. Previews are silent on the computer; do not try to
change that, and do not call `./digitone.py play` yourself.

## Before you finish

1. `./extrapolate.py build {name} {id}` with no PROBLEM lines.
2. `{dir}/tracks.json`, describing each of your tracks for the person who
   will pick stems in a DAW, in a few plain words and without claiming to
   have heard it:

       {"N": {"role": "sub bass", "summary": "One long note per two bars under the seed's arpeggio, an octave below its lowest note; out during the seed's silence in bars 41-48."}, ...}

3. `{dir}/notes.md`: what you found in the seed; what you wrote on each
   track and why, with bar numbers; the harmony you took or chose; what the
   measurements showed; and what you are unsure of that only a listener can
   settle.

## Rules

- Write only inside `{dir}/`. Do not change the harness. If it cannot do
  something you need, work within what it can do and say so in `notes.md`.
- Do not use git.
- Nobody is there to answer questions: decide, and write down what you
  decided.
{feedback}