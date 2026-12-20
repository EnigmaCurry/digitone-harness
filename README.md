# digitone-harness

Play an Elektron Digitone (original) from Linux and record what it does, so
that music can be written as text files and judged from the recording.

The computer is the sequencer. Songs are streamed to the Digitone as MIDI notes
and CC automation in real time; nothing is written to the Digitone's own
patterns.

Python 3.11+ standard library only. Recording needs PipeWire (`pw-record`).

## Digitone setup

- SETTINGS > SYSTEM > USB CONFIG > **USB AUDIO/MIDI** (needed for recording;
  Overbridge mode exposes no audio to Linux).
- SETTINGS > MIDI CONFIG > CHANNELS: tracks 1-4 on MIDI channels 1-4 (the
  default) and the FX channel on 9 (measured: the reverb and delay respond
  there). Set `channel` under `[fx]` in a song if yours differs.
- SETTINGS > MIDI CONFIG > PORT CONFIG: RECEIVE NOTES and RECEIVE CC/NRPN on.

## Commands

```
./digitone.py info                   how Linux sees the Digitone
./digitone.py params                 parameter names and CC numbers
./digitone.py play SONG.toml         play a song
./digitone.py play SONG.toml --record out.wav
./digitone.py play SONG.toml --dry-run    print the MIDI events, send nothing
./digitone.py play SONG.toml --check      check it and print warnings and length only
./digitone.py play SONG.toml --bars 33:48 --lead-in 2    play part of a song
./digitone.py play SONG.toml --section NAME              ... or a named section
./digitone.py play SONG.toml --kit KIT                   with another kit's sounds (see kit.py)
./digitone.py analyze out.wav        measure a recording bar by bar
./digitone.py stems SONG.toml DIR    record each track on its own
./extrapolate.py make SONG.toml      new parts written to each track alone: 4 stems become 16
./kit.py new NAME "description"       an LLM designs the four sounds and effects ...
./kit.py run NAME                    ... and you approve or redesign each by ear
./barseq.py new NAME "idea" --bars 16 --kit KIT   an LLM writes a sequence 4 bars at a time ...
./barseq.py run NAME                 ... and you approve or redo each turn by ear
./digitone.py export SONG.toml out.mid   write the song as a MIDI file
./digitone.py tempo 120              set the Digitone's tempo (by MIDI clock)
./digitone.py pattern H16            select a pattern (by program change)
./digitone.py note --note C3 --channel 2
./digitone.py set filter_freq 64 --channel 1
./digitone.py probe filter_freq      same note at two values, compare the sound
./digitone.py record out.wav --seconds 5
./digitone.py monitor                print MIDI sent by the Digitone
```

Recording prints peak and RMS level and a zero-crossing rate (a rough measure
of brightness).

Hearing it: over USB the Digitone's sound reaches the computer only as an
input, so nothing would come out of the computer's speakers or headphones.
While `play`, `stems` and `note` run, the harness routes that input to the
default output (with `pw-loopback`) and removes the route when it finishes.
Pass `--no-listen` if you monitor the Digitone's own outputs instead.

Sound parameters sent to the Digitone change the working state of the pattern
that is currently selected, and the Digitone cannot report the old values.
Work on a scratch pattern, or reload the pattern afterwards.

## Song format

```toml
bpm = 110             # default 120
steps = 32            # length in steps (default 16)
steps_per_beat = 4    # default 4: a step is a 16th note
loops = 2             # default 1
clock = true          # optional: send MIDI clock at the song's tempo (see Tempo)

[fx]                  # optional: effect parameters, sent once at the start
channel = 9           # the Digitone's FX channel (default 9)
reverb_mix = 70

[fx.automation]       # optional: effect parameters that change during the song
delay_feedback = [[0, 30], [24, 50], [32, 30]]

[track.1]             # track number = MIDI channel; override with `channel`
repeat = 16           # optional: the notes are a pattern this many steps long,
                      # tiled across the song (default: no repeat)
play = [[0, 16]]      # optional: step ranges [from, to) in which notes sound
                      # (default: the whole song)
notes = [
  # [step, pitch, length in steps, velocity (default 100)]
  [0, "C3", 2, 110],
  [4, ["C4", "Eb4", "G4"], 4],    # a list of pitches is a chord
  [8.5, 60, 1],                   # steps may be fractional; pitch may be a MIDI number
]

[track.1.sound]       # optional: the track's sound, set once at the start
filter_reso = 40      # anything not listed comes from the init patch

[track.1.automation]  # optional: [step, value] breakpoints, linearly interpolated
filter_freq = [[0, 50], [16, 127], [31, 50]]
bend = [[0, 0], [8, -1], [12, 0]]   # pitch bend, from -1 (full down) to 1 (full up)

[track.1.vibrato]     # optional: vibrato, added to `bend`
rate = 5.5            # cycles per second
depth = 0.08          # share of the full bend range; or [step, depth] breakpoints
delay = 2             # optional: steps each note stays straight before it starts
fade = 3              # optional: steps it then takes to reach full depth
```

