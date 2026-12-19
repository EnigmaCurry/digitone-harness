# What a Weak Witch Can Do: concept

A score for four FM tracks under the narration of *Starwitch*, chapter 1
("Lonely"), 20:13. Heavy metal from FM synthesis: a band of four tracks
that plays behind a narrator from the first second to the last.

This is the second version of the concept (2026-12-19). The first kept
Amelia's music nearly inaudible for seventeen minutes: drones, a 49 Hz
heartbeat, a tick. A person listened to the first two sections mixed under
the voice and heard "a very low note in the background, repeating every so
often, not music". Measured, those sections were 30 to 40 dB under the
voice in the band where music is heard. **The idea that quiet means absent
is gone.** What stays: the title, the tempo, the 24 sections, the motifs
and their names, the four sounds. "Measured" below means taken from a
recording; everything else is by design.

## The score's point of view

The words tell the chapter from inside Amelia's shame: she is the weak one,
the one thrown back. The score does not believe that. It hears the Queen's
power the way the text describes it once, in passing: **wasteful**. And it
hears Amelia's the way the text describes her sail spell: **weak but
efficient**.

**The band is Amelia's.** From the first second there is a band playing in
time: a picked figure on a clean guitar, a bass line that moves, something
striking the bar line. It is small and exact, and it never stops. The
listener learns its rhythm (CELL) in the first twenty seconds and hears it
for seventeen minutes in every key and at every weight.

**The Queen has no band. She is what happens to it.** Her riff (THRONE)
has a cycle of 27 steps and crosses the bar lines; her sound is the same
guitar with the drive forced on and the reverb flooded; her notes (Ab, Db)
bend the band's figure out of shape. In scene 1 the band plays in her key
because it is in her hall, and her music is laid across it. The band keeps
time under her, or is knocked out of it.

- **Waste**: wide, wet, driven, out of time, sliding in pitch, done *to*
  people.
- **Measure**: dry, centred, on the grid, the same figure again.

What the music contributes that the words do not: the listener hears, long
before Amelia says "show the old bat", that the quiet exact figure under
the story is the thing that will hit. At 18:03 nothing about it changes
except that it is complete, in its own key, with the drive on.

**What is withheld is completeness, not sound.** Before 18:03 the listener
hears the riff's rhythm under other notes, its tail, its fourth, its
contour as a chord progression, its head. Never the two measures of MOUSE
one after the other, never in B, never with the mute fully off for more
than nine bars, never with double kick or hats.

## One bar is one second

**120 bpm, written in 2/4: one bar is exactly one second, 8 steps (a step
is a 16th note, 0.125 s).**

- Every time in the outline is a whole second, so every row, cue and
  section start falls exactly on a bar line. Second N of the recording is
  the start of song bar N+1.
- The brass alarm clock at 10:27 ticks once a second, which is once a bar:
  the band's grid named by the story.
- Three gears without a tempo change: **half-time** (kick on one bar line,
  snare on the next: a slow, heavy 60), **full time** (kick on every bar
  line, snare on step 4), **double** (16th-note chugs and, at the peak
  only, double kick: 8 per second).
- The peak row, 18:03 to 18:35, is 32 bars: the riff eight times through.

Terms used in every file of this composition:

- **bar** = the harness's bar = 1 second = 2 beats = 8 steps.
- **measure** = 2 bars = 16 steps = one 4/4 bar at 120. Rhythms are written
  per measure.
- **phrase** = 4 bars = 32 steps = one pass of the riff.

A section sets its own measure grid from its first bar. Where a cue falls
on an odd bar of that grid, the cue wins and the grid restarts there.

Delay: `delay_time = 95`, one echo 1.5 bars (12 steps) later. Feedback 30
to 48, never above 56.

## The voice, and the level ladder

The narrator's speech band (300 Hz to 3.4 kHz) measures −26.1 dBFS, and
between −27.3 and −24.1 in single rows. The music is mixed at −12 dB. In
every row where the voice speaks, the music's speech band must then lie
**6 to 22 dB under the voice**. As recorded (before the −12 dB) that is a
window of 16 dB:

    speech band of the music, as recorded:  voice − 10  to  voice + 6
    for the average row:                    −36 to −20 dBFS
    safe in every row of this recording:    −34 to −21.5 dBFS

(`tools/rows.py` prints the window row by row. The narrowest rows: 19:47,
which needs −34.1 or more, and 18:35, which allows −21.3 at most.)

Seven energies must fit in those 12 safe dB, so **loudness in the speech
band carries almost nothing: about 1 dB a step.** The band is always at
about the same distance behind the narrator. Energy is what it plays.
The level of everything (`music` in the preview table, which is what the
energy check compares) moves more, because bass and kick lie under the
band.

