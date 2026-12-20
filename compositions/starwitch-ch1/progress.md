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

## 2026-12-19: section 1, `credits`

**What this stage did.** Wrote `sections/01_credits.py` (25 bars,
0:00–0:25) and `continuity.md`. Three previews. The build has no PROBLEM
lines; voices up to 4.

By design: the drone G1 fades in over bars 1–6 (`volume` 22 → 64); a single
pad note, G2, from bar 5; VERDICT once in the bass, slowed to a phrase per
note (Db2 at bar 9, G1 at bar 13, the drone notes crossing by 2 steps so
the floor moves without a gap); the pad gains its fifth (D3) on the arrival
at bar 13; the pad's filter makes one arch over the section (40 → 50 at
bar 13 → 47). Everything stops at bar 22 step 0 (0:21) with a short
release. Tracks 1 and 4 are silent.

**Measured (third take, the one in `previews/credits.wav`).**

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 0:00–0:21 | 2 | −34.4 (ladder −35) | −53.9 | 40.3 |
| 0:21–0:25 | 1 | −49.4 (ladder below −45) | −66.1 | voice silent |

Peak −24.5 dBFS. No clicks. The fade measures −54.6, −47.8, −44.4, −41.5,
−37.6, −35.1 over bars 1–6, then −34 held; the Db bars are at the same
level as the G bars (−34.0 against −34.0) with about 11 dB more in the mid
band, which is the Db's raised `a_level` and its higher pitch. The stop:
bar 21 −33.4, bar 22 −48.3, bar 23 −91.9, bars 24–25 digital silence. The
analyzer lists "silent: bars 23, 24, 25" and "level changes by −15 dB at
bar 22"; both are the cue.

The first take, at drone velocity 76, measured −30.1 for the row: louder
than the ladder's 3. The velocities are now 38 (drone) and 46/40 (pad).

**Changed in the plan, and why.**

- `arrangement.md`, `credits`: the pad is G2 alone until bar 13 and G2+D3
  after, not G2+D3 from bar 5. Under the Db a held D3 would be a minor
  ninth; G2 alone is the tritone, the Queen's interval, and the fifth then
  arrives with the G.
- `arrangement.md`, `credits`: **there is no reverb tail after 0:21.** The
  plan said only the tail would be left. Measured twice (pad send 50, and
  ramped to 112): nothing. The dark pad is two near-sines at 98 and 147 Hz
  and the reverb returns almost none of it, presumably because of
  `reverb_highpass` 24. The silence at 0:21–0:25 is real silence.

**What I am unsure of.**

- Whether the pad is heard at all. Its entry at bar 5 does not show in the
  level (the fade-in covers it); the D3 at bar 13 raises the level by
  about 1 dB and the peak by 2.5. By the numbers it is 5 to 6 dB under the
  drone.
- Whether a floor at −34 dBFS, which is −46 after the mix's −12, and almost
  all below 150 Hz, is audible under the voice on small speakers. This is
  the ladder's bottom, which the palette stage set by judgement.
- Whether the Db → G fall reads as two notes or as a slow wobble: each
  note has the drone's one-second attack.
- The stop is abrupt by design (about 0.1 s). Nobody has heard whether it
  sounds like a cut or like a fault.

**What `kneeling` should know.**

- `continuity.md` has the full state. In short: tracks 2, 3, 4 are exactly
  in `DRONE`, `PAD`, `FAR`; **track 1 is already in `IMPACT`** (set in
  `credits` bar 24), so the hit at 0:25 needs no state change before it;
  track 3's drive is 0 and `kneeling` must set it for its first chord.
- `credits` holds about −33 dBFS in its last nine bars. The row 0:25–0:31
  (energy 3, ladder −32) must measure above the credits row's −34.4.
- A reverb tail needs content above the reverb's high-pass. Do not count
  on the clean pad or the drone to leave one.

## 2026-12-19: section 2, `kneeling`

**What this stage did.** Wrote `sections/02_kneeling.py` (33 bars,
0:25–0:58), added its entry to `continuity.md` and an "as composed"
paragraph to `arrangement.md`. Two previews. The build has no PROBLEM
lines; voices up to 5.

By design: at bar 1 (0:25) an impact, the drone G1 and G2+D3 with a little
drive (track 3 part of the way from `PAD` to `WALL`), all on step 0, out
of `credits`' silence. Over bars 2–6 the drive, FM depth and level go out
of the held chord and it becomes the pad. From bar 7 (0:31) the heartbeat,
once a measure; from bar 19 once a bar. The drone's `volume` dips every 3
bars from bar 9, deeper as it goes, until bar 27. The pad adds Ab2 in bars
15–26, loses its D3 in bars 19–26 and gets it back at bar 27. From bar 30
nothing moves; the last heartbeat is bar 33.

**Measured (second take, `previews/kneeling.wav`).**

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 0:25–0:31 | 3 | −30.1 (ladder −32) | −43.7 | 30.4 |
| 0:31–0:58 | 5 | −26.3 (ladder −26) | −51.1 | 36.8 |