- `transpose = 12` in a track moves all its notes by that many semitones.
- `pattern = "H16"` at the top of a song switches the Digitone to that pattern
  (A01 to H16, or 1 to 128) before the song is sent, so the song always starts
  from the same sounds: keep that pattern cleared. It is sent as a program
  change on `pattern_channel` (default 10, the Digitone's auto channel) and
  works only with PROG CH RECEIVE switched on in SETTINGS > MIDI CONFIG >
  SYNC. With it off, which is the Digitone's default, nothing happens. Not
  yet confirmed on hardware: on 2026-12-18 the Digitone ignored program
  change on all 16 channels, so the setting was off.
- Pitches use C4 = 60 (middle C). The Digitone's own display may name octaves
  differently.
- All parameter values are raw MIDI values, 0-127.
- Automation holds its first value before the first breakpoint and its last
  value after the last one, and restarts on each loop.
- Automation is sent as NRPN, which carries a fine byte as well as the 0-127
  value, eight times per step. Measured on filter frequency: the fine byte
  gives in-between settings, so slow sweeps do not move in audible steps.
  Breakpoint values may be fractions.
- Pitch bend. The range belongs to the sound loaded on each track of the
  Digitone, not to the song. On a cleared track it is 2 semitones each way,
  so `bend = 0.5` is a semitone up and a vibrato `depth` of 0.08 is about a
  sixth of a semitone (see Track sounds). The bend is returned to centre
  when the song ends or is stopped. Vibrato made this way is the same on
  every take, unlike an LFO.
- Vibrato `delay` and `fade` count from the start of the track's most recent
  note, so short notes stay straight and long ones bloom. Measured with
  `delay = 4`, `fade = 4`: under 6 cents of wobble in the first 3.5 steps of
  each note, full width from step 9.
- `[fx.automation]` works like track automation, on the effect parameters. It
  is sent as NRPN too, except for the chorus, whose NRPN numbers do not work:
  chorus automation is sent as CC and moves in whole values. `play` warns if
  `delay_feedback` is set or automated above 56 (see Effects notes). `stems`
  sends the effects automation with every pass.
- A note that would run past the end of the song is released at the end.
- Parameter names are listed by `./digitone.py params` and come from Appendix B
  of the Digitone manual (OS 1.41); see `params.py`.
- A track with a `sound` table is first reset to the init patch (`INIT` in
  `params.py`: one clean carrier, filter open, no effects), so a song sounds
  the same whatever was on the track before. A track without one keeps
  whatever sound is loaded.
- `[fx]` works the same way: if the table is present, the effects are first
  reset to `FX_INIT` in `params.py`. A song without an `[fx]` table leaves the
  effects alone.

`examples/four-tracks.toml` plays notes on whatever sounds are loaded.
`songs/first-light.toml` is a complete piece with its own sound design.
`songs/glass-voice.toml` shows pitch bend and vibrato.
`songs/echo-harbor.toml` shows effects automation: delay and reverb swells.

## Designing a kit

A kit is the four track sounds and the effects, made for barseq to write
music for. `kit.py` has an LLM design them and you approve each by ear.

```
./kit.py new dubkit "dub techno: warm round sub, a chord stab soaked in delay, a glassy lead, a dry tick" \
    --roles "1=lead,2=bass,3=stabs,4=perc" --bpm 118
./kit.py run dubkit
```

The first answer designs the whole kit, so the sounds are made to fit
together: for each track a `sound` table, a `role` line (what the track is
and how it sounds: the only thing barseq's LLM is told about it) and a 2-bar
demo phrase in the register it will play. `run` plays each track's demo in
turn. Keys: Enter plays it again, `1`-`4` go to a track, `t` plays all four
together, `l` loops, `a` approves and moves to the next, `r` redesigns this
track (with a note: `r woodier, less hiss`), `f` redesigns the effects, `k`
redesigns every track not yet approved, `e` edits the track as JSON, `m`
plays it while recording and prints its level (written to
`kits/NAME/previews/`), `q` quits. A redesign shows the LLM the rest of the
kit and the designs turned down.

- The prompt carries what has been measured on this Digitone: the init patch,
  FM ratios, envelope times, the filter, `phase_reset` for repeatable takes,
  the delay feedback limit, LFO destinations, and the kick and hi-hat
  recipes of `patches.py`. Answers with unknown parameters, `filter_type`
  other than 1, `delay_feedback` above 56, or demos that need more than 8
  voices together are sent back with the problem.
- `kits/NAME/kit.toml` is rewritten at every change. It is also a song:
  `./digitone.py play kits/NAME/kit.toml` plays the demos together.
- `./digitone.py play SONG.toml --kit KIT` plays a song's notes with a kit's
  sounds and effects instead of its own (`stems` and `export` take `--kit`
  too). Each track the kit has takes the kit's sound and transpose; the
  notes, tempo, clock and automation stay the song's. It lists the tracks
  whose automation (a filter sweep, say) was set for the song's own sounds,
  since those values may not suit the kit's.
- `./kit.py from-song songs/cold-case.toml cc` makes a kit, already approved,
  from a song's sounds and effects; the roles are the comments above its
  `[track.N]` tables. `./kit.py list` lists the kits. `kits/` comes with
  one made this way from each song in `songs/` (cold-case, echo-harbor,
  first-light, glass-voice, slack-water, undertow).
- `design NAME [--track N | --fx] ["note"]`, `play NAME [--track N]
  [--record WAV]` and `approve NAME N` are the loop's steps as commands.
- Measured with Claude (Sonnet): a whole kit in about 25 s, one track in
  about 10 s.

## Writing a few bars at a time

`barseq.py` is a step recorder with an LLM at the keys. Each turn it writes
the next few bars (4 by default), plays them on the Digitone after the last
bar you kept, and waits: approve them and it writes the next ones; turn them
down and it writes them again, with a note from you if you give one ("busier
hats", "resolve to the root"). The kept bars add up to the sequence.

```
./barseq.py new dub "slow dub techno in C minor, chord stabs into the delay" --bars 16 --kit dubkit
./barseq.py run dub
```

In `run`: Enter plays the new bars again after the bar before them, `l`
loops them alone, `w` plays everything kept with them at the end, `a`
approves, `r` writes them again (`r darker, fewer notes` gives the note
inline), `e` opens them in `$EDITOR` as JSON, `u` takes back the last kept
turn, `i` changes the idea for the bars still to come, `q` quits. Everything
is saved as it happens and `run` picks up where it stopped; `run --bars 32`
extends the target.

- `--chunk N` sets how many bars a turn writes (default 4; `--chunk 1` is one
  bar at a time). It is remembered, and `run --chunk N` changes it. The last
  turn writes only what is left of `--bars`.
- `--kit KIT` takes the track sounds, effects, clock, tempo and roles from a
  kit (see Designing a kit; a path to a kit.toml works too). Every audition
  sends the kit's sounds first. Without it the tracks keep whatever sounds
  are loaded on the Digitone. `--roles` overrides what the LLM is told each
  track is (default: the kit's role lines, or lead, bass, chords and
  percussion).
- The LLM sees the idea, the tracks, the last 16 kept bars in full, the
  attempts turned down for these bars and your note. It answers with one JSON
  object: a list of bars, each with notes per track and optional automation.
  An answer that is not usable (bad JSON, the wrong number of bars, a step
  outside the bar, an unknown parameter, more than 8 voices at once) is sent
  back with what was wrong, up to three times.
- Backends, remembered per sequence: `--backend claude` (the default: Claude
  Code with no tools; with `--model sonnet` a 4-bar turn took about 8 s),
  `--backend opencode`, or `--backend http --url http://HOST:PORT/v1` for an
  OpenAI-compatible server such as llama.cpp (`$BARSEQ_URL` works too).
- `sequences/NAME/song.toml` holds the kept bars and is rewritten at each
  approval, so `digitone.py play`, `export` and `stems` work on it.
- The loop's steps are also commands, for scripts: `gen NAME ["note"]`,
  `play NAME [--loop 4 | --all | --bars A:B]`, `approve NAME`, `undo NAME`,
  `status NAME`.
- The Digitone is opened at the first audition and kept open until `run`
  ends, so another `digitone.py` cannot use it meanwhile.

## Playing part of a song

`--bars A:B` plays only those bars (counted from 1, both included; `A:` and
`:B` work), and `--section NAME` or `--section FIRST:LAST` plays named
sections of a song written by `score.py`. Before the part starts, every
parameter and pitch bend is set to the last value it would have reached by
then, so the sounds are as they would be at that point of the full song.
Notes already sounding at that point are not restarted and echoes of earlier
notes are missing; `--lead-in N` starts N bars earlier to cover that.

## Measuring a recording

`play --record out.wav` also writes `out.wav.json` with the tempo, where the
song starts in the file, which bars were played and the song's sections.
`./digitone.py analyze out.wav` uses it to print, per bar (or per 4 or 8 bars
for a long recording): level, peak, energy in four bands (below 150 Hz, to
2 kHz, to 8 kHz, above), stereo balance and the section name, followed by a
summary per section. Above the table it lists what looks wrong: a peak close
to clipping, flat-topped samples, clicks, silent bars and sudden level
changes. A hard drum hit out of silence also counts as a click.

These numbers show where a recording is loud, dull, bright, clicking or
empty. They do not show whether it is good.

## MIDI files

`./digitone.py export SONG.toml out.mid` writes the song as a Standard MIDI
File (format 1, 480 ticks per quarter note): a tempo track, then one track
per Digitone track, each on its own channel (1 to 4). A track holds what
`play` sends on that channel: the sound as NRPN and CC at the start, the
notes, pitch bend with any vibrato, and the automation as NRPN. `--notes-only`
keeps just the notes and their velocities, which is what a DAW or another
synth wants; `--notes-only --bend` keeps their pitch bend (and vibrato) as
well. The bend range is the receiving synth's: the Digitone's cleared tracks
bend 2 semitones each way, so set the other synth the same. `--fx` adds
a fifth track with the effects channel's settings and automation (channel 9);
without it a Digitone playing the file keeps whatever effects it has.

## Tempo

The Digitone's delay time and LFO speeds are counted in the Digitone's own
tempo, not the song's `bpm`. Measured:

- It takes its tempo from incoming MIDI clock, without a Start message (its
  own sequencer stays stopped), and it keeps that tempo after the clock stops.
- One echo lasts (`delay_time` + 1) / 128 of a bar: 312.5 ms at `delay_time`
  19 and 120 bpm, 375 ms at 100 bpm.

`clock = true` in a song sends clock at the song's `bpm` while it plays, so
`delay_time = 8 x steps - 1` puts an echo exactly that many steps later (23
for three steps). `clock = 86` sends clock at that tempo instead, whatever the
`bpm`. Either way play starts four seconds later: after the clock starts or
changes tempo the echoes are irregular for a few seconds.

Without `clock`, a song uses whatever tempo the Digitone was last left at,
which a clocked song or `./digitone.py tempo` may have changed. `first-light`
and `undertow` were written against this Digitone's tempo of 86 bpm and now
say `clock = 86.0` to keep it.

## Stems

Over USB the Digitone sends only its stereo mix, so `stems` plays the song once
per track, with only that track's notes, and writes `DIR/track-N.wav`. It takes
as many passes as there are tracks with notes.

- All passes go into one continuous recording that is cut into equal slots, so
  the stems line up with each other (measured: within about 2 ms). Each starts
  with the same half second or so of lead-in.
- Each stem includes that track's own share of the chorus, delay and reverb.
- `--tail` (default 4 s) is the gap left after each pass for echoes to die
  away. Raise it for long reverbs or high delay feedback.
- The stems are not a perfect split of one performance: free-running LFOs are
  at a different point in each pass, and a track alone never runs out of
  voices the way the full mix can.

- `--tracks 2,4` records only those tracks.
- `--sync` is for stems that must line up with stems from another run, as
  the extrapolated ones below must. Before each pass it plays a short dry
  click, and each stem is cut from where its click is heard in the recording
  instead of by the computer's clock, so that step 0 falls half a second into
  every stem. The click is not in the stems. The song's sounds are sent again
  before every pass, so every track needs a `sound` table. Measured on
  2026-12-19 with a short percussive song recorded twice: without `--sync`
  the two runs were 10.7 ms apart (one buffer of the recorder), with it the
  same notes fell within 0.7 ms of each other.

Only one program can use the Digitone's MIDI port at a time. A second
`digitone.py` started while another is running stops with a message.

## Repeatable takes

By default a song with LFOs sounds a little different on every play. Measured
causes, and what makes a take repeat (`songs/cold-case.toml` does all of it):

- **Free-running LFOs** start from a different point each time. Nothing sent
  over MIDI was found to reset one. Use `automation` for slow movement
  instead. An LFO set to restart per note (`lfo1_mode = 1`) still varied on a
  fast tremolo.
- **Oscillator phase.** `phase_reset = 1` (all operators restart with each
  note) made two takes of a bass line match within 0.01 dB. With 0, 2, 4 or
  the 127 that the plain patch sends, they differed by about 1.5 dB.
- **Chorus** sweeps on its own clock. `chorus_speed = 0` with
  `chorus_depth = 0` leaves a fixed doubling that repeats.

With all three, takes of `cold-case` match within 0.4 dB per bar on average.
What is left is not tied to particular bars: over three takes the bars that
differed most (by 1 to 2 dB) were different ones each time. Two things were
tested as the cause:

- **Voice stealing** is part of it. The song uses all 8 voices; a variant with
  shorter releases that peaks at 7 halved the difference (0.2 dB per bar on
  average, 1.0 at most).
- **Reverb** is not. With the reverb off the takes differed as much as before.

The rest is unexplained. It is mostly in the quiet top of the spectrum, where
the variant still differed by up to 4 dB in single bars.

When comparing takes, let the reverb die away before starting the next one
(`--tail 14`), or the second take does not start from silence.

## Voices

The Digitone has 8 voices across all four tracks. Measured: with 8 notes
sounding, a ninth cuts the oldest one off dead. `play` (and `--dry-run`)
estimates how many voices a song needs, counting each note until its release
has mostly faded, and warns when that goes above 8. The release times are
rough estimates. To stay inside the limit: hold common notes between chords
instead of restriking them, end notes before the next ones start, and
shorten `amp_release`.

## Effects notes

- The delay time follows the Digitone's tempo: see Tempo above.
- Echoes are quiet: about 30 dB below the dry note with `delay_send` and
  `delay_mix` both at 127.
- **Keep `delay_feedback` at 56 or below.** Echoes fade more slowly as it
  rises: each repeat was about 0.6x the last at 32, 0.8x at 48 and 0.9x at 56.
  At 70 the echoes built up to full scale instead of fading, so the point
  where they stop decaying is somewhere around 64.
- `delay_width`: 0 and 127 push the echoes to opposite sides (about 9 dB each
  way); 64 is centred.
- `pattern_volume`: 0 is silent, and 64 is about 11 dB quieter than 127.
- `reverb_highpass = 127` or `reverb_lowpass = 0` removes the reverb entirely.

## Parameter verification

`./verify_params.py` sets a plain baseline sound on track 1 and a known state
on the effects, then records the
same note at a low, middle and high value of each track parameter and compares
loudness, pitch, spectral centroid, stereo balance, attack time and length.
It overwrites the sound on that track of the selected pattern, and the
pattern's effect settings.

Measured on a Digitone running the sweep on 2026-12-18: 50 of the 63 track
parameters changed the sound. Not confirmed by measurement:

- `mute`: notes played over MIDI still sounded at every value.
- `detune`, `a_delay`, `a_trig`, `a_reset`, `b_trig`, `b_reset`,
  `phase_reset`, `amp_reset`, `lfo1_wave`, `lfo1_phase`, `lfo1_mode`,
  `lfo2_phase`: no difference above the thresholds. These are subtle on a
  single sustained note, so this says little about whether they work.

`./verify_params.py --fx` does the same for the effect parameters, sent on
channel 9. Measured on 2026-12-18: 23 of the 24 changed the sound. Only
`reverb_shelf_gain` showed no difference above the thresholds.

`--nrpn` runs either sweep setting each parameter by NRPN instead of CC, to
check the NRPN numbers in `params.py`. Measured on 2026-12-18: the track
parameters behaved as they do by CC (50 of 63 changed the sound). Of the
effects, the seven chorus parameters did nothing by NRPN, though they work by
CC, so they are left out of the NRPN table; the other 17 behaved as by CC.

Value mappings learned along the way (raw CC values):

- `ratio_c`: 0 is 0.25x, 3 is 1x (C3 measured at 129 Hz), 64 and above is 16x.
- `filter_type`: 1 is a lowpass. 0 and 2 let the sound through with the cutoff
  at zero.
- `pan`: 0 is hard left, 127 hard right.

## Track sounds

A song's `sound` table starts from the init patch, but some settings of the
sound loaded on a track have no CC and stay as they are: octave, pitch bend
depth, what velocity does, and what the mod wheel, breath and aftertouch are
assigned to. So the same song can sound different on another track or after
loading another sound.

**The songs expect cleared tracks.** Use CLEAR TRACK SOUND on each track of
the Digitone (manual 14.4.3), then run `verify_params.py --tracks`, which
plays the init patch on each track and reports these settings. A cleared
track plays a sine on pitch, bends 2 semitones each way, gets quieter with
lower velocity (14 dB down at velocity 20) and ignores the mod wheel, breath
and aftertouch. Every song also sets those three to 0 and centres the bend
on its tracks before it starts.

History, because the first five songs were written before this was known.
Until 2026-12-18 the tracks of this unit held other sounds: track 3 played
an octave up, and on track 2 velocity made the tone much brighter instead of
louder and the bend range was 1 semitone. After the tracks were cleared the
songs were adjusted to sound as they did: `transpose = 12` on track 3, a
brighter and louder bass (`a_level`, `filter_freq`, `volume`) on track 2, and
halved bass bends in Glass Voice. Compared per bar with the recordings made
before, the average level in each band (below 150 Hz, 150 Hz to 2 kHz, 2 to
8 kHz) is within 1 dB for Glass Voice and Cold Case, within 2 dB for Echo
Harbor and within 3 dB for Undertow. A fixed setting cannot copy what
velocity did note by note, so single bars differ by more. First Light matches
in its first half; from bar 11 its lead is 2 to 3 dB louder and brighter than
in the old recording, for a reason not found.

## LFO notes

All of this is from measurement on one Digitone (2026-12-18).

Destination values (`lfo1_dest`, `lfo2_dest`). They follow the order of the
manual's Appendix C, starting at 17, with a few gaps and with filter type
added at 54. Found by using the LFO as a constant offset (square wave, slowest
speed, restarted by each note, depth above or below the centre of 64) and
comparing what each of the values 1 to 90 did to a note with what each
parameter does when set directly.

"Measured" means the destination's effect matched that parameter's own.
"By position" means it sits where the manual's order puts it and what it did
is consistent with that, but the test could not tell it from its neighbours.

| Value | Destination | Evidence |
|------:|-------------|----------|
| 0 | none | |
| 17 | algorithm | measured |
| 18 | ratio C | measured: pitch moves an octave per unit of depth |
| 19 | ratio A | by position; audible once A is turned up |
| 20 | ratio B | measured |
| 21 | harmonics | measured |
| 22, 23 | detune, feedback | by position |
| 24 | mix | by position; brings the second output in |
| 27 | A attack | measured |
| 28 | A decay | measured |
| 29 | A end | by position; changes the tail of the note |
| 30 | A level | measured (weaker match) |
| 31-33 | B attack, decay, end | by position; they change the timbre over the note |
| 34 | B level | measured |
| 35 | A delay | measured |
| 36 | B delay | by position; small effect |
| 42 | pitch, all operators | measured: 2 semitones per unit of depth, both ways |
| 43 | pitch, A and B2 | by position; does not move the carrier |
| 44 | ratio, all operators | measured: moves a sine exactly as 18 does |
| 45-49 | A and B together: level, attack, decay, end, delay | by position |
| 50 | ratio C offset | by position; moves the pitch |
| 51-53 | ratio A, B1, B2 offset | by position; no change on the test sound |
| 54 | filter type | measured: a switch, it clicks. Not a place for an LFO |
| 55 | filter frequency | measured |
| 56 | filter resonance | by position |
| 57 | filter envelope depth | measured |
| 58 | filter attack | measured |
| 59, 60 | filter decay, sustain | by position; filter-like changes |
| 61 | filter release | measured |
| 62 | filter base | by position |
| 63 | filter width | measured |
| 64 | filter envelope delay | by position |
| 66 | amp attack | by position; at full depth the note does not sound in time |
| 67 | amp decay | by position; small level change |
| 68 | amp sustain | measured |
| 69 | amp release | measured |
| 70 | drive | measured |
| 71 | pan | measured: only the stereo balance moves |
| 72 | volume | measured |
| 73 | reverb send | measured (weaker match) |
| 74 | delay send | measured |
| 75 | chorus send | measured |

Not identified: 25 (changes the attack a little) and 38 (changes the timbre).
Values 1-16, 26, 37, 39-41, 65 and 76-90 did nothing audible.

Depth is centred on 64: above it the destination moves one way, below it the
other. A whole unit is a lot for pitch, so a sound value may be a fraction,
which is sent by NRPN: `lfo1_dest = 42` with `lfo1_depth = 64.1` measured as a
vibrato of 20 cents each way.

Rates. The LFOs follow the Digitone's tempo (see Tempo), not the song's `bpm`.
Measured at 86 bpm (a 2.79 s bar): an LFO with `lfo1_speed` 110, `lfo1_mult` 8
cycles every 30 ms, which fits

- one LFO cycle lasts bar x 128 / ((speed - 64) x 2^mult)

The formula rests on that one rate measurement; other settings were not
measured reliably. An earlier version of these notes gave the tempo as 81.5
bpm, from a wrong guess at the delay formula. The LFO lengths quoted in the
comments of `undertow` were worked out from that and are about 5% long.

Other LFO findings:

- Do not use destination 54 for a filter sweep. An early version of
  `undertow` did, and the bass and pad lurched twice per LFO cycle.
- `lfo1_wave`: 0 triangle, 1 sine, 2 square, 3 sawtooth, 4 exponential,
  5 ramp, 6 and above irregular (random). Read from tremolo shapes.

- `lfo1_depth` is bipolar: 64 is no modulation, 0 and 127 are full depth in
  opposite directions.
- `lfo1_mode` 1 (and 3, 4) restarts the LFO on each note; 0 and 2 do not.

## Composing long songs

Three pieces work together to write songs of 10 minutes and more.

**`score.py`** is a library for writing a song as Python instead of one
large TOML file. A `Score` holds the sounds and a list of sections; each
section has its own timeline starting at step 0. Assembling the score places
the sections one after another, lets notes ring across boundaries, and merges
automation from all sections into one line per parameter with explicit holds,
so a parameter does not drift during the minutes between two ramps. A ramp
can start "from wherever the parameter is now", which is how one section
inherits the state the previous one left. It also has phrase transformations
(transpose, shift, stretch, retrograde, invert, thin, accent) and seeded
random numbers. See its docstring. `patches.py` has a kick and hats made
from FM, since the Digitone has no drum sounds.

**`compose.py`** runs the composing in stages, each a separate headless run
of Claude Code (`claude -p`) with a fresh context. From an idea to a finished
song in one command:

```
./compose.py make "a tidal sluice at night: slow, heavy, opening out to sea" --minutes 4-6
```

That writes a brief from the idea, runs every stage without stopping, lets
the piece name itself (the folder becomes `compositions/TITLE/`), records the
result, and leaves `songs/TITLE.toml` and `recordings/TITLE.wav`. It takes
hours, not minutes: Slack Water (3:40, seven sections) took about three hours
and $70 of usage. If it is interrupted, the same command carries on where it
stopped. Nobody listens along the way, so the result is unheard until you
play it; `compositions/TITLE/retrospective.md` lists what to check first.
`--no-hardware` composes from the score alone, `--listen` plays the
recordings through the computer as they are made, and `--brief FILE` swaps
the general craft notes (`prompts/briefs/craft.md`) for a style brief such as
`prompts/briefs/ambient-techno.md`.

### opencode in place of Claude Code

By default each stage is a run of Claude Code. `--backend opencode` runs the
stages with [opencode](https://opencode.ai) instead, so any model opencode
is set up for can compose:

```
./compose.py make "idea" --backend opencode                        # opencode's default model
./compose.py make "idea" --backend opencode --model PROVIDER/MODEL
```

There is nothing else to configure: the endpoint, key and default model are
opencode's own. The choice of backend is saved in the composition's
`state.json`, so later `run` commands keep using it; `--backend claude`
switches back, and you can change backend between stages. `--model` applies
to the run it is given on.

The stages run as the agent defined in `.opencode/agents/compose.md`. It may
write only under `compositions/`, run only `./compose.py`, `./digitone.py`,
`python3` and `ls`, and has no web access; `--auto` approves everything else
so that nothing waits for an answer. `python3` is unrestricted, as it is
under Claude Code.

The model needs tool calling, a large context (the stage prompts and the
files they point to run to tens of thousands of tokens) and the stamina for
a hundred or more tool calls per stage. The driver's checks and the
reviewing agent are the same for any model, so a weak one fails stages
rather than producing a broken song.

Step by step, with you listening in between:

```
./compose.py new night-harbor --brief prompts/briefs/ambient-techno.md --minutes 10-20
./compose.py run night-harbor        runs stages until a listening point or a failure
./compose.py status night-harbor
./compose.py approve night-harbor    after you have listened
./compose.py revise night-harbor palette "the kick is too clicky, the pad too bright"
./compose.py build night-harbor      assemble and check, without running an agent
./compose.py preview night-harbor --section gravity [--listen]
./compose.py finish night-harbor     record it; copy to songs/ and recordings/
```

The stages are concept, palette, one per section, transitions and review.
Everything a stage needs from earlier ones is in the composition's files
under `compositions/NAME/` (concept, arrangement, instruments, motifs,
continuity notes, progress log, the section sources), because the agent in
each stage remembers nothing else. After each stage the driver checks the
result itself: it must build, stay within 8 voices, keep `delay_feedback`
within its limit, and not strike a note that is still held. For a section it
then records that section on the Digitone, measures it, and gives source and
measurements to a second agent that either passes the section or sends it
back with reasons. A stage gets three attempts.

The agents cannot hear. The driver stops for you to listen after the palette
(a short audition of the sounds and motifs) and after the second section;
`approve` continues, `revise` sends your notes back to a stage. Recordings
are silent on the computer unless you pass `--listen`. `run --no-hardware`
works from the score alone and records nothing.

**`prompts/`** holds the instructions: `prompts/compose/process.md` (given
to every stage: how the work is organised, the instrument's limits, the
library) plus one file per stage and one for the reviewer, and
`prompts/briefs/` for what the music should be. To compose something else,
write another brief.

Each stage is a full Claude Code session, so a long piece costs real time and
usage: expect a stage to take several minutes, a 10-section piece to need
some 25 runs, and every preview to take as long as the music it plays. Logs
of each run, with the prompt sent and the cost reported, are kept in
`compositions/NAME/logs/`.

### A score under a narration

A piece can be written to a recording that already exists, such as an
audiobook chapter, instead of to a length:

```
./compose.py new starwitch-ch1 --brief prompts/briefs/metal-underscore.md \
    --outline ch1_design.md --narration chapter.webm --template underscore
./compose.py run starwitch-ch1
./compose.py at starwitch-ch1 3:13 18:03     where times of the outline fall: section, bar, step
```

`--outline` is a scoring outline in Markdown: a total runtime, scenes as
headings with their times, and under each a table of rows with a time span,
what happens, an energy from 1 to 10 and an emotion (`cues.py` describes the
format, and anything else in the file is prose for the composer). It
replaces `--minutes`. What it changes:

- The concept stage does not choose the form. It chooses one tempo and
  divides the piece into sections that start where rows of the outline
  start, none longer than 100 seconds, each with an `at` time in
  `arrangement.json`. The driver checks that the bars put every section
  within half a bar of its time, that every scene starts a section, and that
  the piece with its tail ends where the recording does.
- Every section's composer is given the rows it sits under, with the bar and
  step at which each begins.
- Every preview is followed by a table "Against the outline": the level of
  the music in each row beside the row's energy. Two rows at least 4 seconds
  long whose energy differs by 3 or more must differ in level the same way,
  or the section goes back.

`--narration` is the recording itself, any audio or video file `ffmpeg`
reads (this is the one thing in the harness that needs `ffmpeg`). Its sound
is kept as `narration.wav` and measured every half second in the band where
speech is understood, 300 Hz to 3.4 kHz. Then:

- The table also shows how far the music lies under the voice in that band
  once the music is turned by the underlay gain (`--underlay`, default
  -12 dB; `underlay_db` in `state.json`). In a row where the voice speaks it
  must be between 6 and 22 dB under: closer covers the words, further is not
  heard, and either sends the section back.
- Each preview is also written as `previews/NAME.mix.wav`: the music at that
  gain under the voice, which is what to listen to at a listening point.

These numbers are guesses, and the first set was wrong. On 2026-12-19 the
check had only the 6 dB limit and the brief asked for restraint; the first
two sections came out as near-sines below 150 Hz, 30 to 40 dB under the
voice, and the person who listened heard "a very low note in the background,
repeating every so often, not music". The 22 dB limit and a brief that asks
for music throughout came from that. Nobody has listened to the result yet.

`prompts/templates/underscore.md` is the session for such a piece (drums,
bass and drone, riff and pad, lead, the effects, and the narration, with the
score ducked a little by the voice). It is a specification: no Bitwig
template has been built from it yet.

Not done yet: `finish` still records the whole piece in one take, which for
twenty minutes is exposed to the Digitone dropping off USB.

## Extrapolating stems

A finished song is four stems. `extrapolate.py` treats it as the base for
more: each track becomes the seed of a **blind trial**, in which an agent is
given that one track on its own, never the other three, and writes new parts
for the three tracks it leaves free.

```
./extrapolate.py make songs/slack-water.toml
```

Four trials give twelve new stems beside the four original ones: 16 stems,
and 120 ways to play two of them together, against the 6 the song had. All
of them have the song's length and tempo and are recorded through its
effects, so any of them can be laid side by side in a DAW.

Stems are named by where they come from. `1` to `4` are the song's tracks.
The trial seeded by track 2 is trial `2`, and its new stems are `2.1`, `2.3`
and `2.4`; the last number is the Digitone track the stem plays on.
`--generations 2` goes on from there: every new stem becomes a seed in turn,
so trial `2.3` writes `2.3.1`, `2.3.2` and `2.3.4` to stem `2.3` alone,
blind to stem `2` as well. That is 52 stems after two generations and 160
after three, at one trial per stem.

What is left in `extrapolations/NAME/`:

- `stems/NAME-ID.wav`, and `stems/index.md`: every stem, what it was written
  to, and the role its trial gave it.
- `mixes/NAME-ID.wav`: each seed played together with its three new tracks,
  as an alternative version of the song.
- `trials/ID/`: a trial's workspace. `accompaniment.py` is the source of its
  three tracks, `notes.md` what the agent found in the seed and what it wrote
  and why, `trial.toml` the playable result.

Other commands:

```
./extrapolate.py make SONG.toml --seeds 2,4        only these tracks of the song
./extrapolate.py make SONG.toml --generations 2
./extrapolate.py status NAME
./extrapolate.py stems NAME                        record what is not recorded yet
./extrapolate.py revise NAME 2 "the bass fights the seed in bars 40-56"
./extrapolate.py preview NAME 2 --bars 17:32 --only 2,3 --listen
```

`make` carries on where it stopped, and so does `stems`: each stem is recorded in a run
of its own and tried again if the run fails, so a Digitone that drops off USB
for a moment (it has, twice, on 2026-12-19) costs one stem's time. It takes `--backend opencode`,
`--model`, `--no-hardware` and `--listen` as `compose.py` does. Trials run
one after another, because they share the Digitone.

How a trial works:

- The seed is read from its parent song every time the trial is built, so
  nothing the agent writes can change it. The trial gets it as `seed.toml`
  (the track's notes, sound and automation, with the song's section names
  removed) and `seed.md` (a summary: where it plays and rests, its pitches
  and rhythm, what moves in its sound), plus a recording of the seed alone,
  measured bar by bar.
- The effects are fixed as the song has them, automation included. The
  seed's sound depends on them, and every stem must be recorded through the
  same ones to be combined with the others. A trial sets its own tracks'
  sends and nothing else.
- The driver checks the result as `compose.py` does (it builds, stays within
  8 voices with the seed, strikes no held note), and also that all three free
  tracks play, each with a sound of its own. It then records the whole trial
  and looks for clipping. A trial gets three attempts.
- The agent is told to write each track so that it holds up as a duo with
  the seed, not only as a third of a trio, since that is how the stems are
  used.

How blind it is. The agent is told what it may read and why. Under Claude
Code its file tools are also denied the song, `songs/`, `compositions/`,
`recordings/` and everything in the extrapolation outside its own workspace
(checked: Read and Grep are refused there). It is not a sandbox: the agent
can run Python, which can open any file, and the folder name tells it the
song's name unless you pass `--name`. With opencode only `songs/`,
`compositions/` and `recordings/` are denied; the other trials are kept from
it by instruction alone.

What the trials do not share is a key. A trial takes its harmony from its
seed, so trials seeded by pitched tracks usually agree, but a trial seeded
by a kick or a hat has nothing to go on and chooses for itself. `--key`
tells every trial the pitch classes the whole song uses, most used first.
That is the one thing about the rest of the song it then knows.

Nobody has listened to any of it when it is done. The measurements say a
stem is there, not that it is good.

## Mixing in Bitwig Studio

`bitwig/Digitone Harness.bwtemplate.zip` is a Bitwig Studio project template
for mixing what the harness records. Unzip it and put the
`Digitone Harness.bwtemplate` folder it contains in the `Templates` folder
of your Bitwig library.

The session has one audio track per Digitone track, each with a fixed role
and a processing chain (EQ+, Compressor+, Tool), and one for the shared
effects: 1 Kick / Thud, 2 Ticks / Motif, 3 Pad / Harmony, 4 Lead / Distance,
FX. `prompts/templates/bitwig.md` is its reference for composers: the roles,
each track's low-cut, the compression, and that the pad ducks to the kick.

New work is written for that session by default. `compose.py make` and `new`
give the reference to every stage, so a piece puts its low end on track 1,
its pad on track 3 and so on. `extrapolate.py` gives it to every trial, with
the rule that a stem on Digitone track N goes on track N of the session
whichever trial wrote it: each new track takes the role of its number, so
any stem can stand in for the same track from another trial.

```
./compose.py make "idea" --template none          no session: the tracks' roles are the composer's to choose
./compose.py make "idea" --template FILE.md        another session's reference
./extrapolate.py run NAME --template bitwig        an extrapolation started before this: the trials still to run
```

The choice is kept in the composition's or extrapolation's `state.json`.
Work started before the template existed has none until it is given one.

One thing does not match yet. The session expects four dry mono tracks and
one stereo recording of the shared effects. `digitone.py stems` records each
track in stereo with its own share of the delay and reverb in it, and there
is no effects-only recording.

## Tests

```
python3 -m unittest
```