| Energy | Row level, dBFS | Speech band as recorded | Under the voice in the mix | What the band is playing |
|---:|---:|---:|---:|---|
| 1 | below −42 | not checked | | Silence, or one sound dying away. Only at 0:21–0:25, 5:30–5:33 and in the tail |
| 2 | −29 | −31.5 | 17.5 | **The band at its barest.** Track 3 clean: the picked figure, two or three notes a measure. Track 2: a bass line, one note a measure, bright enough to be heard as pitch. A tick or nothing on track 1: the picking is the pulse. Track 4 silent or one far note |
| 3 | −28 | −31 | 17 | **The band, quiet.** The whole figure every measure (or a clean 8th-note arpeggio); the bass moves through a progression; a soft kick or heartbeat once a measure; track 4 states a motif once, far |
| 4 | −27 | −30 | 16 | **A muted groove.** Track 3 muted (`chug`, little or no drive) in 8ths with CELL's accents, or a continuous clean arpeggio; bass on CELL; kick on the measure and a rim, tick or hammer on its second bar line |
| 5 | −24.5 | −29 | 15 | **The groove.** Muted 16th chugs with accents in fifths on CELL, a little drive; bass doubles; half-time kick and snare |
| 6 | −22.5 | −28 | 14 | **The band playing.** Drive up, the mute half off; sustained or accented fifths; kick on every bar line, snare; a second line against it (bass or lead) |
| 7 | −20 | −26.5 | 12.5 | **Driven.** The open riff sound; full kit; bass open under it |
| 8 | −17 | −25 | 11 | **Everything.** `flood`: wall, bass, kit, shriek, the room flooded. `mouse`: the complete riff, then full time, hats and lead, double kick |

Tolerances: the row level within 1.5 dB of the table; the speech band
within 2 dB of it, and never outside −34 to −21.5 for a whole row. Where
the two pull apart, the speech band wins: a row is right when it is heard
and does not cover the words, and its level is right when rows three
energies apart are in the right order by a clear margin.

Where the numbers come from. The top is measured: in the audition the
flood recorded at −17.1 with its speech band at −26.7, the riff at −17.4
with −26.0 and, with hats and lead, −25.2. The bottom was measured in the
second palette (2026-12-19, `instruments.md`, "The quiet band"), with the
states added for it: the clean figure over the G round −28.0 with its
speech band at −31.6; the same with a knock −27.7 and −30.9; the clean
arpeggio −27.7 and −29.8; the muted 8ths with kick and rim −27.0 and
−28.9; the groove −23.1 and −29.5; a held chord with a plucked bass −27.4
and −32.2. The table's rows 2 to 5 were corrected to those figures (row
levels 2: −30 → −29, 3: −28.5 → −28, 5: −25 → −24.5): between energies 2
and 4 the row level moves only 2 dB, and between 2 and 5 the speech band
only 2 to 3. Energies 6 and 7 are still by design. `common.LADDER` has
the row levels and `common.LADDER_SPEECH` the speech band.

How the band gets into the speech band without covering the words:

- **Track 3 carries it.** Fundamentals from about G3 to G5 (196 to 784 Hz),
  or lower notes with drive or FM depth so that their harmonics reach up.
  A fifth on G2+D3 played clean and dark is two sines at 98 and 147 Hz and
  is not in the band at all.
- **The bass is a line, not a floor**, in octave 2 when it moves, with
  enough FM depth to be heard as pitch on small speakers.
- **A figure that repeats.** Under a sentence the band plays something the
  ear learns and then stops following. A new figure enters on a cue, at a
  row's start, not in the middle of a sentence.
- **Lines that ask to be followed** (TEARS, the sail figure, the lead) are
  short, far, and one at a time. The narrator never pauses for more than a
  second between 0:25 and 19:50 (pauses of a second: 0:27.5, 4:06, 4:39,
  7:36.5, 10:26.5, 14:09). The only melody with no voice over it is the
  tail.

## Tonal plan: the floor walks away from the Queen and is still hers

The book gives the ship's pitches (rigging hum C sharp, then D, then C,
then B). The score adds one decision: **the Queen is G.**

