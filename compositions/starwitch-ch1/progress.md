# What a Weak Witch Can Do (starwitch-ch1): progress

## 2026-12-19: concept and arrangement

**What this stage did.** Wrote `concept.md`, `arrangement.md` and
`arrangement.json`. No notes, no sounds, no recordings: everything in those
files is plan. `./compose.py build starwitch-ch1` runs with no PROBLEM
lines (24 empty sections, 1213 bars, 20:13.0).

Decisions the later stages should not have to rediscover:

- **Tempo 120 bpm in 2/4** (`"beats_per_bar": 2` in `arrangement.json`), so
  **one bar is one second and 8 steps**. Every time in the outline is a whole
  second, so every row and cue is exactly on a bar line: second N is the
  start of song bar N+1, and inside a section a time is bar (time − section
  start + 1). `./compose.py at` confirms it for 0:21, 0:58, 5:30, 5:33,
  10:27, 17:55, 18:03 and 19:47. The harness reads `beats_per_bar` in
  `compose.py`, `cues.py`, `score.py`, `song.py` and `analyze.py`.
- Because bars are short, music is counted in **measures** (2 bars, 16
  steps) and **phrases** (4 bars). The words are defined in `concept.md`.
- **The Queen is G**; the ship is C#, then D, then C, then B, as the book
  says. The reasons (tritone, fifth, B natural against G minor) are in
  `concept.md`.
- Motifs: THRONE, VERDICT, TEARS, MASTS and the sail figure, CELL, MOUSE,
  SWISH. MOUSE (the riff) is VERDICT inverted + the sail fourth + TEARS on
  the rhythm CELL, and is complete only at 18:03.
- Five long processes, A to E, each tracked per section in
  `arrangement.md`.
- **The narrator never pauses for more than a second from 0:25 to 19:50**
  (measured from `narration.json`; `tools/pauses.py` prints the pauses).
  There are no gaps for melody. The only uncovered melodic statement is the
  tail, 19:50–20:09.
- `delay_time = 95` (an echo 12 steps later), `audition_bars = 60` (60
  seconds).

**What I am unsure about.**

- **The level ladder** in `concept.md` (about 4 dB per energy step, energy 8
  at −17 dBFS for the row) is a guess. The palette stage should record the
  quietest useful drone and the loudest legal riff bar, see how far apart
  they really are with the speech band kept below about −20 dBFS, and
  correct the table. Every section is written against it, so fix it early.
- **`flood` and `mouse` under the voice.** Both ask for energy 8 under
  continuous speech. The plan puts the weight below 300 Hz and above
  3.4 kHz, but driven fifths have harmonics in the speech band. Whether a
  driven track 3 can be loud enough to read as a wall and still pass
  `under voice` is the largest open question in the piece. The palette
  stage should measure a driven fifth on G2 and on B2 at several
  `filter_freq` values and write down the speech-band level of each.
- **One patch per track with named states** (kick/snare/tick/heartbeat/
  clank/impact on track 1; far/shriek/swish/lead on track 4) assumes that
  setting several parameters while a track is silent is clean, and that a
  kick with a pitch-drop LFO can also be a dry tick and a snare. Not
  tested. The kick's pitch drop is a one-shot LFO whose time follows the
  tempo; `patches.py` gives it as about 60 ms at 120 bpm, which is this
  tempo.
- **B0 (31 Hz) as the riff's bass.** Possibly below what the recording
  measures or a listener hears. `ignite` and `mouse` say to use octave 1 for
  the bass (B1, 62 Hz) unless B0 measures well.
- **The drone's rise from C# to D by pitch bend** (11:32) and how to hand
  the bent note over to a plain D without a click.
- **Events placed inside a row** where the outline gives no time: the
  second wave in `flood` (bar 34), "Have you no fight" in `whisper`, the
  surge in `surge` (bar 21, 4:18), the red storm in `monolith`, C → B at
  17:59 in `ignite`. Each is marked "placed" in `arrangement.md`. Only a
  person who listens to the mix can say whether they sit on the words.
- The 1.5-bar delay is chosen on paper. If echoes of the VERDICT at 16:59
  crowd the line that follows, shorten it in the palette stage, not later:
  the delay time is shared and changing it mid-piece bends the echoes'
  pitch.
- Twenty-four sections is many stages. If the cost matters, `floor` +
  `whisper` (79 s together) could be merged without breaking a rule; I
  kept them apart because the music changes kind at that boundary.

**What the palette stage should know.**

- The states each track needs are listed in `concept.md` ("The four
  tracks"). Please give each a helper in `common.py` that sets it while the
  track is silent, and the motifs as module-level phrases in the reference
  keys (THRONE in G with its 27-step cycle, CELL = steps 0, 6, 10, 14 of
  16, MOUSE in B over 32 steps).
- The audition is the first thing a person hears. It should let them judge:
  the heartbeat, the tick, the kick and snare; the drone; track 3 as `pad`,
  as `chug` and as `riff` on the same notes; TEARS far back; SWISH; one
  phrase of MOUSE at full weight. With 1-second bars, 60 audition bars is
  one minute.
- Under the voice the music is turned down 12 dB. Speech band as recorded:
  keep below about −20 dBFS, aim for −24.
- Chorus is not used (the mix template says so).

**What the section stages should know.**

- Read the section's entry in `arrangement.md` and the motif definitions in
  `concept.md`; cue bars are given per section and were worked out as
  (time − section start + 1).
- `--boundary NAME` previews 8 bars each side, which here is only 8
  seconds. Use `--bars` with song bar numbers for a wider look.
- The second section, `kneeling`, is a listening point.

## Harness wishes

- Outline cues inside a row have no time. The subtitle file the outline was
  made from would let a composer place "cut off by another grunt" or "the
  hammer" on the word; without it those are guesses.
- `--boundary` counts in bars. With short bars (here 1 s) it shows very
  little; a `--seconds` form would help.
- A preview option that reports the speech-band level of the music per bar
  beside the voice's level per bar, not only per row, would make the wall
  and the riff much easier to fit under the voice.
