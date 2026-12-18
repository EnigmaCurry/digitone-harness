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
  default). The FX channel is assumed to be 9; set `channel` under `[fx]` in a
  song if yours differs.
- SETTINGS > MIDI CONFIG > PORT CONFIG: RECEIVE NOTES and RECEIVE CC/NRPN on.

## Commands

```
./digitone.py info                   how Linux sees the Digitone
./digitone.py params                 parameter names and CC numbers
./digitone.py play SONG.toml         play a song
./digitone.py play SONG.toml --record out.wav
./digitone.py play SONG.toml --dry-run    print the MIDI events, send nothing
./digitone.py note --note C3 --channel 2
./digitone.py set filter_freq 64 --channel 1
./digitone.py probe filter_freq      same note at two values, compare the sound
./digitone.py record out.wav --seconds 5
./digitone.py monitor                print MIDI sent by the Digitone
```

Recording prints peak and RMS level and a zero-crossing rate (a rough measure
of brightness).

Sound parameters sent to the Digitone change the working state of the pattern
that is currently selected, and the Digitone cannot report the old values.
Work on a scratch pattern, or reload the pattern afterwards.

## Song format

```toml
bpm = 110             # default 120
steps = 32            # length in steps (default 16)
steps_per_beat = 4    # default 4: a step is a 16th note
loops = 2             # default 1

[fx]                  # optional: effect parameters, sent once at the start
channel = 9           # the Digitone's FX channel (default 9)
reverb_mix = 70

[track.1]             # track number = MIDI channel; override with `channel`
notes = [
  # [step, pitch, length in steps, velocity (default 100)]
  [0, "C3", 2, 110],
  [4, ["C4", "Eb4", "G4"], 4],    # a list of pitches is a chord
  [8.5, 60, 1],                   # steps may be fractional; pitch may be a MIDI number
]

[track.1.sound]       # optional: parameters sent once at the start
filter_reso = 40

[track.1.automation]  # optional: [step, value] breakpoints, linearly interpolated
filter_freq = [[0, 50], [16, 127], [31, 50]]
```

- Pitches use C4 = 60 (middle C). The Digitone's own display may name octaves
  differently.
- All parameter values are raw MIDI values, 0-127.
- Automation holds its first value before the first breakpoint and its last
  value after the last one, and restarts on each loop.
- Parameter names are listed by `./digitone.py params` and come from Appendix B
  of the Digitone manual (OS 1.41); see `params.py`.

See `examples/four-tracks.toml`.

## Tests

```
python3 -m unittest
```
