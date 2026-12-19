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

## 2026-12-19: sounds and motifs (palette)

**What this stage did.** Wrote `common.py` (four patches, their states,
the effects, the motifs and helpers), `audition.py` (60 bars, one minute),
`instruments.md`, `motifs.md` and `tools/win.py`. Five recordings on the
Digitone: three experiments (`experiments/e1.py` to `e3.py`) and the
audition twice. `./compose.py build starwitch-ch1` has no PROBLEM lines.

**For the listener: `previews/audition.wav`.** It is the music alone (the
audition is not mixed under the voice). In order:

| Time | What | Listen for |
|---|---|---|
| 0:00 | Heartbeat, three times | Is it felt and not heard as a note? It is a 49 Hz sine: on small speakers it may be nothing at all |
| 0:03 | Clock: tick and tock | Dry, exact, above the voice's range. Is it a clock or a hi-hat? |
| 0:06 | Two clanks | Armoured feet? They are the least certain percussion |
| 0:07 | One impact, in the reverb | Heavy enough to open a scene with |
| 0:10 | Drone on G | |
| 0:13 | Muted bass on the rhythm CELL, the mute coming off | CELL is the piece's rhythm: is it a rhythm you would know again? |
| 0:17 | Dark pad, filter opening | |
| 0:21 | The same fifth as muted chugs turning into the driven riff sound | **The main gesture of the piece.** Does it go from palm-muted to saw-edged, and is the end of it a guitar or a buzz? |
| 0:25 | TEARS, three notes far back over the drone | Quiet on purpose: it will sit 26 dB under the narrator |
| 0:31 | SWISH, centre to left and away | A dress, or a hiss? |
| 0:36 | The Queen: THRONE twice, out of time, wet, with the shriek; stops dead at 0:43 | Does it have no pulse? Is the shriek (4.2 kHz, rising) bearable? |
| 0:45 | Tick and CELL on a muted B | The same rhythm as at 0:13, now with the clock |
| 0:49 | MOUSE, the riff, twice; the second time with hats and the lead | Kick and snare: are they a kit? Is the riff the 0:21 sound and the 0:13 rhythm? |
| 0:57 | One last B, the drive taken out of the ringing chord; one far note | |

Measured: peak −5.8 dBFS, no flat-topped samples; the flood −17.1 dBFS and
the riff −17.3, which is the ladder's 8, with 11 to 12.6 dB between the
music's speech band and the narrator's (6 is needed).

**What I am least sure of.**

- **Whether track 3 reads as a guitar.** The numbers say the saw edge
  arrives between `filter_freq` 55 and 70 and that 70 is as far as the
  voice allows. They do not say it is a riff and not a buzz.
- **The snare and the hats.** Built from the B pair's noise over a 200 Hz
  body, measured as noise from 1.5 kHz up. Hats were never recorded alone.
- **Track 1's patch has a fault I worked round and did not explain.** With
  the B pair on but its feedback off, a plain thud came out harsh and
  hissing. The body states switch B off, and the kit switches four
  parameters before each hit. Measured clean, but if a kick ever sounds
  wrong, look there first (`instruments.md`, track 1).
- **The bottom of the level ladder.** I changed it (below).
- **The shriek and the squeal** (C8 and F#8, 4 to 6 kHz) are out of the
  voice's band by measurement and may be unpleasant by ear.
- **Nothing with the delay was recorded.** Its time (12 steps) is by the
  README's formula.

**Changed in the plan, and why.**

- `concept.md`, the level ladder: 3 dB a step instead of 4 (energy 2 at
  −35, not −42; energy 1 below −45). The top was measured and stays at
  −17. The bottom was changed because −42 as recorded is −54 after the
  mix's −12 dB. A judgement, not a measurement. `common.LADDER` has it.
- `arrangement.md`, `ignite`: the bass falls **D2 → C2 → B1**, not D1 →
  C1 → B0. B0 records as loud as G1 but is under the mix's 35 Hz low-cut.
  The riff's bass is B1.
- The shriek is on C8, D8, E8, not "above A7": A7 measured too near the
  band (speech −25.5 alone).
- Track 1 is played at real pitch (G1 for the heartbeat, B1 for the kick).

**What the section stages should know.**

- Read `instruments.md` ("How the tracks work") before writing a note. A
  track's role is a state: `c.state(sec, track, c.STATE, at)` while the
  track is silent, `c.morph(...)` to cross slowly. The starting states are
  HEART, DRONE, PAD and FAR, so `credits` needs none.
- **The build's voice count undercounts** long releases (drone, pad, wall,
  far, impact): count those yourself. `instruments.md` says why.
- Levels: play to `c.LADDER` with velocity first (14 dB from 20 to 100),
  then `volume`. Do not raise the loud states' volumes: 2 dB more peaked
  at −3.5 dBFS.
- Track 3 under the voice: `filter_freq` is the control. 70 at most for
  the riff; the table is in `instruments.md`.
- Drones on C#1 and D1 should sound with their octave (C#2, D2): 35 Hz is
  the mix's low-cut.
- `inventory`: the glide C# → D was tested once; the recipe and its 4.5 dB
  dip for one step are in `instruments.md`, track 2. Preview it.
- `mouse` bars 25–32: the held note is F#8 in `SHRIEK`, not F#5
  (`instruments.md`, track 4). Stage 4 with double kick was measured only
  at the earlier, hotter level: preview it and expect a peak near −5.5.
- `tools/win.py previews/NAME.wav A-B …` gives the speech band for any
  bars of a preview.
- Not recorded, so preview where first used: `SOFT_KICK`, the hammer, hats
  alone, the delay, `FAR` close and dry, `WALL` quiet and dry (`whisper`),
  `c.breathe`, the pad's three-note chords.

## Harness wishes

- Outline cues inside a row have no time. The subtitle file the outline was
  made from would let a composer place "cut off by another grunt" or "the
  hammer" on the word; without it those are guesses.
- `--boundary` counts in bars. With short bars (here 1 s) it shows very
  little; a `--seconds` form would help.
- A preview option that reports the speech-band level of the music per bar
  beside the voice's level per bar, not only per row, would make the wall
  and the riff much easier to fit under the voice.
- The audition preview prints no speech-band figures (it has no place in
  the outline), and the palette is where they are needed most.
  `tools/win.py` in this composition does it.
- The voice estimate reads each track's starting `amp_decay` and
  `amp_release` only. With one patch per track changing role by
  automation, it is wrong in one direction or the other all the time; an
  estimate that followed the automated values would let the build be
  trusted.
