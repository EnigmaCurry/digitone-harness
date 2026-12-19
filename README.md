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
./digitone.py stems SONG.toml DIR    record each track on its own
./digitone.py tempo 120              set the Digitone's tempo (by MIDI clock)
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

- Pitches use C4 = 60 (middle C). The Digitone's own display may name octaves
  differently.
- All parameter values are raw MIDI values, 0-127.
- Automation holds its first value before the first breakpoint and its last
  value after the last one, and restarts on each loop.
- Automation is sent as NRPN, which carries a fine byte as well as the 0-127
  value, eight times per step. Measured on filter frequency: the fine byte
  gives in-between settings, so slow sweeps do not move in audible steps.
  Breakpoint values may be fractions.
- Pitch bend. Measured on the init patch, the full range is about 2 semitones
  each way, so `bend = 0.5` is a semitone up and a vibrato `depth` of 0.08 is
  about a sixth of a semitone. The range belongs to the sound loaded on the
  Digitone and may differ for other sounds. The bend is returned to centre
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

With all three, two takes of `cold-case` matched within 0.4 dB per bar on
average; 3 of 37 bars still differed by 1.5 to 2.5 dB.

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

## LFO notes

All of this is from measurement on one Digitone (2026-12-18).

Destination values (`lfo1_dest`, `lfo2_dest`). They do not follow the order of
the manual's Appendix C. Found by putting a fast, full-depth LFO on each of the
128 values and measuring how the note wobbled:

| Value | Destination | Evidence |
|------:|-------------|----------|
| 0 | none | no wobble |
| 17 | algorithm (likely) | timbre changes on a pure sine |
| 18 | ratio C | pitch of a pure sine jumps |
| 19 | ratio A (likely) | silent on a pure sine, audible once A is turned up |
| 20 | ratio B (likely) | silent on a pure sine, audible with both outputs mixed |
| 24 | mix (likely) | brings the second output into a pure sine |
| 54 | a two-state switch, probably filter type | level flips between two states each time the LFO crosses zero, with a click |
| 55 | filter frequency | level of a filtered sound ramps smoothly up and down with a triangle LFO |
| 57 | filter envelope depth (likely) | opens a closed filter, smoothly |
| 62 | filter base or width (likely) | level of a pure sine swings, pitch steady |
| 70 | drive (likely) | level changes; sits just before pan |
| 71 | pan | stereo balance swings 11 dB, nothing else moves |
| 72 | volume | level swings 7 to 8 dB, pitch steady |
| 73-75 | reverb, delay, chorus send (likely) | follows the manual's amp order; 75 shows a stereo effect |

Values 34, 42, 44, 45 and 50 also modulate pitch or timbre strongly but are
not identified. Other values showed no wobble on the test sounds.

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

## Tests

```
python3 -m unittest
```