| Time | Centre | Why |
|---|---|---|
| 0:00–5:30 | **G** (Phrygian/Locrian: G Ab Bb C Db D) | The Queen's hall. Her interval is the tritone G–Db. |
| 5:33–11:32 | **C#** (C# D E F# G# A B) | The ship's hum. C# = Db: the far end of the Queen's tritone. |
| 11:32–17:55 | **D** (D Eb F G Ab A; F# once) | The hum rises a semitone. D is the fifth of G: the ship is "riding the Queen's wake". At 16:17 the bass drops to G under the D and shows what it was resting on. |
| 17:55–18:03 | D → **C** → **B** | She leaves the wake. |
| 18:03–end | **B** (B C D E F; in the coda G and A below) | Her own floor. B natural is the one note the Queen's G minor cannot contain. In the coda the Queen's G is only the sixth of B. |

Harmony is a pedal and what leans on it: the flattened second, the minor
third, the tritone. It is never functional, but **it moves**: every scene
has a round of roots that the bass walks, one root a measure or a phrase.

- **The G round** (scene 1, 8 measures): **G G Ab G | G G Db G.** Its third
  measure is THRONE's lean (Ab back to G); its last two are VERDICT (Db
  falling to G), heard every time round before anyone says the words.
- **The ship's changes** (C#, over the hum as a pedal): the figure changes
  shape above a bass that stays, see MASTS below.
- **The contour round** (D, `alone`): **G F Eb D**, a phrase each: MOUSE
  without its head, as a chord progression.
- **The riff** (B): B F E | D C B.
- **The coda round** (B): **B G A B**, a phrase each.

Clean figures are open: fifths, stacked fifths, octaves, a tenth. The
tonic gets a major third twice only: E# in `sails`, F# in `brownies`.
Driven chords are root and fifth, or octaves.

## Motifs

All are short enough to survive being slowed, stripped to rhythm, moved
between tracks or played clean. Their code is in `common.py` and
`motifs.md`; this version of the concept changes how often and where they
are heard, not what they are.

### CELL (the measure) and the picked figure

**CELL** is a rhythm: hits at steps **0, 6, 10, 14** of a 16-step measure.
The first three carry pitches; the fourth is a pickup. Step 8, the second
bar line of the measure, is not in CELL: that bar line belongs to track 1
(the snare, the hammer, the tock). CELL is always exactly in time.

**CELL is the band's rhythm from the first bar of the piece.** Its usual
form is **the picked figure**: three clean notes on track 3 at steps 0, 6
and 10, low to high, left to ring a little, and a pickup at 14 on the
middle note. Which three notes it has is the story of the piece
(process C):

| Where | Shape | Notes | Why |
|---|---|---|---|
| Scene 1, G | 1–5–b9, **squeezed** | G3 D4 Ab4 | MASTS with its top note forced down a semitone by the Queen's Ab |
| The ship, C# | 1–5–9, **open** (MASTS) | C#4 G#4 D#5 | Three masts standing |
| The ship, later | 1–5–b3, 1–4–b7, b7–4–1 | C#4 G#4 E5; C#4 F#4 B4; B3 F#4 C#5 | The ship's changes: `hull` uses the first, `sails` adds the fourths |
| D | 1–5–9 | D4 A4 E5 | The same, a semitone up |
| `brownies` | 1–5–3 | D4 A4 F#5 | The only warmth |
| `book` | 1–5 and a gap | B3 F#4 | The third note is left for TEARS |

The same rhythm as muted chugs with accents (energies 4 and 5) and as
driven fifths (6 and up) is the riff. A listener who knows the figure
knows the riff's rhythm.

### MOUSE (Amelia's theme, the riff)

Six notes on CELL, two measures long (one phrase, 32 steps):

    measure 1:  step 0: 1    step 6: b5   step 10: 4    step 14: pickup on 1
    measure 2:  step 0: b3   step 6: b2   step 10: 1    step 14: pickup on 1

In B: **B ↗ F, E | D, C, B.** Head = VERDICT inverted (rising tritone).
Middle = the ship's fourth. Tail = TEARS. As a riff the gaps between the
hits are filled with muted 16th chugs on the tonic.

Before 18:03: measure 2 alone (it is TEARS on CELL), the fourth alone,
the contour 4–b3–b2–1 as a progression, the head 1–b5 in the bass, measure
1 alone and loud in D. **Measure 1 followed by measure 2 is heard for the
first time at 18:03.**

### THRONE (the Queen's riff)

G1 long, Ab1, G1, then Db2 sliding down (pitch bend) into G1. It has **no
metre**: its cycle is 27 steps (9 + 5 + 6 + 3.5 + 3.5, entries on
fractional steps), so against the band's 16-step measures it never lands
in the same place twice. Driven, wide, in the reverb. It is always played
*across* a band that is keeping time: that is how its lack of metre is
heard.

Returns: complete in `flood` (about six cycles, the second wave with the
top filtered down); as its lean (G, Ab, G) out of time on a growling bass
in `whisper` and `verdict`; as a far sting in `monolith`; on the bass
against her groove in `cat`; gone after 16:47.