Peak −15.8 dBFS. No clicks listed. The hit bar is −25.6 (peak −16.7) and
bars 2–6 are −31.5 to −32.5. In bars 7–18 the bars with a heartbeat are
about −26 and the bars between about −28.5; from bar 19 every bar is
−25.3 to −26.2, the lower ones where a tremor dip falls. The second after
the section ends, with nothing played, is −38.0 (the drone's release).
The air band is empty throughout (−60, the recording's floor).

The first take (impact velocity 72, chord 64, drone `volume` 76 to 82)
measured −29.1 and −24.8: both hot. Velocities and the drone's `volume`
were lowered for the second.

The first row is 2 dB over the ladder and I left it: it is one hit and
five quiet bars, and a hit lowered until the row averages −32 would be
quieter than a single heartbeat bar. It is 4.5 dB over `credits`' row and
3.8 under the next.

**Changed in the plan, and why.** `arrangement.md`, `kneeling`: an "as
composed" paragraph. The differences from the plan: the D3 leaves in bars
19–26 (the plan kept the fifth under the Ab; with it gone the pad is only
the semitone while the pulse is doubled, and its return at bar 27 is the
section's one release); a stray heartbeat in bar 18; the pad stops half a
bar before the cut. Nothing else in the plan changed.

**What I am unsure of.**

- **Bar 25, the bar before the hit, is not empty in the recording**: −42.4
  with a peak of −17.4 in the first take, −59.1 with a peak of −23.5 in
  the second. I believe this is the front of the impact falling a few
  milliseconds before the analyzer's bar line (the amount differs between
  takes, and the only things the score does there are parameter sets on
  two silent tracks, which would be the same each time), not a sound
  before the cue. I could not check it with `tools/win.py`: running it
  was not permitted in this session. Someone who can should measure
  `previews/kneeling.wav` in windows of an eighth of a bar across bar
  25/26.
- **Whether the pad is heard at all.** At `volume` 52 it is about 10 dB
  under the drone by design, and neither the Ab entering (bar 15) nor the
  D3 leaving (bar 19) shows in the level or the bands. The semitone is the
  only harmonic event in 27 bars; if it is inaudible, raise track 3's
  `PAD_VOLUME` (speech band is 37 dB clear, there is room).
- **Whether the tremor is felt.** Measured it is about 1 dB per dip. It
  may be too little to notice or, under a voice, exactly enough.
- **The impact at velocity 60** is the first percussive sound of the
  piece and is far from `flood`'s. Whether it is heavy enough to open the
  chapter under the title, nobody knows.

**For the listener: `previews/kneeling.mix.wav`** (the score under the
voice, from 0:23).

| Time | What | Listen for |
|---|---|---|
| 0:25 | One impact with a low chord, on "Episode 1" | Does it land on the word, or early or late? Is it a hit or a thump? Too loud under the title, or too polite? |
| 0:26–0:31 | The chord ringing, its edge going out | Is anything heard here but a hum? |
| 0:31 | Heartbeat, every two seconds | **Is it heard at all** on your speakers (it is a 49 Hz sine)? Does it read as a heart? |
| 0:39–0:51 | A note a semitone above the pad's | Can you hear the harmony tighten, or only the drone? |
| 0:43–0:58 | Heartbeat every second | Does the doubling register as dread tightening, or as a metronome? Does the drone's slow tremble help or is it invisible? |
| 0:58 | The recording ends where `flood` will cut in | Does the last second feel like something about to be interrupted? |

**What `flood` should know.**

- `continuity.md` has the full state. Track 1 is in `HEART` and silent
  from bar 33 step 5; track 3 is silent from about bar 33 step 6 and is
  `PAD` with `volume` 52, `filter_freq` 47, `amp_release` 30. Set
  `IMPACT` and `WALL` at local step −1 (setting a state one step before a
  boundary was done here and measured as working). Track 2 holds the drone
  to the boundary at `volume` 73.
- Everything so far has been on a bar line and below 300 Hz, with the air
  band empty. THRONE's fractional steps and the shriek have the whole
  contrast to themselves.
- The Ab has been heard only as a held pad note (Ab2). THRONE's Ab1 is
  its first appearance as a move in the bass.
- The impact here was velocity 60. `flood`'s can be full.

## 2026-12-19: concept and arrangement, second version

**Why.** A person listened to `credits` and `kneeling` under the narrator:
"It did not work well, I hear a very low note in the background, repeating
every so often, not music." Both sections measured 30 to 40 dB under the
voice in the speech band. The plan had asked for exactly that, so the plan
was rewritten. **Everything above this entry describes the first version**
and is kept as a record; where it disagrees with `concept.md` and
`arrangement.md` as they now stand, they are right.

**What this stage did.** Rewrote `concept.md` and `arrangement.md` in
full, changed the values of `common.LADDER`, added `tools/rows.py`. No
notes, no recordings. `./compose.py build starwitch-ch1` has no PROBLEM
lines (it still assembles the two old section files).

Kept, as asked: the title, 120 bpm in 2/4 (a bar a second),
`arrangement.json` (untouched: 24 sections, the same bars, times and
energies), the motifs and their names, the four sounds.

Changed:

- **The point of view.** The band is Amelia's and plays from the first
  step: a picked figure on a clean track 3, a bass line that moves,
  something on the bar line. The Queen has no band; THRONE, drive and
  reverb are laid across it. What is withheld until 18:03 is MOUSE's two
  measures in succession, its key, the open drive for more than nine
  bars, hats and double kick. Not sound.
- **CELL is heard from 0:00** as the picking rhythm of "the picked
  figure" (three notes at steps 0, 6, 10 and a pickup at 14). Its three
  pitches change through the piece (squeezed 1–5–b9 in the Queen's hall,
  open 1–5–9 = MASTS on the ship, 1–5–3 in `brownies`, 1–5 and a gap at
  the end). Process C is now "the figure becomes the riff".
- **Harmony moves.** Each scene has a round of roots for the bass: the G
  round (G G Ab G | G G Db G, whose last two measures are VERDICT), the
  ship's changes of shape over the hum, the contour round G F Eb D in
  `alone`, the coda round B G A B.
- **The level ladder** has three columns now: the row level (what the
  energy check compares), the speech band as recorded, and what the band
  plays. Speech band from −32 (energy 2) to −25 (energy 8): about 1 dB a
  step, 18 to 11 dB under the voice in the mix. Row level −30 to −17.
  `common.LADDER` = {1: −42, 2: −30, 3: −28.5, 4: −27, 5: −25, 6: −22.5,
  7: −20, 8: −17}.
- **Drums before 18:03.** The first version refused any snare before the
  peak. The brief asks for half-time kick and snare at energies 4 to 5,
  so the kit is in `kneeling` (a heartbeat for a kick, a soft snare),
  `flood` (half-time under THRONE, which is how THRONE's 27 steps are
  heard to cross a bar line), `surge`, `alone`, `wake`, `cat`, `ignite`.
- **The silences.** Only 0:21–0:25 (the last chord's reverb), 5:30–5:33
  (the C#5 alone) and the end. The first version's "nothing" at 3:14–3:23,
  10:49–11:32 and 19:47–19:50 are rows of energy 2 with the voice
  speaking, and the check requires them to be heard: they are now one
  guitar, held chords with a plucked bass, and the figure's two notes.
- Every section's plan. Scene 1 (`credits` to `verdict`) is worked out
  bar by bar; the later sections say what each track plays, the roots,
  the cues and the hand-overs.

**Facts found on the way.**

- The window for the music's speech band **as recorded** is voice − 10 to
  voice + 6: **−36 to −20 dBFS** for the average row, −34 to −21.5 safe in
  every row. `python3 compositions/starwitch-ch1/tools/rows.py` prints it
  per row. (The note handed to the palette stage says "about −42 to −26
  as recorded"; by the check's own arithmetic in `compose.py`,
  `under = voice − (band − 12)`, that is 6 dB too low at both ends. A
  sound recorded at −42 in the band is 28 dB under the voice and fails.)
- 19:47–19:50 is a row of energy 2 in which the voice speaks (−24.1), so
  it needs the band at −34.1 or more. It cannot be silent.
- The energy check compares the level of everything, not the speech band,
  and wants rows three energies apart to differ by 1 dB or more.
- Pauses of one second in the narration: 0:27.5, 4:06, 4:39, 7:36.5,
  10:26.5 (just before the clock's first tick), 14:09 (just before
  `brownies`).

**What I am unsure about.**

- **The bottom of the ladder is not measured.** Energies 2 to 5 depend on
  sounds that do not exist yet. If the clean guitar alone cannot reach
  −32 in the band without sounding loud as a whole, or the chug cannot
  reach −29 while still muted, the table in `concept.md` must be
  corrected by the palette stage, early.
- **Whether a clean picked figure under a narrator is pleasant or
  distracting** for six minutes of ship scenes. The plan changes its
  speed or kind in every section and adds no tunes, but only a listener
  can say.
- **`flood` with a kit.** The measured flood had impacts, not a snare,
  and sat at −26.7 in the band. A snare adds there. The section has the
  wall's filter to pull, and may have to drop the snare to a lower
  velocity.
- **The row 3:13–3:23** is carried by one clean guitar from its first
  bar, because the SWISH is above the band. If the state change on track
  3 at the end of `whisper` leaves a hole, the row fails.
- **Track 3 changes state about thirty times.** Each needs half a bar of
  silence, named in the section plans. I have not counted voices through
  them.
- **The clean figure's ring against the voice budget**: notes at steps 0,
  6, 10, 14 that each ring 4 to 6 steps overlap in twos.
- Events placed inside rows without a time in the outline are still
  guesses (the surge at 4:18, "they held" at 11:41, the fourth mast at
  14:48, C → B at 17:59).

**What the palette stage should know.**

- The listener approved the four sounds: keep every existing state. Add:
  1. **Track 3 `clean`**: picked, fast attack, a note that rings 4 to 6
     steps, short release (voices), no drive, enough FM depth for a pluck,
     some reverb send. Record the squeezed figure (G3 D4 Ab4, pickup D4)
     on CELL and the open one (C#4 G#4 D#5) and write down the speech band
     of each. Target alone: about −33.
  2. **Track 2 `line`**: a bass in octave 2 (G2, Ab2, Db3) heard as pitch
     above 300 Hz. `a_level` is the control (82 with drive 55 measured
     −27.6 in the band, which is too much: find the setting for about
     −36 to −34).
  3. **The chug in the band.** As it stands its speech band is −39.
     Record it with `filter_freq` from 56 to 66 and with drive 0, 30 and
     60, on G2 with fifths and on a single G3 and D3; the plan needs it
     at about −30 without drive (`whisper`, `grit`, `orbit`) and −29 with
     a little (`kneeling`, `wake`).
  4. **`pad` in the middle register** (C#3+G#3+D#4) with the filter open,
     at the ladder's 2: `inventory` holds it for 43 bars.
  5. **A soft kick that is heard as a knock** (the heartbeat is steps 0
     and 3 of it), and the kit's snare at low velocity as a rim.
- Add the speech-band column of the ladder to `common.py` (I was allowed
  to change `LADDER`'s values only). The comment over `LADDER` ("3 dB a
  step") and `SPEECH_LIMIT`'s comment ("aim for −24") are now stale, as
  is the "aim for −24" in `instruments.md`: the aim is the ladder's
  column, −32 to −25.
- `motifs.md` needs the picked figure and the rounds; `concept.md`
  defines them.
- The audition should begin with ten seconds of `credits`' texture: it is
  the thing the first version did not have.

**What the section stages should know.**

- `sections/01_credits.py`, `sections/02_kneeling.py` and `continuity.md`
  belong to the first version. Write them again from `arrangement.md`;
  from the old `kneeling` only the hit at bar 1 (impact, bass, half-driven
  chord cleaning as it rings) is kept, with a G3 added to the chord.
- Read the three columns of the ladder. Reach a row's speech band with
  track 3 first (`filter_freq`, velocity), then check the row level.
- A figure repeats. Changes go where `arrangement.md` puts them.

## 2026-12-19: sounds and motifs, second palette (the quiet band)

The stage was run again after a person listened to `credits` and
`kneeling` under the narrator and heard "a very low note in the
background, repeating every so often, not music". "Measured" below is
from recordings made in this stage; nobody has listened to any of it.

**What this stage did.** Kept every sound and motif of the first palette
as it was (the listener approved them). Added the states and helpers the
revised plan needs for the band when it is quiet, recorded them, and put
26 seconds of them at the front of the audition. Four recordings: each
new sound alone (`experiments/e4.py`), the band together at energies 2 to
5 (`e5.py`), and the audition twice.

New in `common.py`:

- Track 3 `CLEAN` (the picked guitar: a pluck, no drive, filter open,
  short release), `MUTED` (palm mute without drive, in the band),
  `GROOVE` (`CHUG` with its filter at 70), `PAD_MID` (held chords in
  octaves 3 and 4). `a_decay` and `a_end` are now keys of every track 3
  state, so the approved four carry `STEADY` (100, 100: what the patch
  had).
- Track 2 `LINE`: a bass in octave 2 with `a_level` 80 and drive 35, at
  a low `volume`, heard as pitch above 300 Hz.
- Track 1 `KNOCK`: the soft kick with more of operator A at its front.
- `figure()` and `SHAPES` (the picked figure in its six shapes),
  `arpeggio()`, `muted()`, `bass_line()` and the four rounds (`G_ROUND`,
  `SHIP_WALK`, `CONTOUR_ROUND`, `CODA_ROUND`).
- `LADDER` corrected from the measurements, and `LADDER_SPEECH` and
  `SPEECH_WINDOW` added.

**The speech-band level of each, as recorded** (the window is −36 to
−20; the full table is in `instruments.md`, "The quiet band"):

| What | Level | Speech band | Under the voice in the mix |
|---|---:|---:|---:|
| Clean figure and bass line, energy 2 (audition bars 1–10) | −28.0 | −31.6 | 17.5 |
| Clean arpeggio, bass, knock (bars 11–14) | −27.7 | −29.8 | 15.7 |
| Muted 8ths without drive, soft kick, rim, bass (bars 15–18) | −27.0 | −28.9 | 14.8 |
| The groove: muted 16ths with fifths, bass, heartbeat kick, snare (bars 19–22) | −23.1 | −29.5 | 15.4 |
| Held chord and plucked bass (bars 23–25) | −28.5 | −33.2 | 19.1 |
| `CLEAN` alone, squeezed figure, at `volume` 80 | −27.3 | −30.1 | |
| `LINE` alone, G2 held, at `volume` 90 | −27.3 | −30.7 | |
| `KNOCK` alone, once a bar | −35.6 | −38.9 | |

The approved part of the audition measures as it did: flood −17.1 with
its speech band at −26.5, MOUSE −17.3 and −25.6, with hats and lead
−16.8 and −24.5. Whole-file peak −4.9 (in the flood; it was −5.8 with
the same notes in the first palette).

**Changed in the plan files, and why.**

- `concept.md`: the ladder's rows 2, 3 and 5 (row levels −29, −28,
  −24.5; speech band of 2: −31.5) and the paragraph that said the bottom
  was not measured. The clean figure with a bass under it cannot be much
  below −29 as a whole while its speech band is safely above −34, so
  energies 2 to 4 are only 2 dB apart in level. They differ in what is
  played. The energy check compares rows three or more apart (2 against
  5: 4.5 dB; 3 against 6; 5 against 8), and those are clear.
- `concept.md`: the track table now names the new states.
- `arrangement.json`: `audition_bars` 60 → 86. Nothing else.
- `instruments.md`: a new first section, "The quiet band"; the stale
  "aim for −24" replaced by the window and the ladder's column.
- `motifs.md`: the picked figure and the rounds.

**For the listener: what to listen for in `previews/audition.wav`** (and
`previews/audition.mix.wav` if the driver wrote one):

- **0:00–0:10** is the question this stage exists for: is this music? A
  clean guitar picks three notes and a pickup, a bass moves under it (G,
  G, A flat, G), a tick joins at 0:04 and a heartbeat at 0:08. This is
  the level and kind of the quietest passages of the piece. Is the bass
  heard as notes or as a rumble? Is the guitar pleasant, or too plain,
  too bright, too percussive?
- **0:10–0:14**: the same guitar running in 8th notes. Too pretty, too
  much like a music box?
- **0:14–0:18** and **0:18–0:22**: the palm-muted guitar without drive,
  then with a little drive and fifths. Do these read as a guitar being
  muted, and does the second read as a band with a kick and snare?
- **0:22–0:25**: a held chord with a plucked bass. It is the least
  musical of the five by design (43 seconds of the piece rest on it).
- From **0:26** the audition is the one already approved.

**What I am least sure of.**

- **Whether `CLEAN` is a guitar or a toy.** It is an FM pluck with one
  modulator; measured it is nearly a sine after the attack. If it is too
  plain, `a_level` (50, tested to 72) and `a_end` are the controls; if
  it is too sweet, a little drive (not tested).
- **The level against the voice.** Everything new sits 15 to 19 dB under
  the narrator in the speech band by measurement. That number is a
  guess of the harness's, never confirmed by ear. If the band is still
  too far back, `CLEAN`'s `volume` has 6 dB of room before the row
  passes −28 in the band; if it crowds the words, 3 dB down is still
  inside the window.
- **Two takes of the same bars differed by 1.7 dB in the speech band**
  (bars 1–4: −31.4, then −33.1). A row planned near −34 can fail on a
  bad take.
- **`PAD_MID`** is 5 dB louder as a whole than in the speech band, and
  19 dB under the voice with its attack counted. `inventory` should
  measure it early and may need the chord an octave higher.
- **The reverb tail of `CLEAN`** is nothing at send 30 (the bar after a
  chord: −74.8). The plan's "its reverb tail dies" at 0:21 needs the
  send raised for that chord, and that is not recorded.
- **`KNOCK`** was measured, not compared by ear with the heartbeat the
  listener approved. It has less low end (−38 against −33).

**What the section stages should know.**

- Start from the audition's first 26 bars: they are `credits`,
  `sails`, `whisper`/`grit`, `kneeling` and `inventory` in miniature,
  with the velocities that gave the levels above.
- In a groove the level is the bass and the kick. At full velocity the
  `kneeling` groove peaked at −7.2, as loud as the peaks; the audition
  has `BASS_MUTED` at 0.55 velocity and kicks at 72 and 56.
- The ship's figures (C#4 and up) are about 2 dB hotter in the speech
  band than scene 1's at the same `volume`.
- `SOFT_KICK` is a thud with nothing in the band; the plan's "soft
  kick" is `KNOCK`. The ticks have nothing in the band either: where the
  plan says "the picking is the pulse", it is.
- `sections/01_credits.py` and `02_kneeling.py` are still the first
  version's and still build; they are to be written again.

## 2026-12-19: sounds and motifs, second palette, run again (one fix)

**Why.** The stage's check failed on one thing: in the audition's groove
(bars 19–22) track 3 struck G2 again at step 145 while the accent's G2
from step 144 was still held.

**What this stage did.** Nothing but that fix. `common.muted()` wrote an
accent as one two-note chord of `length` steps (2 in the groove), and with
16ths the root comes again one step later. The accent is now two notes:
the root, never longer than the grid (1 step in 16ths, 2 in 8ths), and
the fifth above, which rings the full `length` (2 steps at most, the
smallest gap between accents, 14 → 16). The fix is in the helper, so
`kneeling` and `wake`, which use it, inherit it. No sound, state, motif
or note of the audition was otherwise changed.

Checked: the driver's own check on the audition returns no problems; the
build has no PROBLEM lines. The audition was recorded once more.
**Measured**, bars 19–22: level −23.1, speech band −29.5, 15.4 dB under
the voice in the mix: the same as before the fix to the decimal. The
other quiet-band rows are within 0.3 dB of the table in the entry above
(1–10: −27.9 / −31.5; 11–14: −27.8 / −29.9; 15–18: −27.0 / −28.9; 23–25:
−28.8 / −33.5). Whole file: peak −4.9 dBFS, no flat-topped samples.

**For the listener.** The notes on what to listen for in the entry above
stand unchanged. By design the only audible difference is at 0:18–0:22:
the root of each accent is now one clean 16th, not a note retriggered
under itself.

**What I am unsure of.** Nothing new; the list in the entry above stands.
The audition's voice count reads 8 of 8 in the Queen's passage (it did
before): `flood` should count its long releases.

**What the section stages should know.** A helper that repeats one pitch
on a grid must not hold a note past the next strike of that pitch: the
build reports it as a PROBLEM. `muted()` is safe for any `length` now;
`figure()`, `arpeggio()` and `bass_line()` were not changed and passed
the same check in the audition.

## 2026-12-19: section 1, `credits`, second version

**Why.** The first `credits` was a drone and a pad, 40 dB under the voice
in the speech band; the listener heard "a very low note … not music".
This one is written from the revised plan. "Measured" is from recordings
of this stage; nobody has listened to it.

**What this stage did.** Rewrote `sections/01_credits.py` and the
`credits` entry of `continuity.md`. Three previews. The build has no
PROBLEM lines; voices up to 4.

By design: from step 0 a clean guitar (track 3) picks the squeezed figure
on CELL, ten measures (bars 1–20), over a bass (track 2) that walks the G
round once and then leans Ab–G again; a tick (track 1) on the first bar
line of measures 3 to 8. The figure's top note, Ab4, is in every measure
and the bass and lower notes move under it (G3 D4 Ab4; over Ab: Ab3 Eb4
Ab4; over Db: Db4 Ab4 with the third hit left out). The second half of
the round rises to the Db: velocities, a brighter pluck, the guitar's
reverb send opening. Measures 9 and 10 have no tick and no pickups. At
bar 21 (0:20) the figure's three notes are strummed as one chord, ending
on the bar line of 0:21; nothing is played in bars 22–25, and the chord's
reverb is what is left.

**Measured (third take, `previews/credits.wav`).**

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 0:00–0:21 | 2 | −27.3 (ladder −29) | −30.3 (ladder −31.5) | 16.7 |
| 0:21–0:25 | 1 | −41.7 (ladder below −42) | −48.2 | voice silent |

Peak −13.5 dBFS. No clicks listed. Bars 1–20 lie between −26.1 and −29.9
(the lowest is bar 14, the Db measure's second bar, where the hit is left
out); the mid band is within 3 dB from bar to bar throughout, so there is
no bar in which the middle register is empty. The chord bar is −25.9. The
tail: −36.6, −44.3, −53.4, −60.0, and −74.5 in the second after. The
analyzer's "level changes by −11 dB at bar 22" and "−9 dB at bar 24" are
the stop and the tail.

The row is 1.7 dB over the ladder's level for energy 2 and 1.2 over its
speech band. I left it there on purpose: the complaint was that the music
was not heard, 16.7 dB under the voice is still in the quieter half of
the 6 to 22 allowed, and the rows three energies above it (the groove,
−23 in the palette) are clear of it by 4 dB.

**Two faults found and fixed on the way.**

- **A state set at step 0 is not in place for a note at step 0.** In the
  first take the bass's first note had the drone's attack and sustain
  (bars 1–2: 14 dB more below 150 Hz than bars 3–4, bar 2 at −24.7) and
  the guitar's first bar was 2.5 dB down in the mid band. The audition's
  first bars have the same fault. Fix: **`common.STARTING` is now `TICK`,
  `LINE`, `CLEAN`, `FAR`**, not `HEART`, `DRONE`, `PAD`, `FAR`. Measured
  after it: bars 1–2 match bars 3–4 below 150 Hz to 0.2 dB. The audition
  still sets every state it uses, so it is unchanged in what it plays
  (its first two bars should now measure as its bars 3–4 do; not
  re-recorded).
- **The last chord left no tail** with the effects as they start (bar 22
  −42, bar 23 −86), even at send 112. `reverb_highpass` 0 and
  `reverb_decay` 110 from bar 20 step 4 give the tail above. They are
  left at those values across the boundary.

**Changed in the plan files, and why.** `arrangement.md`, `credits`: an
"as composed" paragraph (the chord is G3+D4+Ab4; the swell is velocity
and `a_level` since `CLEAN`'s filter is already open; the reverb send and
the two reverb parameters; the pickup dropped in measure 4; who sets
which state for the hit; the starting states). `instruments.md`: the two
findings above, at the top. `common.py`: `STARTING` and a comment.
`continuity.md`: the `credits` entry rewritten; the `kneeling` entry
marked as the first version's.

**What I am unsure of.**

- **Whether it is music to a listener.** By measurement it is in the band
  in every bar and repeats a figure of four hits over a bass that changes
  note. Whether the FM pluck reads as a guitar and the bass as notes is
  for the person who listens.
- **The chord G–D–Ab** as the last sound. It is a minor ninth left
  hanging by design. If it sounds sour and not suspended, the plan's
  G3+D4 is one line away (`CHORD`).
- **The tail's length.** It is 20 dB down in two seconds and at −60 when
  the hit lands. It could be longer (decay 120 measured: −45 at the
  boundary) if the held breath should be fuller.
- **Reverb high-pass 0** was only measured on this chord. It may let more
  low end into the room than later sections want; `kneeling` should put
  24 back when it goes dry.
- **The tick** is above 5 kHz and by the palette's finding keeps time for
  nobody on a small speaker; the picking is the pulse.
- I could not run `tools/win.py` in this session (not permitted), so
  nothing here is measured finer than a bar.

**For the listener: `previews/credits.mix.wav`.** From 0:00: is a guitar
figure heard under the credits, and a bass moving under it (it changes
note at 0:04, 0:06, 0:12 and 0:14)? Does the figure get in the way of the
words? At 0:20, one chord, and then four seconds in which it fades: does
that read as the band stopping with the narrator?

**What `kneeling` should know.**

- `continuity.md` has the full state. Track 1 is in `IMPACT`. Tracks 2
  and 3 are in `LINE` and `CLEAN`, **not** `DRONE` and `PAD`: set every
  key of the states the hit needs, at local step −1 or earlier, never on
  the step of the note.
- The reverb is at high-pass 0 and decay 110 with a tail still falling
  (−60 at the boundary). Put `FX_START`'s 24 and 100 back when the groove
  goes dry at bar 7, or say why not.
- The old `sections/02_kneeling.py` still builds but assumes `DRONE` and
  `PAD`; it is to be written again.
- This section's row is −27.3 with its speech band at −30.3. The row
  0:25–0:31 (energy 3) should not be below that; the groove (energy 5)
  must be at least 1 dB above it as a whole and was −23.1 in the palette.
- Bar 26 of the song is the second bar of a measure on this section's
  grid. The grid was broken off at bar 21, so `kneeling` starts its own.

## 2026-12-19: section 2, `kneeling`, second version

**Why.** The first `kneeling` was a drone, a dark pad and a heartbeat,
37 dB under the voice in the speech band; the listener heard "a very low
note … repeating every so often, not music". This one is written from
the revised plan. "Measured" is from recordings of this stage; nobody has
listened to it.

**What this stage did.** Rewrote `sections/02_kneeling.py` and the
`kneeling` entry of `continuity.md`. Six previews of the section and two
of bar ranges. The build has no PROBLEM lines; its voice estimate is 7 of
8 (by my count 6 at the hit, 4 in the groove).

By design:

- **Bars 1–4 (0:25).** One hit on the step: an impact, the bass on G1,
  and the guitar on G2+D3+G3+D4 with about half the wall's drive, wet, in
  the hall `credits` left. The drive is taken out of the chord over three
  bars while it rings. A heartbeat (the kit's kick, soft) at bar 3.
- **Bars 5–6.** The band's picked figure, once, clean, on the lean: Ab3
  Eb4 Ab4 over Ab2, with a heartbeat. Not in the plan: see below.
- **Bars 7–33 (0:31).** The first groove: muted 16ths with accents in
  fifths on CELL and a little drive, a muted bass on CELL an octave
  under, lub-dub for a kick, a soft snare on the bar line CELL leaves
  empty. Bars 7–22 walk the G round once (G G Ab G | G G Db G), with a
  hole in the Db measure and two pickups left plain. Bars 23–30: a root a
  bar (G Ab …) and a pulse in every bar (lub-dub, snare-dub). Bars 31–33:
  stuck on Ab. Nothing swells after bar 19. Bar 33 chokes two steps
  before the cut.

**Measured (sixth take, `previews/kneeling.wav`).**

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 0:25–0:31 | 3 | −25.6 (ladder −28) | −30.9 (ladder −31) | 17.6 |
| 0:31–0:58 | 5 | −23.3 (ladder −24.5) | −29.3 (ladder −29) | 15.0 |

Peak −8.2 dBFS. No clicks listed. In the speech band, bar by bar, the
first row is −29.9, −30.2, −30.6, −31.5, −33.0, −31.0: no bar of it is
out of the band. The groove, four bars at a time, is between −28.8 and
−30.2 in the speech band; its quietest bar as a whole is the second bar
of the Db measure (−26.9), where the hole is. The snare's noise is on
the snare (air band −39 in the 150 ms round it, −55 or lower at the
kicks). Against `credits` (energy 2, −27.3): the groove is 4 dB above
it, the right way round. The last 0.15 s of the section is digital
silence.

The first row is 2.4 dB over the ladder's level for energy 3, outside
the 1.5 the concept allows, with its speech band on the ladder. I left
it: what is over is the hit's low end (the impact and G1), the bars
after it fall from −23.2 to −29.1, and the groove's entry at 0:31 is a
step of 5.7 dB from the bar before it. The concept says the speech band
wins where the two disagree.

**Three faults found on the way, all about when a parameter change is in
place.** They matter to every later section.

- **`common.drums` did not switch kick and snare in time.** With its
  switch three eighths of a step before the hit, the snare had no noise
  and the next kick had the snare's, in three takes running, though the
  MIDI sent is identical to the audition's, where the snares measured in
  place (I compared the events). With the switch 1.5 steps before, every
  hit is right. **The helper's default lead is now 1.5 steps** (not
  earlier than a quarter step after the hit before it).
- **A state set half a step before a note is not reliably in place.**
  The heartbeat of bar 3 came out in one take with the impact's level
  and decay. Every state in this section is now set 1.5 steps or more
  before its note, two tracks never on the same step; after that two
  takes of the groove matched to 0.1 dB.
- So **the section does not run to its last step**, as the plan asked:
  `flood` must set three states before its first note, so bar 33 stops
  after step 5 (track 1 after step 3). That is a quarter of a second of
  dry silence before the cut. It anticipates the cue's stop by a quarter
  of a beat, on purpose.

**Changed in the plan files, and why.**

- `common.py`: `drums()` has a `lead` argument, default 1.5 steps, and a
  note of the measurement. This also changes when the audition switches
  its kit (earlier, into gaps that are silent); the audition was not
  recorded again.
- `arrangement.md`: an "as composed" paragraph under `kneeling` (the
  chord's voicing; the figure in bars 5–6; the kit soft for heartbeat
  and snare; the hole; snare-dub; the filter; the choke; the reverb put
  back) and a note at the head of `flood` about where it starts from.
- `instruments.md`: "Found in `kneeling`" at the top: the two lead-time
  findings, the hit chord and the groove as measured.
- `continuity.md`: the `kneeling` entry rewritten.
- `tools/events.py` (new): prints the MIDI events of a song file between
  two steps. It is how the audition's and this section's snare were
  compared.

**Departures from the plan I chose, not forced.**

- **The figure in bars 5–6.** The plan had track 3 silent there while it
  changed state, with the bass's Ab and a heartbeat covering. That is two
  bars of exactly what the listener rejected, under "Chapter 1, Lonely".
  The clean figure on Ab is the measure `credits` played twice, so the
  band is recognisably the same band after the hit, and the groove's G
  then answers its Ab.
- **Snare-dub from bar 23**, not a second lub: one track cannot play kick
  and snare on one step, and the snare is the newer sound.

**What I am unsure of.**

- **Whether the groove reads as a muted guitar and a band**, or as a
  buzz with a thump. By measurement it is where the palette's groove was.
- **The choke at 0:57.75.** A quarter second of nothing before the first
  peak may read as a breath or as a dropout. If `flood` finds that states
  set one step before its hit are reliably in place, `CHOKE` can go from
  5 to 6 (one accent more, one step of air).
- **The gap before 0:31.** The figure's last note ends at bar 6 step 5
  and the last quarter second of bar 6 measured −59.5: a second small
  silence, made by the same need. It falls under the last word of the
  chapter title.
- **The hit against the groove.** The hit bar (−23.2) is as loud as a
  groove bar. Its peak is 5 dB lower (−13.1 against −8.2) and it has no
  kick or snare, so by design it is a chord, not a louder groove; a
  listener should say whether 0:31 still reads as the step up.
- **The Db measure's hole** (half a second without guitar or bass, the
  kit going on). In `credits` the same hole was one missing note.
- **Why the lead needed varies.** Three eighths of a step worked in the
  audition and never here. I do not know what differs; 1.5 steps is what
  was measured to work, not a known safe minimum. The hats and double
  kick of `mouse` leave less than that between hits.
- The reverb's change back to `FX_START` at bar 6 step 7 falls under the
  last of the figure's tail (send 30). Nothing shows in the measurements.

**For the listener: `previews/kneeling.mix.wav`** (it starts two seconds
before the section, at 0:23).

- **0:25**, under "Episode 1 … Chapter 1, Lonely": one hit and a chord
  that rings for four seconds and loses its edge. Is it heard as a chord,
  and does it sit behind the words?
- **0:29**: three picked notes, the guitar figure from the credits. Is
  it recognised?
- **0:31**: the groove. Does it read as a band (a muted guitar chugging,
  a bass, a kick and a snare), and is it music with the voice over it?
  Is the bass heard to move at 0:35, 0:43 (higher: the D flat) and 0:45?
  From 0:47 the note changes every second; from 0:55 it stays on the
  upper note. Does that feel like closing in?
- **0:57.75**: everything stops for a quarter of a second before `flood`.
  Breath or dropout?
- Does anything cover the words? The groove is 15 dB under the voice by
  measurement, the middle of what is allowed.

**What `flood` should know.**

- `continuity.md` has the full state. In short: track 1 is the kit at
  `volume` 100 and `drive` 20 with the kick's parameters in; track 2 is
  `BASS_MUTED`; track 3 is `GROOVE` with `filter_freq` 72; track 4 `FAR`;
  the effects are `FX_START` and dry. Nothing is moving. Nothing rings.
- **Set states at local step −2 to −1.5, a quarter step apart**, not at
  −1 or −0.5. Tracks 2 and 3 are silent from bar 33 step 6, track 1 from
  step 4.
- `common.drums` switches 1.5 steps ahead. THRONE's extra kicks on
  fractional steps close to a snare will get less; check the snare's
  noise in the air band at the hit (`tools/win.py` on a 0.15-bar window)
  as this stage did.
- The piece's bar lines fall about 40 ms late in a preview's table, so a
  hit on a bar line shows as a peak in the bar before. It is not a click.
- `flood`'s bar 1 is the second bar of this section's last measure.
- The groove is −23.3 with its speech band at −29.3; the ladder's 8 is
  −17 and −25.

## 2026-12-19: section 3, `flood`

"Measured" is from recordings of this stage; nobody has listened to it.
The listener's notes on `credits` and `kneeling` had not come back when
this was written (`state.json` has no feedback), so nothing here answers
them.

**What this stage did.** Wrote `sections/03_flood.py` and the `flood`
entry of `continuity.md`; added "As composed" to `flood` in
`arrangement.md`. Five previews. The build has no PROBLEM lines; voices
8 of 8 (see below).

By design:

- **Bar 1 (0:58), on the step:** kick, bass G1 and the wall G2+D3 at full
  level out of `kneeling`'s quarter second of silence. The G that
  `kneeling`'s Ab wanted arrives as the Queen's.
- **Wave one, bars 1–29.** THRONE on bass and wall, eight cycles of 27
  steps, over the kit in half-time (kick on odd bars, snare on even). A
  kick with every Db, wherever it falls. The shriek from bar 2: C8, D8,
  E8, each bent up a tone, ending at bar 26. Reverb and delay sends and
  the delay's feedback rise to bar 20. The ninth cycle starts on the bar
  line of bar 28 and is cut off on its Ab at 1:27.
- **Bars 30–33 (1:27): defiance.** CELL on G twice, the wall in fifths
  with its drive, dry, bass and kick on every hit. The second measure
  loses its pickup to
- **bar 33 step 5.5:** THRONE again, half a step off the 16ths, six
  cycles. No shriek, no snare; the kick on even bars. The wall's filter
  closes a little, the sends fall, the fifth cycle has no wall on its Db,
  the sixth ends on a G that the bass holds into `floor`.

**Measured (fifth take, `previews/flood.wav`).**

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 0:58–1:27 | 8 | −17.9 (ladder −17) | −26.1 (ladder −25) | 12.1 |
| 1:27–1:54 | 7 | −19.9 (ladder −20) | −28.8 (ladder −26.5) | 14.3 |

Against `kneeling`'s groove (energy 5, −23.3): 5.4 dB above it. The cut:
the last quarter second of `kneeling` −38.8 (its last notes' ends), the
first bar of `flood` −17.3. Defiance (bars 30–33): −18.9, speech band
−27.9, air band −60 (dry, no snare, no shriek). The end: the speech band
in the last five bars −33.0, −31.8, −30.0, −31.7, −37.6. The three
"clicks" the analyzer lists are snares (bars 2, 18, 28). In a 150 ms
window the snare of bar 28 has −28.8 in the air band and the kick of bar
30 −54.3: both kinds are in place.

How it got there, take by take:

1. Wall filter 60 (`WALL`), closing to 52: rows −17.6 / −28.7 and −19.6 /
   **−32.4**. Level right, both rows too dark.
2. Filter 66 closing to 60, bass 96 → 90: −17.3 / −25.4 and −19.5 /
   −29.1. Peak −4.6.
3. Kicks 112/118 → 106/110, filter closing to 62: peak −5.1; −17.3 /
   −25.4, −19.5 / −28.8.
4. Wall's last chord lengthened, snare of bar 28 softer: peak −4.1.
5. Wall and bass down a little as the sends rise (bars 14–20), wall kept
   up and bass taken down at the end: the table above; peak −4.2.

**What I am unsure of.**

- **The peak.** The plan's target is −6. Five takes gave −4.1 to −5.1,
  in a different bar each time (19 to 28), wherever a kick, the bass and
  the wall start together while the room is flooded. Three reductions
  moved the rows by half a dB and the peak hardly at all, so it is the
  coincidence and not the level. It is inside the −9 to −4 the stage
  asks for and under −3. If the whole-piece recording needs more room,
  the kit's `volume` (116) is the place: not tried.
- **Wave two's speech band, −28.8** against the ladder's −26.5: 0.3
  outside the concept's 2 dB tolerance, 14.3 under the voice. The row
  includes four bars that fall to `floor`'s level. I left it: the wall's
  filter would have to stay at 66 to the end, and the closing is the one
  thing wave two does.
- **Eight voices.** Counted by hand with the real releases (the build's
  estimate does not know them): 8 at eighteen moments (each change of
  chord that meets a drum, for about a quarter of a second), never 9.
  No voice is cut by that count; the estimate of release time is rough.
  If the shriek is heard to drop out, shorten `WALL_RELEASE` (36).
- **Fourteen cycles of one riff in 56 seconds**, unvaried in pitch. The
  variation is where it lies on the kit, what the kit loses to it, and
  the slow changes. Whether that reads as relentless or as a loop is for
  a listener.
- **Whether 27 against 16 is heard as "across the bar"** or only as
  disorder. The kit is the only thing that says where the bar is, and it
  is dry and centred for that reason.
- **The slide.** THRONE's Db is bent down a tone and the bend let go as
  the G starts; with the wall's release still sounding there is a short
  upward blip in the Db's tail under the new note. As in the approved
  audition; not visible in any measurement.
- **Defiance** changes the wall's attack, release and sends two steps
  before the cue, under the held Ab, and back 1.5 steps before THRONE's
  return. Measured, the hits are dry and the return is wet; whether the
  Ab's last quarter second sounds different is unheard.
- The bass's G1 and the wall's tail past the boundary are not measured:
  a section preview stops at the boundary.

**For the listener: `previews/flood.mix.wav`** (it starts two seconds
before the section, at 0:56).

- **0:58**: does the wall arrive as a cut, on the word? Is it too much
  over the narrator, or not enough for "a minute of screaming"?
- 0:58–1:27: a drum kit playing slowly and evenly, and a low riff that
  does not line up with it. Is the riff heard as one thing coming round,
  and the kit as keeping time under it? The high held note from 0:59:
  a shriek, or a whistle that annoys?
- **1:27**: four seconds where everything is suddenly in time and dry.
  Is that heard as an answer? At 1:30.7 it is interrupted.
- 1:31–1:54: the same riff, duller, emptier, fading. Numb, or just
  quieter?

**What `floor` should know.** `continuity.md` has the state. In short:
the bass's G1 rings to `floor` bar 4 step 0 and is weight only; the
wall's tail is the only thing in the middle register and it is dying, so
give bars 1–4 something picked. Track 3 is `WALL` with filter 62,
`volume` 78, reverb send 40, release 36, silent from bar 56 step 6.5;
track 1 is the full kit; track 4 is `FAR`; the effects are `FX_START`.
Nothing is moving.

## 2026-12-19: section 4, `floor`

"Measured" is from recordings of this stage; nobody has listened to it.
`state.json` has no feedback from the listener, so nothing here answers
any.

**What this stage did.** Wrote `sections/04_floor.py` and the `floor`
entry of `continuity.md`; added "As composed" to `floor` in
`arrangement.md`; corrected one line in `continuity.md`'s `flood` entry
that the reviewer had found (the held G1 is struck at bar 53 step 7.5,
not bar 54). Two previews: the section, and its boundary with `flood`.
The build has no PROBLEM lines.

By design:

- **Bar 1 (1:54), on the step:** the heart (lub-dub, track 1), with the
  Queen's held G1 and the wall's tail. At step 6 the guitar, clean: D4,
  Ab4, pickup D4, the squeezed figure without its root. Bars 3–4: the
  figure whole.
- **Bars 5–36:** the bass as a line, G G G Ab, four times; the figure on
  CELL with its pickup every measure; the heart every measure. One small
  difference per cycle (a re-plucked bass note, a hit only touched, a
  pickup left out, a softer dub). The guitar's room closes over bars
  2–12 and its pluck dulls over bars 13–34. Nothing swells.
- **Bar 35 (2:28): TEARS**, Bb5, Ab5 (bar 37), G5 (bar 39), far and wet.
  The figure gives up its top note under them.
- **Bar 39:** one G3, one G2, the heart, and the G5 left ringing into
  `whisper`.

**Measured.**

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 1:54–2:32 | 3 | −27.3 (ladder −28) | −30.5 (ladder −31) | 16.4 |

It was in place on the first take, so nothing was revised. Against its
neighbours: `flood`'s second wave −19.9 (7.4 dB above); `credits` −27.3
with −30.3 in the band (the same distance behind the voice, as the
ladder says of energies 2 and 3: what differs is the heart, the pickups
and no thin ending). Four bars at a time the speech band stays between
−29.9 and −31.3; under the tears −30.0 and −30.9. Peak −13.0. No clicks.
The boundary (`previews/into-floor.wav`): `flood`'s last two bars −24.4
and −28.0, then −28.7, −26.4, −25.4, −27.5: no hole and no jump, and the
analyzer finds no problem there.

**Changed in the plan files, and why.** `arrangement.md`, `floor`: the
"As composed" list. The three that matter: heart and figure from bar 1,
not bar 5; the figure keeps two notes under TEARS; this section leaves
track 3 in `CLEAN` and silent, for `whisper` to set.

**What I am unsure of.**

- **Bar 1 is thin in the band** (−36.8 in the speech band, 22.7 under
  the voice for that one second; bar 2 is −29.6). It is the heart, the
  held G1 and two picked notes from step 6. I left it as the second in
  which the wall is gone. If 1:54 reads as a hole, put the root G3 on
  step 2.5 or 3 of bar 1 (the state is set at step 1; 1.5 steps of lead).
- **The heart.** The kit's soft kick with `a_level` 70 was never
  recorded alone; it is 2 to 3 dB of the low band in the odd bars, and
  the bars do not show what it adds between 300 Hz and 1 kHz. Whether it
  is heard as a knock on small speakers is for a listener.
- **TEARS at `volume` 62.** The high band rises 16 dB in its bars and
  the speech band does not fall when the figure thins, so it is there;
  whether three sine-like notes far in the reverb read as grief or as a
  doorbell is unheard. `whisper` repeats them at 3:00 at the same
  setting.
- **Thirty-two bars of one figure** with very small differences. That is
  the plan ("stuck"), and the voice speaks throughout; a listener may
  still find cycles 2 and 3 (bars 13–28) too alike.
- **The Bb5 over Ab3+Eb4** at bar 35 is for one measure the open stack
  of fifths that the concept keeps for the ship. Unplanned; kept.
- The G5's tail into `whisper` is measured only as far as the recording
  ran: −45 in the second after the section.
- One take only of the section. Two takes of the same score have
  differed by up to 1.7 dB in the speech band before; this row has 5 dB
  of room on the far side.

**For the listener: `previews/floor.mix.wav`** (and
`previews/into-floor.mix.wav` for the ten seconds before it).

- **1:54**: when the wall stops, is what is left heard at once as the
  guitar from the opening, or is there a hole first?
- 1:58–2:28: guitar, a bass that leans up a semitone every eight
  seconds and comes back, a heartbeat every two seconds. Is the
  heartbeat heard at all? Is this music behind the voice, or wallpaper?
- **2:28**: three high notes, one every two seconds, falling. Heard?
  Too loud for the words?

**What `whisper` should know.** `continuity.md` has the state. In short:
tracks 2 and 3 are silent from local steps −2.5 and −3.5 so that states
can be set at −2; track 1 is the soft kit on the kick's parameters with
`a_level` 70; track 4 is `FAR` at `volume` 62 with a G5 ringing until
about bar 2 step 3; the guitar's `reverb_send` is 0 and its `a_level`
42; the effects are `FX_START`. `whisper`'s bar 1 is the second bar of
this section's last measure, so its first kick follows the last heart by
one bar.

## 2026-12-19: section 5, `whisper`

"Measured" is from recordings of this stage; nobody has listened to it.
`state.json` has no feedback from the listener, so nothing here answers
any.

**What this stage did.** Wrote `sections/05_whisper.py` and the `whisper`
entry of `continuity.md`; added "As composed" to `whisper` in
`arrangement.md`. Two previews of the section. The build has no PROBLEM
lines (voices: up to 8 of 8 is the piece's figure, from `flood`; this
section is 6 by hand).

By design:

- **In time:** the muted guitar without drive, 8ths on G3 with CELL's
  accents, forty bars on one pitch; a soft kick on each measure's first
  bar line and the rim on its second. **Bars 9–12:** kick and rim out,
  the notes between the accents softer.
- **Not in time:** the Queen's lean, G2 Ab2 G2, on the bass as a growl
  with no reverb, three times (from bar 2 step 2.5, bar 13 step 1.5, bar
  31 step 3.5), every entry on a half step, spacings of 11, 13 and 17
  steps in a different order each time, each note swelling in level and
  FM depth. The last G of each statement sinks and is held, quiet, until
  just before the next.
- **Bar 28 (3:00): TEARS**, Bb5, Ab5, G5, as at 2:28. The third lean
  crosses it.
- **Slow:** the chug's filter 85 → 91 by bar 21 (the question), → 87 by
  bar 40. The lean is nearest the second time.
- **Bar 40:** three chugs, a rim, the bass let go at step 4, a cut.

**Measured** (second take).

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 2:33–3:13 | 4 | −27.0 (ladder −27) | −29.1 (ladder −30) | 15.0 |

Against `floor` (energy 3): −27.3 and −30.5; the step is what is played
(8ths, the rim, the growl), plus 1.4 dB in the band. Four bars at a time
the speech band runs −30.1 (the held breath) to −27.8 (under the tears).
Peak −10.5. The boundary with `floor` is continuous (−28.7, then −27.6).

What the two takes showed:

- Take 1 had the lean's FM depth peaking at 72 to 82. It measured only
  in the low band (+2 to +3 dB under each swell) and not at all above
  150 Hz: a low note in the background, which is the failure the
  listener named. Take 2 has peaks of 82 to 94: the second statement
  adds about 1 dB to the mid band (bars 13–17) and lifts the high band
  from −35 to −21; the first adds less (0.5 dB, high band −32).
- The preview lists a "click" on rim onsets (seven in take 1 at
  velocities 60 to 66, one in take 2 at 54 to 60). The rim's air band is
  the same as `kneeling`'s snare (−7 relative). I take them as onsets,
  not faults.
- In take 1 the kick bars from bar 33 showed air at −35 instead of −60.
  Measured in quarter bars with `tools/win.py`, it is the next bar's rim
  starting in the last 40 ms of the kick's bar (the recording's bar
  lines drift a little late over 40 s), not noise on the kick.

**Changed in the plan files, and why.** `arrangement.md`, `whisper`: the
"As composed" list. The ones that matter to others: the chug runs to bar
40 step 4 (a bar of one chug and a rim under the voice would have been a
hole); neither `clean` nor `swish` is set here; the bass's quiet G
between statements is the lean's last note held, not a separate note.

**What I am unsure of.**

- **Whether the growl is heard as the Queen at her ear**, or still as
  bass weight under a guitar. By measurement the second statement is in
  the mid band; the first and third are marginal. If the listener does
  not hear it, raise the `a_level` peaks in `LEANS` (94 is the top
  tried) or `drive` (55), not `volume`: more volume is more 98 Hz.
- **FM depth at 94 on the bass** was never recorded alone.
  `instruments.md` warns that at 82 with drive 55 the fundamental was 14
  dB under the third harmonic. That is wanted here (a growl), but its
  timbre is unheard.
- **The held G2 between statements** (`volume` 36, 5 and 13 seconds
  long) is a low sine-like note. The chug carries those bars; the note
  is weight. It may be better gone for part of the long hold (bars
  18–31).
- **Forty bars of one pitch.** That is the plan (frozen), the variations
  are small, and the same idea returns in `grit`. Whether bars 21–27
  (chug, kick, rim, a held bass, nothing else for seven seconds) hold a
  listener is unheard.
- **The rim** at velocity 54 to 60 is a short burst of noise up to the
  air band on every second bar. Whether it reads as a rim or as a small
  snare, and whether it is too present under a whisper, is for a
  listener.
- TEARS over the bass's Ab2 (bar 33): a minor ninth three octaves wide
  for about a bar. Chosen, unheard.
- Bar 40 is thin after step 5 (−32.3 in the speech band for the bar).

**For the listener: `previews/whisper.mix.wav`** (it starts two seconds
before 2:33).

- **2:33**: does the picked guitar turn into a muted, ticking one on the
  step, and is it music or a metronome?
- 2:35, **2:46**, 3:04: a low growling note leans up a semitone and
  back, not in time with the guitar. Heard at all? Is the second one
  (2:46–2:51) closer than the others?
- 2:41–2:45: the drums stop for four seconds. Noticed?
- **3:00**: the three falling notes again.

**What `dragged` should know.** `continuity.md` has the state. In short:
everything of this section is silent by bar 40 step 6 and the room is
dry; track 3 is `MUTED` (`volume` 120, filter 87) and silent from local
step −3; track 4 is `FAR` at `volume` 62, silent since bar 34; track 2 is
the growl at `volume` 14; track 1 is the soft kit on the **snare's**
parameters; the effects are `FX_START`. Forty bars are twenty measures,
so `dragged`'s bar 1 continues this section's measure grid.

## 2026-12-19: section 6, `dragged`

"Measured" is from recordings of this stage; nobody has listened to it.
`state.json` has no feedback from the listener, so nothing here answers
any.

**What this stage did.** Wrote `sections/06_dragged.py` and the `dragged`
entry of `continuity.md`; added "As composed" to `dragged` in
`arrangement.md`. Four previews of the section (the second was a repeat
of the first: an edit had not been applied). The build has no PROBLEM
lines.

By design:

- **Bars 1–10 (3:13, energy 2):** SWISH on the step, centre to left and
  into the reverb; one clean guitar in a wet room, the squeezed figure
  growing a note a measure (2, 3, 4, 4, then 3 and cut). No bass, no
  drum.
- **Bars 11–26 (3:23, energy 6):** the march, entering whole on the
  step: a clank on every bar line (a second foot on step 4 from bar 15),
  sustained driven fifths struck every bar, G F Eb D a phrase each, the
  last bar of each phrase struck twice; the bass an octave down, in
  quarters from bar 15. The filter opens 66 → 70 by bar 24.
- **Bars 27–42:** the descent again, going away: level, filter and
  reverb send by automation along one line, and fewer strikes (every
  bar, every two bars, one chord for four).
- **Bars 43–45:** G2+D3+G3 over G1, far, let go at bar 45 step 4; the
  last clank at bar 43.

**Measured** (fourth take).

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 3:13–3:23 | 2 | −28.2 (ladder −29) | −32.1 (ladder −31.5) | 17.6 |
| 3:23–3:58 | 6 | −22.1 (ladder −22.5) | −27.7 (ladder −28) | 14.2 |

Against `whisper` (energy 4: −27.0 and −29.1) the first row is 1.2 dB
down and the second 4.9 up. Peak −9.4. The first bar follows `whisper`'s
last (−30.6) at −25.9, with the SWISH in the high and air bands.

What the takes showed:

- Take 1, guitar at `volume` 84: the first row was −26.0 with its speech
  band at −29.9, louder than `whisper`. At 74: −28.2 and −32.0.
- Take 1, march filter 62 → 66 → 56, far `volume` 64, bass 80: the
  second row was −23.2 with its speech band at −30.3, and bars 42–45
  were 10 dB under the march in the mid band. With the filter 66 → 70 →
  61, far `volume` 70, bass 74 and the octave on the last chord: −22.4
  and −28.0, the last bars within 3 dB of the march's mid band until
  bar 45.
- The preview's "problems" line lists 33 clicks. All are at steps 0.0x
  and 4.0x of bars 11–43: the clanks' onsets.
- Bar 42 (the fourth bar of the one held D chord) dips in the mid band
  (8.7 against 13 to 14 around it) while its low band rises. I do not
  know why; it is one bar.

**Changed in the plan files, and why.** `arrangement.md`, `dragged`: the
"As composed" list. What matters to others: the bass does **not** hold G
across the boundary (it is let go at bar 45 step 4 so `surge` can set
its muted state); the march ends at −26, not the ladder's 3; track 1 is
left as the full-weight `KIT`, track 4 as `SWISH_STATE`.

**What I am unsure of.**

- **The row 3:13–3:23 is at the quiet edge**: speech band −32.1, and two
  takes of one score have differed by 1.7 dB there (`instruments.md`).
  If it reads as too thin, raise `GUITAR_VOLUME` (74) by 3 or 4.
- **Whether the clank reads as armoured feet** or as a tick with a
  thud: the palette's listener notes never came back on it, and here it
  sounds 55 times.
- **Whether sustained driven fifths under 35 seconds of speech sit on
  the words.** They measure 14 dB under the voice, which is inside the
  window, but they are continuous, which the chugs before them were not.
- **`MARCH` is a new state, unheard**: drive 90 with FM depth 86 and an
  attack of 14, on fifths as low as D2+A2.
- The recession is one straight line for 16 bars; whether it reads as
  walking away or as a fade is for a listener.
- The last half bar is empty but for reverb (bar 45: −32.4), as the end
  of `whisper` was. Two sections in a row end with a short breath.

**For the listener: `previews/dragged.mix.wav`** (it starts two seconds
before 3:13).

- **3:13**: a hiss moving away to the left, and one guitar left alone.
  Is the guitar heard, and is it music?
- **3:23**: do the feet and the heavy chords come in on the word, and do
  the clanks read as feet?
- 3:23–3:39: are the chords in the way of the words?
- 3:39–3:58: does the march walk away?

**What `surge` should know.** `continuity.md` has the state. In short:
tracks 2 and 3 are silent from about local step −2.5 and both must be
set whole (track 3 has reverb send 104, `volume` 70, filter 61; track 2
`volume` 48); track 1 is the full kit on the kick's parameters; this
section's bar 45 was the first bar of a measure, so `surge` starts its
own grid; the march was not on CELL, so `surge`'s riff is the first
driven CELL since `flood` bars 30–33.

**Harness wish.** Early in this stage `/dev/snd/midiC4D0` refused access
for about three minutes (every sound device changed at once; it came
back by itself). `compose.py preview` could wait and retry once before
giving up.

## 2026-12-19: section 7, `surge`

"Measured" is from recordings of this stage; nobody has listened to it.
`state.json` has no feedback from the listener, so nothing here answers
any.

**What this stage did.** Wrote `sections/07_surge.py` and the `surge`
entry of `continuity.md`; added "As composed" to `surge` in
`arrangement.md`. Two previews of the section and one of the boundary
with `dragged`. The build has no PROBLEM lines.

By design:

- **Bars 1–4 (3:58):** on the step, the riff's rhythm back in the band's
  hands: muted 16ths on G2 with accents in fifths on CELL, bass on CELL,
  no drums.
- **Bars 5–12:** a kit in half-time (kick on the measure, snare on its
  second bar line), and the mute coming off guitar and bass by
  automation (`GROOVE` to `RIFF`, `BASS_MUTED` to `BASS_OPEN`). The
  notes do not change, also not at the pause of 4:06.
- **Bars 13–20:** open, full time: fifths held on CELL's three hits, G
  Ab G (THRONE's lean, in time), chugs between, the bass doubling.
- **Bar 21 step −0.5 (4:18, placed):** the cut: Db sliding into G on the
  wall and the bass, wet, with one kick, half a step before the downbeat
  the riff was reaching. Riff and kit do not come back.
- **Bars 23–31:** the bass alone on CELL on G2, entering under the dying
  chord; a soft kick on each measure from bar 25; one rim at bar 30.

**Measured** (second take).

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 3:58–4:29 | 7 | −20.4 (ladder −20) | −27.3 (ladder −26.5) | 14.1 |

Against `dragged`'s march (energy 6: −22.4 and −28.0) it is 2.0 dB up
and 0.7 up in the speech band. Peak −6.3 (bar 17). Per bar
(`tools/win.py`), level and speech band: bars 1–4 −23 and −29.5; bars
6–12 −22.9 rising to −19.1 with the speech band at −25.1 to −26.4; bars
13–20 −17.2 to −18.7 and −25.5 to −26.5; the cut −16.6 and −26.5; bars
25–31 −27 to −28 and −30.4 to −31.3. Across the boundary: `dragged`'s
last bars −27.2 and −31.4, then −23.0.

What the takes showed:

- Take 1 (filter 67 → 69, hits 2.5 steps, the mute 30 % off by bar 9,
  the bass after the cut at `volume` 92, the chord dying to filter 50 and
  `volume` 62): row −21.1, speech band −28.7, which is *under* the
  march's; bar 24 −32.0; bars 25–31 −30 to −31; peak −5.1 in bar 17
  (the octave on a hit at velocity 108).
- **The speech band does not rise when the riff opens.** From bar 6 to
  bar 20 it stays within 1.4 dB (−25.1 to −26.5) while the level rises
  5 dB: what the opening adds is below 300 Hz (bass and kick) and the
  snare. By design that is the concept's point (energy is what is played,
  not the level behind the voice), but it means the mute coming off is
  measured mostly as weight, and I cannot say it is heard as opening.
- The preview's 12 "clicks" are kick and snare onsets.

**Changed in the plan files, and why.** `arrangement.md`, `surge`: the
"As composed" list. What matters to others: track 3 uses the whole `RIFF`
state (not "short of its full filter": the speech band needed it); the
bass returns at bar 23 under the chord, not at bar 25; the cut has the
delay on it; one rim at bar 30.

**What I am unsure of.**

- **Whether eight bars of the full `RIFF` sound here spends what `mouse`
  is saving.** By the concept it may (nine bars are allowed, in G, two
  pitches, no hats, no lead), but it is the same sound at nearly the same
  level (−17.5 against the ladder's −17).
- **The row's speech band is 0.8 dB under the ladder's 7** and its level
  0.4 under. Inside the tolerances; if a listener finds the passage tame,
  the room is in the muted bars 1–4 (−29.5 in the speech band), not in
  the open ones.
- **The slide at the cut is not verified.** Nothing in the measurements
  shows whether the Db was bent; it is the same bend `flood` uses.
- **The delay on the cut** (send 30): its echoes fall every bar and a
  half across the bass's return in bars 23–26. By design they are the
  Queen's residue; they may instead blur the bass's first measure.
- **Bars 25–31 are one pitch on one track** with a kick: seven seconds.
  They measure as heard (16 to 17 dB under the voice), and the concept
  refuses a bar with no pitched note in the middle register, which G2
  with its harmonics only just is. `verdict` should bring the guitar in
  on its first step.
- Bar 28 (no pickup) measured 3 dB under its neighbours, more than a
  missing pickup should cost; one bar.
- The kit's snare under speech at velocities 90 to 104 for sixteen bars:
  the first snare since `flood` at this weight.

**For the listener: `previews/surge.mix.wav`** (it starts two seconds
before 3:58), and `previews/into-surge.mix.wav` for the join.

- **3:58**: does the riff start on the word, and is it heard as the
  band's rhythm coming back after the march?
- 4:02–4:10: does the guitar open up, or only get heavier?
- **4:10–4:18**: the open riff under speech: are the words covered?
- **4:18**: does the Queen's chord cut the riff off, and is its being
  early heard as a blow or as a mistake?
- 4:20–4:29: is the bass alone still music?

**What `verdict` should know.** `continuity.md` has the state. In short:
track 2 is playing G2 on CELL in `LEFT` until half a step before the
boundary and can go on; track 1 is the soft kit (kick 72, rim 58 were
played); track 3 is in `MUTED`, silent, ready; track 4 is `SWISH_STATE`;
nothing rings over and nothing is moving. Bar 31 was the first bar of a
measure, so `verdict` starts its own grid.

## 2026-12-19: section 8, `verdict`

"Measured" is from recordings of this stage; nobody has listened to it.
`state.json` has no feedback from the listener, so nothing here answers
any.

**What this stage did.** Wrote `sections/08_verdict.py` and the `verdict`
entry of `continuity.md`; added "As composed" to `verdict` in
`arrangement.md`. Two previews of the section. The build has no PROBLEM
lines.

By design:

- **Bars 1–33 (4:29):** SWISH arriving on the step (from the left and
  far, to the centre and dry). The muted guitar of `whisper`, walking:
  8ths on one string following the G round, a root a measure, the pickup
  already on the next root. Soft kick and rim; the bass plucks a note a
  measure. The Queen's lean on the growling bass twice (bars 7–12,
  15–20), her Ab over the band's G; the first one's last note swells in
  the pause at 4:39. Two short SWISHes at 4:51. The second round stops
  on its Db for five bars; bar 33 is cut after step 4.
- **Bars 34–41 (5:02):** VERDICT: Db two bars, G two bars, guitar and
  bass in octaves, driven, dry, nothing else. The G rings, most of its
  drive goes out, and a heartbeat comes back under it.
- **Bars 42–61 (5:10):** the `kneeling` groove with a root a bar, taken
  apart: snare and accents (bar 50), the guitar (54), the kick (55, where
  the bass plays the heart's rhythm), then the clean guitar's G3 and Ab4
  over a held G2, and TEARS in C# (E5 5:25, D5, C#5), the last Ab4
  sounding under the C#5 as its fifth.
- **Bars 62–64 (5:30):** the C#5 alone, fading, held six steps into
  `hull`. The music does not stop with the recording's silence.

**Measured** (second take).

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 4:29–5:10 | 4 | −26.4 (ladder −27) | −29.1 (ladder −30) | 15.0 |
| 5:10–5:30 | 5 to 2 | −24.9 | −29.6 | 16.0 |

Peak −8.2. No clicks listed; the one "problem" line is the 16 dB drop at
5:30, which is the cue. By passage (`tools/win.py`; level and speech
band): bars 1–33 −27.2 and −29.3; VERDICT −23.6 / −27.2 (Db) and −22.8 /
−27.2 (G); the ringing G −22.6 / −28.9, then −26.4 / −33.9; the groove
−23.0 / −28.9; bars 50–53 −25.9 / −29.5; bars 54 and 55 −26.8 / −30.4
and −28.1 / −31.4; bars 56–61 −27.4 / −30.4; bars 62–64 −39.5, −43.8,
−46.7. The SWISHes measure in the air band (bars 1–3 rising −38, −33,
−30; bars 23–26 −33 to −39) and hardly at all in left-minus-right (at
most 1.1 dB).

What the takes showed:

- Take 1: the row 4:29–5:10 was −24.9, too loud for a 4, because of
  VERDICT (−21.6 and −20.7, the bass at `volume` 70). And **the ringing G
  got louder as its drive went out** (−19.6, speech band falling to −32):
  the drive had been holding the low G2 down. Now the drive stops at 30,
  the level is taken down under it and the G2 is struck softer than the
  G3.
- Take 1: bar 55 with one bass pluck measured −32.4 / −35.6. It now has
  two, on the heart's steps.
- Take 1: **the C#5 alone was 5 dB heavier on the right** at `pan` 64
  (E5 and D5 were within 1.3 dB of centre). With `pan` 50 it is within
  1.8. I take this to be the reverb's own pattern at that pitch; it is
  one measurement of each.
- Db4 on the muted guitar is about 1.5 dB further into the speech band
  than G3 at the same velocity.

**Changed in the plan files, and why.** `arrangement.md`, `verdict`: the
"As composed" list. What matters to others: the last picked note is in
bar 61 (under the C#5), not bar 60; the C#5 rings six steps into `hull`
at `pan` 50 and `volume` 40; `reverb_decay` is left at 112; track 2 is
left in `LINE` and track 3 in `CLEAN` with reverb send 84.

**What I am unsure of.**

- **Whether VERDICT reads as the event of the section.** It is 3 to 4 dB
  above the bars before it and no brighter in the speech band than the
  stuck Db that precedes it (−27.2 against −27.3 in that bar's first
  half); what sets it apart is by design only: sustained against muted,
  drive, the low octaves, nothing else playing, and three steps of air
  before it. It could not be louder without taking the row out of its
  energy.
- **Bars 40–41**: the cleaned G with a heartbeat measures −33.9 in the
  speech band, two seconds near the far edge of "heard".
- **The two short SWISHes** have a slow attack (the state's 88) on notes
  of 8 steps. They measure in the air band, about 4 dB under the first
  SWISH; whether they are heard as two passes, or their movement at all,
  is not shown by anything measured.
- **The lean under a walking guitar.** In `whisper` the growl measured
  about 1 dB in the mid band at its nearest; here it is the same sound
  at the same level and I did not isolate it. It may be felt more than
  heard.
- **Bar 33's gap** (three eighths of a second, −34.8) under speech, and
  the half-bar gap before the groove at 5:10: both are needed for state
  changes and both are meant, but a listener may hear a dropout.
- **G3 and Ab4 under E5 and D5** in bars 56–60 were not judged as
  harmony by anything but reading: G–Ab–E, G–Ab–D, then G#–C#.
- The pan correction for one note is fitted to one take.

**For the listener: `previews/verdict.mix.wav`** (it starts two seconds
before 4:29).

- **4:29**: is the dress heard arriving, and does the guitar read as
  pacing (the notes moving) and not as `whisper` again?
- 4:35–4:49: the growl under the guitar: heard, and heard as hers?
- **5:02**: do the two notes land as a sentence passed? Is the pause
  before them a breath or a dropout?
- 5:06–5:10: the ringing note with the heartbeat: still music?
- **5:10–5:25**: is the taking apart heard as a collapse, step by step?
- **5:25–5:33**: the three high notes, and the last one alone in the
  silence: is it there, centred, and not too loud for an empty room?

**What `hull` should know.** `continuity.md` has the state. In short:
the C#5 rings on track 4 until about `hull` bar 2 step 3 (change only
its level before then; its `pan` is 50 and `volume` 40); track 2 is
`LINE` and silent, to be set to the hum; track 3 is `CLEAN` at `volume`
76 with reverb send 84, silent since bar 61; the reverb's decay is 112;
nothing is moving. The voice starts at 5:33 and the hum is not in the
speech band: bring the figure in before bar 3.

## 2026-12-19: section 9, `hull`

"Measured" is from recordings of this stage; nobody has listened to it.
`state.json` has no feedback from the listener, so nothing here answers
any.

**What this stage did.** Wrote `sections/09_hull.py` and the `hull` entry
of `continuity.md`; added "As composed" to `hull` in `arrangement.md`.
Two previews of the section. The build has no PROBLEM lines.

By design:

- **Bar 1 (5:33):** the hum (C#1 with C#2, `DRONE`, one-second attack)
  and one picked C#4 with C#3 under it, on the step, under `verdict`'s
  ringing C#5. The pickup's G#4 at bar 2 step 4.
- **Bars 3–54:** the picked figure in its open shape at half speed (CELL
  over a phrase of 4 bars: steps 0, 12, 20, pickup 28), thirteen phrases
  with the plan's shapes (open, minor, once b7–4–1 from B3). No pickup in
  phrases 4 and 10; C#3 under the first note of phrases 1, 5 and 9. The
  last phrase has no top note and a pickup that leans into `sails`.
- **MASTS** on track 4: C#5 (bar 9), G#5 (bar 21), D#6 (bar 37), each on
  the middle bar line of a phrase, panned 44, 84, 30; **the stub** at bar
  49 on the same step: A#5, short, dry, choked, to the right.
- Slow changes: the hum's level breathes once every 12 bars; the pluck's
  FM depth rises 50 → 64 to bar 38 and falls back; the ring (`amp_decay`
  84) shortens to `CLEAN`'s through the last phrase. No track 1, no
  delay, no drive.

**Measured** (second take).

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 5:33–6:27 | 3 | −27.2 (ladder −28) | −31.0 (ladder −31) | 17.5 |

Peak −14.7. No problems listed. By phrase the speech band lies between
−30.0 and −32.2; single bars between −28.5 (a bar with a mast and a
figure note) and −34.2; the last two bars −33.9 and −33.7. So every
second of the section has something in the middle register, though some
bars only as the ring and the reverb of the note before.

What the takes showed:

- Take 1 (guitar `volume` 80, hum `volume` 58 to 68, masts at 52): the
  row −24.2 with its speech band at −28.2, 3 to 4 dB over the ladder.
  The slow figure with reverb send 100 and `amp_decay` 84 is **not** 3 dB
  weaker than the figure at full speed, as I had assumed from halving the
  notes: the longer ring and the reverb make up most of it.
- `CLEAN` with reverb send 100 does leave a tail (the palette's note said
  almost none at send 30): the bar after a note is 1 to 3 dB under the
  bar of the note in the speech band.
- The hum's breath (`volume` 46 ↔ 56) is hard to find in the numbers:
  below 300 Hz the phrases vary by 2.6 dB, but the C#4 (277 Hz) is in
  that band too.
- The pans on track 4 do not show in left-minus-right (under 1 dB in
  every bar with a mast): at reverb send 112 what is recorded is mostly
  the reverb, which is not panned.

**Changed in the plan files, and why.** `arrangement.md`, `hull`: the "As
composed" list. For others: the figure starts at bar 1; far notes at
bars 9, 21, 37 and the stub at 49; the hum is let go at bar 54 step 5 so
that `sails` can change track 2's state; the last phrase has a pickup.

**What I am unsure of.**

- **Whether a note every second and a half is heard as the figure
  slowed, or as single notes.** It is the plan, the rhythm is exact, and
  it measures like `floor` (−27.4, −30.6), but only a listener can say
  whether this is "a band, quiet" or the kind of sparse the first
  version was rejected for. If it is the second, the cheapest remedy is
  a delay send on track 3: at `delay_time` 95 (12 steps) the echoes of
  the hits at 0, 12, 20 and 28 fall on steps 12, 24, 0 and 8 of the
  phrase, two of them in the gaps. I did not use it because the concept
  keeps the delay for memory.
- **The hum is not heard on small speakers** (C#2 is 69 Hz, and the
  state's second and third harmonics are below 300 Hz). By design it is
  the floor and not the music; on earbuds this section is one guitar and
  a far note now and then.
- **The stub.** A dry A#5 of 190 ms at about the level of a guitar note:
  the bar measures no differently from a bar with a mast. Whether it
  reads as "one broken off" or as a glitch is unheard. Its place under
  the narrator's words "one broken stub" is not known: the outline gives
  the row no inner times.
- **The masts' places in the field** are by design only (see above).
- The b7–4–1 phrase (bars 23–26) puts B3 under the hum's C#: a seventh
  below the pedal's octave, not judged by anything but reading.

**For the listener: `previews/hull.mix.wav`** (it starts two seconds
before 5:33).

- **5:33**: is the entry heard as a floor arriving under the high note,
  and is there a guitar at once?
- 5:35–6:27: is the slow figure heard as the opening's figure, opened
  and slowed, with a rhythm; or as isolated notes? Is the room large?
- 5:41, 5:53, 6:09: three high far notes, each higher. Heard? Too much
  like a doorbell?
- **6:21**: the short dry note. A broken thing, or a mistake?
- 6:23–6:27: the figure without its top note. Does it leave room, or a
  hole?

**What `sails` should know.** `continuity.md` has the state. In short:
its bar 1 is the start of a phrase on the grid that has run since bar 3
of `hull`; the pickup G#4 ends on the boundary; track 3 is `CLEAN` at
`volume` 68 with reverb send 100 (measure the arpeggio before keeping
either); track 2 is `DRONE` (at `volume` 46, `a_level` 66) and silent
from about step 1; track 4 is `FAR`, centred; the reverb's decay is 112.

## 2026-12-19: section 9, `hull`, run again

"Measured" is from this stage's recording; nobody has listened to it.

**Why.** The reviewer found that phrase 6 (bars 23–26) was built as B3 E4
A4 with the pickup E4, where every plan file and the section's own
docstring say B3 F#4 C#5. The source had `("fourths", "B3")`; 1–4–b7 from
B3 is not the b7–4–1 of C#. The plan's shape is the one kept.

**What this stage did.**

- `sections/09_hull.py`: phrase 6 is now `("open", "B3", True, False)`,
  with a comment saying why. Nothing else in the section changed.
- Checked in `song.toml`, track 3: `[2840, 59]`, `[2852, 66]`,
  `[2860, 73]`, `[2868, 66]`: B3, F#4, C#5, pickup F#4.
- Recorded the section again (third take). The build has no PROBLEM
  lines.
- `continuity.md`, "State at the end of `hull`": the statements the
  reviewer named (B and F# in bars 23–26, no A natural, F# heard only as
  the middle of the shape) are now true of what is built; I made the
  last one exact (F#4 at bars 24, 25, 26; F#5 not yet heard) and added
  the 1–4–b7 shape and A natural to "held back". Measured figures
  replaced with this take's.
- `arrangement.md`, `hull`, "As composed": this take's figures, and a
  line that the b7–4–1 is as planned.
- `motifs.md`: the row for `"fourths"` said "from B3: the b7–4–1 of
  `hull`", which is what misled the first attempt. It now says that the
  b7–4–1 is `"open"` on B3.

**Measured** (third take).

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 5:33–6:27 | 3 | −27.2 (ladder −28) | −30.9 (ladder −31) | 17.4 |

Peak −14.4; no problems listed; −47.7 after the last bar. The row moved
by 0.1 dB from the second take. Phrase 6 itself measures −28.7 as a
whole, the quietest full phrase (the others −26.2 to −27.8; the last,
thinning, −28.8).

**What I am unsure of.**

- **Phrase 6 is 1 to 2 dB under its neighbours.** By design nothing
  makes it quieter than the others except a lower root, no C#3 and the
  hum's breath being at its low point in bar 25. I left it: it is the
  one phrase where the harmony steps away, a small dip there is not
  wrong, and it is well inside the row. I could not measure its speech
  band alone (next point), so whether its bars stay within 22 dB of the
  voice is inferred from the row and from the second take, where the
  weakest whole phrase was −32.2 in the speech band (about 18 under).
- **`tools/win.py` could not be run in this session** (the command was
  refused), so the per-phrase speech-band figures in `continuity.md` are
  the second take's and are marked so. The next stage that can run it
  should run `tools/win.py previews/hull.wav 356-359.99`.
- `./digitone.py analyze --group 1` shows the `air` column at −29.8 in
  song bar 361 (`hull` bar 28) where its neighbours are −60; with
  `--group 2`, and in the preview's own table by 4 bars, the same bar is
  at −60. No click is listed in any of them. Nothing is written in that
  bar but the figure's G#4 at step 4. I do not know what it is; I note
  it and did not chase it.
- Everything listed as unsure in the entry above still stands (whether
  the slow figure reads as a figure, the hum on small speakers, the
  stub, the masts' places in the field). To that entry's last point: the
  B3 under the pedal's C# is now joined by a C#5 on top, so the phrase
  is the hum's own pitch class with a fourth and a seventh below it.

**What `sails` should know.** As the entry above. The F#4 the plan's sail
figure builds on is now really there (bars 24–26); F#5, the 1–4–b7 shape
and A natural are all still unheard.

## Harness wishes

- (`hull`, run again) `SHAPES["fourths"]` is 1–4–b7 and the plan's
  "b7–4–1" is three fifths: two names one letter-swap apart for different
  chords. A build line listing each section's pitch classes would have
  shown the A natural at once.

- (`verdict`) `tools/win.py` treats a window ending on a whole bar as
  including that bar (`302.5-303` is a bar and a half). A note for whoever
  uses it: write `302.5-302.99`.

- (`flood`) `--section NAME` stops recording at the section's end, so a
  note or a tail written to ring into the next section is not measured.
  A `--tail N` (bars past the end, with the next section's notes left
  out) would show what is handed over.
- (`flood`) The voice estimate again: with the wall's and the shriek's
  real releases this section is at 8 at eighteen places, and the build
  can only say "up to 8" from the starting releases.

- (`kneeling`, second version) A parameter change needs time before the
  note it is for, and how much varied (0.375 steps failed for the kit's
  switch here and worked in the audition; 0.5 failed for a whole state
  in one take of two). A measured figure for this in the README, and a
  build warning for a change closer than that to a note on its track,
  would save every section from finding it again.
- (`kneeling`, second version) `tools/win.py` on short windows was the
  only way to see that a snare had no noise. A per-hit line in the
  preview (air band in the 100 ms after each note of track 1) would show
  it at once.

- (`credits`, second version) The build could warn when a parameter is
  set on the same step as a note of that track: measured here, the note
  sounds with the old value.

- (second palette) `./compose.py preview --audition` could take a file
  (`--audition experiments/e4.py`) and a length, so that an experiment
  does not have to be copied over `audition.py` and `audition_bars`
  changed and put back.

- (second version) The note the driver hands to the palette stage gives
  the speech-band window as recorded as "about −42 to −26"; by
  `cue_report`'s arithmetic it is −36 to −20. A line in each preview
  giving the window per row as recorded would remove the sum altogether.
- (second version) The energy check compares the full-band level only. A
  row could pass by getting louder below 150 Hz while playing the same
  thing; comparing density or the speech band as well would check what
  the brief asks for.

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

## 2026-12-19: section 10, `sails`

"Measured" is from recordings of this stage; nobody has listened to it.
`state.json` has no feedback from the listener, so nothing here answers
any.

**What this stage did.** Wrote `sections/10_sails.py` and the `sails`
entry of `continuity.md`. Three previews of the section. The build has
no PROBLEM lines (voices: up to 8 of 8 is the piece's figure, from
`flood`; this section is 5 by hand with the real releases — see below).

By design:

- **Bar 1 (6:27), on the step:** the arpeggio starts on C#4, the
  pickup G#4 of `hull` bar 54 leading into it. Track 3 is `CLEAN` as
  `hull` left it (reverb send 100, `a_level` 50), volume raised 68
  to 72 at step −2. Track 2's hum was let go at `hull` bar 54 step 5;
  `LINE` is set at step 3 and the soft line (C#2 on CELL's first and
  third hits) enters at bar 3. Track 1 is `KNOCK` from bar 9, once a
  measure.
- **Shapes by phrase:** open (1–8), 1–4–b7 / open (9–16), **1–5–3
  (17–24, C#4 G#4 E#5)** — the piece's first major third, eight bars —
  1–4–b7 (25–28), open / 1–5–b3 (29–36), open thinning (37–43).
  Brightness is register and motion only: no filter is opened.
- **Track 4:** the sail figure C#5–F#5 at bars 5, 14 and 25; the
  last answered by G#5–D#6 at bar 27, exactly as the F#5 ends.
- **The recession, from bar 30:** `a_level` 50 → 42 (bars 30–40),
  track 2 `volume` 60 → 52, track 1 `volume` 112 → 100; the kick
  stops at bar 37, the fills soften (bars 33–36), then thin to two
  (37–38) and the plain figure (39–43, first two hits only at 43);
  the hum returns at bar 40 (state set bar 39 step 6, after the last
  line note's release; let go bar 43 step 0).

**Measured** (third take).

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 6:27–7:10 | 4 | −27.8 (ladder −27) | −29.9 (ladder −30) | 15.2 |

Against `hull` (energy 3: −27.2 and −30.9) it is 0.6 dB up and
1.0 up in the speech band — one step, as planned, from what is
played (the arpeggio's motion) rather than from level. Peak −14.0.
No clicks listed. The preview's only "problem" is in `hull`'s
preceding bars (386 silent, then the step up at 387); `sails` bar 1
is −28.5.

What the takes showed:

- Take 1 (guitar `volume` 68, as `hull` left it, returning hum at
  `DRONE`'s 64): row −28.4, speech −30.8 — under the ladder's 4
  and under `hull`'s energy 3. Volume 68 → 72 and the returning hum
  at 50: −27.8 and −29.9, and the hum's return no longer swells
  above the bars before it (take 2: low band 5.7–9.0 in bars
  427–430 against −10 to −14 before; the row itself is flat).
- Take 3 changed only two timings (see below) and measured
  identically: −27.8, −29.9, 15.2 under.

**Changed in the composition, and why.** Two timing faults found on
re-check, both inaudible in the third take:

- The answer's pan change was set four steps before bar 27, under
  the held F#5. There is no silent step between the two figures,
  so the answer keeps the third sail's pan (48).
- The hum's state was set at bar 39 step 0, before the last line
  note (bar 38 step 10, length 3) had even ended. The last hit is
  now one step long and the state is set at bar 39 step 6: after
  its release, two steps before the hum is struck.

**What I am unsure of.**

- **Whether the arpeggio reads as the figure running** or as
  decoration over it. By design CELL's hits keep the figure's notes
  and accents and the fills sit at 62; by measurement the row is
  where the ladder says, but the distinction is a listener's.
- **The major third for eight bars.** It is the only E# before
  `brownies` and the brightest colour in the chapter; whether it
  reads as sunlight or as a wrong note against the C# pedal is
  unheard.
- **The sail figure's pans** (48, 72, 48) do not show in
  left-minus-right, as `hull`'s masts did not: at reverb send 112
  what is recorded is mostly the reverb. The figures are there by
  pitch and timing.
- **The kick at velocities 92–96** is the first drum on the ship
  and is meant to be only weight; whether it is heard as a knock
  on small speakers, or not at all, is for a listener.
- **Bars 427–430** (the hum back): the low band rises about 15 dB
  over bars 421–426 while the row stays flat. It is the pedal
  returning; whether it reads as a settling or as a swell back is
  unheard.
- The build's voice estimate says 8 of 8 (the starting releases);
  counted with the real ones (CLEAN release 16, LINE 20, KNOCK 14,
  FAR 70) the busiest moment is 5: arpeggio 2 + bass 1 + the two
  sail notes on a sail measure's step 6. The estimate cannot see
  that, as in every section since `flood`.

**For the listener: `previews/sails.mix.wav`** (it starts two
seconds before 6:27).

- **6:27**: does the picking suddenly run, on the step, and is it
  the same figure as before?
- 6:31, 6:40, 6:51: three rising notes, C#5 to F#5. Heard? And
  **6:53**: the answer a fifth higher?
- 6:43–6:51: the major third for eight bars. Sunlight, or wrong?
- 6:36–7:10: does everything recede from 6:57, and is the kick
  (from 6:35) ever heard as a drum?

**What `list` should know.** `continuity.md` has the state. In
short: `list` bar 1 is the second bar of a measure (43 bars); the
figure and the hum continue, track 3's G#4 and the hum's release
ring into its first half-bar; track 1 is `KNOCK` at `volume` 100,
silent since bar 35; track 4 is `FAR` at `pan` 48. The reverb's
decay is still 112.

## 2026-12-19: section 11, `list`

"Measured" is from recordings of this stage; nobody has listened to it.
`state.json` has no feedback from the listener, so nothing here answers
any.

**What this stage did.** Wrote `sections/11_list.py` and the `list`
entry of `continuity.md`. One preview of the section. The build has
no PROBLEM lines (voices: up to 8 of 8 is the piece's figure, from
`flood`; this section is 5 by hand with the real releases).

By design:

- **Bars 1–27 (7:10, energy 3):** the open figure every measure at
  full speed over the returning hum, continuing `sails`'s measure
  grid (bar 1 is the second bar of a measure: third hit and pickup
  only). Three limps of four bars — bars 2–5, 10–13, 18–21: the
  third hit drops out, the remaining notes sag a quarter-tone
  (bend −0.12) and drift to one side (`pan` 64 → 42, 88, 42),
  restored over the first bar of the correction measure, where two
  thruster puffs (soft `tick`, C5, velocities 52/44) fall on both
  bar lines. The hum does not bend. The plan's limp starts are
  bars 2, 11 and 19; 11 and 19 are second bars of their measures,
  so the limps here start at bars 10 and 18 and stay on the grid.
- **Bars 28–55 (7:37):** whole figure, a soft kick (`KNOCK`, D2,
  volume 102) on every measure, nothing else changing for 28 bars
  except 1–5–b3 in bars 32–35 and 48–51 (one phrase in every
  four) and one MASTS G#5 at bar 50.
- **Bars 56–61:** reverb decay 112 → 48 and the guitar/signal sends
  100/112 → 30; the hum is let go at bar 60 step 0; the last
  measure thins to its first two hits, ring 4.

**Measured** (first take, `previews/list.wav`).

| Row | Energy | Music | Speech band | Under voice |
|---|---:|---:|---:|---:|
| 7:10–7:37 | 3 | −27.1 (ladder −28) | −30.0 (ladder −31) | 16.4 |
| 7:37–8:05 | 3 | −26.7 (ladder −28) | −29.4 (ladder −31) | 15.7 |

Against `sails` (energy 4: −27.8 and −29.9) it is level, not a step
down — the same cluster as `floor` and `hull` (−27.2 to −27.3),
and the speech band is 1.0–1.6 dB over the ladder's 3 but inside
the window and 15–16 dB under the voice. Peak −12.6 dBFS. No
clicks, no problems listed. By four bars, −26.5 to −27.6
throughout; the air band reads −28 to −22 in the puff bars (the
tick's hiss) and −60.3 with the kick in; left-minus-right reaches
±2 dB in the limp bars and stays within ±0.6 in the steady part,
so the pan drifts show.

**What I am unsure of.**

- **Whether the puffs are heard as thruster corrections** or as
  two quiet ticks: `tick` at volume 58 was never recorded alone at
  this level, and by measurement it lives only above 5 kHz. The
  figure carries the row either way.
- **Whether the sag and drift are heard as a list** or only as a
  missing note: the bend is a quarter-tone over a bar and the pan
  moves 22 steps; the measurements show the pan in left-minus-
  right but nothing shows the bend.
- **The limp starts at 10 and 18, not the plan's 11 and 19.** The
  one bar earlier is the price of keeping the limps on measures;
  a listener may notice the second limp arriving a second early.
- **The level against `sails`.** Energy falls one step and the
  level does not; what changes is what is played (puffs, then a
  plain kick, no arpeggio fills, no sail figures). If the step
  should be heard as quieter, the guitar's `volume` (72) is the
  place, not the hum.
- One take only. Two takes of one score have differed by up to
  1.7 dB in the speech band before; both rows have 5 dB of room
  on the far side of the window.

**For the listener: `previews/list.mix.wav`** (it starts two
seconds before 7:10).

- 7:10–7:37: does the figure go lame three times (a note missing,
  the notes sagging and wandering to one side) and get corrected
  late with two puffs? Is the hum heard as the floor it lists
  against?
- **7:37**: does the kick entering on every measure read as the
  ship steadying — the first plainly regular thing on board?
- 7:41–7:44 and 7:57–8:00: the minor shape twice. 7:59: one
  high note, G#5, the last look from outside. 8:05–8:11: does
  the room shrink as the ship moves inside?

**What `winches` should know.** `continuity.md` has the state. In
short: track 1 is `KNOCK` at `volume` 102, silent in bar 61 (to
become `tick`); track 2 is `DRONE` at `volume` 46, let go at bar
60 step 0 (to become `line`); track 3 is `CLEAN` with reverb send
30 but still `amp_decay` 70 (to be set dry and short); track 4 is
`FAR` at `pan` 80, reverb send 30. The reverb decay is 48, held;
nothing is moving. `winches` bar 1 is the first bar of a measure
on this grid, if the grid is kept.