Its pitches, regularised, are the G round the band plays in her hall. The
riff itself is never in time.

### VERDICT ("too weak")

THRONE's last two notes alone: **Db falling to G**, a measure each.

- From 0:13: the last two measures of the G round, in the bass, every time
  round. Unnamed.
- 5:02 (`verdict`): bass and track 3 in octaves, driven, dry, alone. Named.
- 16:59 (`cat`): the G round comes back and its Db falls on the words;
  track 4 answers two octaves up through the delay. Remembered.
- 17:24 (`ignite`): **inverted**, D rising to Ab, driven, in time: the head
  of her theme.
- 18:03 (`mouse`): B rising to F.

### TEARS (grief)

Three notes falling onto the tonic: **b3–b2–1**. One note every two bars,
track 4, clean, octave 5, far back in the reverb. Under it the band thins
to make room (the figure drops to its first hit) and does not stop.

- 2:28 and 3:00: Bb5–Ab5–G5.
- 5:25: **E–D–C#**. The last note is held alone through the silence at
  5:30, and at 5:33 the ship enters under it on the same pitch.
- 12:31 (`grit`, the sisters): F–Eb–D, with the delay.
- 17:55–18:03: the rigging itself falls D–C–B: TEARS in the bass and the
  chug, one note per 4 bars.
- 18:03 onward: D–C–B is the cadence of the riff.
- 19:39: D5–C5–B4, clean, slow, as at 2:28.

### MASTS (the ship) and the sail figure

Three notes in stacked fifths, **1–5–9**: the picked figure's open shape
(above), and on track 4 the same three as single far notes an octave
higher, one at a time. There is always a gap where a fourth would be. The
**sail figure** is a rising fourth from the tonic, **1 up to 4** (C#5 →
F#5), heard first in `sails`; that fourth degree is the middle note of the
theme.

### SWISH (the Queen's dress)

A band of filtered FM noise on track 4, above the speech band, swelling and
moving across the stereo field for 2 to 3 bars. 3:13 (leaving), 4:29
(arriving), 4:51 (pacing, twice), 16:47 (remembered, in the delay). It is
above the band where music is heard, so it is never the only thing
sounding in a row.

## The long processes

**A. The bar line (track 1).** Something strikes it in every scene, and
what strikes it changes: a soft kick as a heartbeat (`kneeling`, `floor`)
→ the kit in half-time, hammered across by THRONE (`flood`) → armoured
feet (`dragged`) → Iris's kit (`surge`) → thruster puffs (`list`) → winch
clicks in CELL (`winches`) → the brass clock, the plainest form (`clock`)
→ the hammer as a backbeat (`grit`) → kick and snare in half-time
(`alone`, `wake`) → full time (`cat`, `ignite`) → hats, then double kick
(`mouse`) → a tick (`orbit`) → nothing (`book`). It is absent, with the
picking as the only pulse, when the ship is seen from outside, in
`brownies` and in the two thinnest rows (3:13, 19:29).

**B. The floor (track 2).** G → C# → D → (G shown beneath it) → C → B. The
track is either a **hum** (the rigging: a held pedal, in the ship scenes
when the harmony is still) or a **bass line** that walks a round. Each
change between the two is an event.

**C. The figure becomes the riff.** The rhythm from 0:00 (the picked
figure, squeezed) → the tail (TEARS, `floor`) → the open shape (`hull`) →
the fourth (`sails`) → the rhythm as clicks (`winches`) → the rhythm muted
on one pitch (`grit`) → the contour as a progression (`alone`) → the head
in the bass (`wake`) → the head alone, loud, cut off (`ignite`) → all of
it (`mouse`) → its first measure only (`orbit`) → its tail, and the theme
alone one note short (`book`).

**D. Drive changes hands (track 3).** Drive and FM depth are the Queen's
in scene 1: the wall, the marching fifths. From 5:33 to 11:49 track 3 is
clean (one sting excepted). On Amelia's side the muted guitar comes first
without drive (`grit`), then with a little (`alone` 13:51, `wake`), then
with the mute half off (`cat`), the head at full drive for nine bars
(`ignite`), and the open riff (`mouse`). After 18:44 the drive is out for
good.

**E. Space.** Scene 1 is wet and wide when the Queen acts and dry when the
band is alone with Amelia. Space (5:33–8:11) is the largest reverb in the
piece. Inside the witch pit the reverb shrinks; by `clock` everything is
dry. Memory is delay: the sisters, the stench, the verdict's echo. **The
second peak is dry and centred**: tighter, not wider, than the first.

## The two peaks

| | `flood` 0:58–1:54 | `mouse` 18:03–18:44 |
|---|---|---|
| Whose | The Queen's, done to the sisters | Amelia's |
| Time | THRONE's 27 steps across a kit in half-time | Everything on the grid; CELL |
| Drums | Half-time, heavy, with extra kicks dragged off the grid by THRONE | Half-time, full time, hats, double kick |
| Pitch | Slides; a shrieking held note bending upward | Fixed pitches; the complete theme |
| Space | Reverb and delay swelling, wide | Dry, centred |
| Spectrum | Low mass plus a band of air; then the top closes | Brightens stage by stage |
| Key | G | B |

Both are energy 8 and should measure about the same (−17, speech band
−25). The second is the more important. It is earned by what is withheld
(the complete theme, its key, the open drive for more than nine bars,
hats, double kick, the lead on the theme) and by seventeen minutes in
which the listener has heard its rhythm every measure.

## Where the music does nothing

Only where the outline is silent:

- **0:21–0:25.** The band stops with the narrator at 0:21. Its last chord
  dies in the reverb. The hit at 0:25 comes out of that.
- **5:30–5:33.** The opposite choice: the music is the only thing left.
  One held C#5, far back, alone.
- **20:07–20:13.** The end. The theme's last note is not played.

Everywhere else the band thins and never stops. The thinnest places, each
a different thinness: 3:13–3:23 (one clean guitar after the SWISH);
10:49–11:32 (held chords and a plucked bass, the clock running down);
19:47–19:50 (the figure's two notes, alone under the last line).

## Beginning and end

The piece begins in G with the figure squeezed: G, D and an Ab where the
ninth should be, over a bass that ends every round on the two notes of a
verdict not yet spoken. It ends in B with the figure open and unfinished,
the same two notes turned upward and answered by three more, and the sixth
withheld. The first chord is the Queen's hall; the last sound is Amelia's
theme stopping one note short, because the conflict is "at least two days
away".

## The four tracks

Roles follow the mix template. Each track has **one patch** and changes
role by automation: a role is a named state in `common.py`, set while the
track is silent. The states marked *new* were added in the second
palette and are in `common.py` as `KNOCK` (the soft kick), `LINE`,
`CLEAN`, `MUTED` (the chug without drive), `GROOVE` (the chug with a
little drive, its filter raised into the band) and `PAD_MID` (the pad in
the middle register); the listener approved the earlier sounds, which
are unchanged.

| Track | States | Notes |
|---|---|---|
| 1 Pulse | `soft kick` (also played as a heartbeat, steps 0 and 3: must be heard as a knock, not only a 49 Hz sine), `tick` (winch, clock, hammer), `clank`, `impact`, `kit` (kick, snare, hats; the snare at low velocity is the *rim* of energy 4) | Mono, centre. No reverb on the tick. |
| 2 Floor | `hum` (the present `drone`: a held pedal), *new* `line` (a plucked or held bass with enough FM depth to be heard as pitch above 300 Hz, for the rounds), `bass muted`, `bass open`, `verdict` (long, driven: also the Queen's growl in `whisper`) | Octave 2 when it is a line; octave 1 under the riffs. |
| 3 Guitar | *new* `clean` (picked: fast attack, a decay that lets a note ring 4 to 6 steps, short release, no drive, some FM depth for the pluck; fundamentals G3 to G5; a little reverb), `pad` (held chords; in the middle register and with the filter open enough to be in the band), `chug` (palm mute; `filter_freq` raised until it measures in the band), `riff`, `wall` | The band's place in the speech band, and the risk in it. `filter_freq` is the control. Three voices at most. |
| 4 Signal | `far` (TEARS, MASTS, crystals), `swish`, `shriek`, `lead`, `creak` | Pan is free here only. |

Voice budget: the figure 2 (its notes overlap), bass 1, pulse 1, signal 1
to 2; the riff is kit 1 to 2, bass 1, fifths 2 to 3, lead 1. Never plan
above 7. A clean note that rings a second costs a voice for that second:
keep the clean state's release short.

## Things the score refuses

- A bar at energy 2 or more with no pitched note of the band sounding in
  the middle register. A drone, a heartbeat or a tick alone is not music.
- MOUSE's two measures in succession before 18:03, on any track.
- Double kick before 18:27; hats before 18:19.
- THRONE (the riff, on its 27 steps) in time with the bar.
- Reverb on the tick.
- More than one swell-into-a-hit per scene.
- A new figure in the middle of a sentence for no reason: changes fall on
  the outline's rows and cues.
