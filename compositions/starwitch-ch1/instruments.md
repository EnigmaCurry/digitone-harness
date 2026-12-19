# What a Weak Witch Can Do: instruments

Written in the palette stage, 2026-12-19. "Measured" means taken from a
recording of this Digitone; "by design" means intended and not verified.
Nobody has listened to any of it. The values are in `common.py`; this file
says why they are what they are, how far each may be moved, and what was
not tested.

**Second palette, same day.** A person listened to the first audition and
approved the four sounds; then listened to `credits` and `kneeling` under
the narrator and heard "a very low note in the background … not music".
The states of the first palette are unchanged. Added, for the band when it
is quiet: `KNOCK` (track 1), `LINE` (track 2), `CLEAN`, `MUTED`, `GROOVE`
and `PAD_MID` (track 3). They are in the section "The quiet band" below,
which is the part of this file the section stages need most. They are
measured and unheard.

Levels are dBFS as recorded. `speech` is the level in 300 Hz to 3.4 kHz,
measured with the same filter the stage's "under voice" check uses
(`tools/win.py`). Under the voice the music's speech band must be
**between −36 and −20 as recorded** (22 and 6 dB under the voice after
the mix's −12 dB; −34 to −21.5 is safe in every row). The aim per energy
is `common.LADDER_SPEECH`: −31.5 at energy 2 to −25 at energy 8. (The
first palette's "aim for −24" and the note that came with this stage,
"about −42 to −26", are both wrong by the check's own arithmetic:
`under = voice − (band − 12)`.)

**Found in `credits` (same day), measured:**

- **A state set on the step of a note is not in place for that note.**
  The patches started as `HEART`, `DRONE`, `PAD` and the first section set
  `TICK`, `LINE`, `CLEAN` at step 0: the first bass note came out with the
  drone's slow attack and full sustain (14 dB more below 150 Hz than the
  same note two bars later) and the first guitar note 2.5 dB down. The
  audition's bars 1–2 have the same fault, which is most of the "two takes
  differ" figure below. **The patches now start as `TICK`, `LINE`, `CLEAN`
  and `FAR`** (`common.STARTING`); everywhere else, set a state half a
  step or more before the note, as this file already says.
- **`CLEAN` leaves no reverb tail with the effects as they start**, even
  at send 112: a chord G3+D4+Ab4, then −42 in the next bar and −86 in the
  one after. With `reverb_highpass` 0 and `reverb_decay` 110 (from 24 and
  100) the same chord, at velocities 58 to 66, left −36.6, −44.3, −53.4,
  −60.0 in the four bars after it; with decay 120 and velocities 66 to 74,
  −33, −36, −41, −45. The two parameters were not separated.

**Found in `kneeling` (same day), measured:**

- **Half a step is not enough lead for a state; use 1.5.** With
  `KIT`-soft set half a step before the heartbeat of bar 3, the kick came
  out in one take as written and in the next with the impact's level and
  decay (5 dB more below 150 Hz in that bar; nothing else on the track had
  changed). The first chug after `GROOVE` was set half a step before it
  also differed between takes. With every state set 1.5 steps or more
  before its note, two takes of the groove matched to 0.1 dB. Leads
  between 0.5 and 1.5 were not tried. A state is 10 or 11 parameters sent
  at once; two tracks' states were put a quarter step apart. Why the lead
  needed varies is not known.
- **`common.drums` switched kick and snare too late.** At three eighths
  of a step (the helper's lead until now) the snare on step 8 had no
  noise at all (air band −53 at the hit, where a snare has −38) and the
  kick eight steps later had the snare's noise, in three takes running,
  although the messages are the same as in the audition, where the
  snares measured in place. With the switch 1.5 steps before the hit
  every hit had its own sound, including a kick 3 steps after a snare.
  The helper's default lead is now 1.5 steps (`lead=`), never earlier
  than a quarter step after the hit before. Fast patterns (a hat a step
  after a kick) get less than that and should be measured.
- **The hit chord.** `HIT_CHORD` in `sections/02_kneeling.py`: `WALL`'s
  structure at drive 50, `a_level` 72, filter 84, `volume` 64, reverb
  send 70, with the drive ramped out over three bars while `a_level`
  goes to 68 and the filter to 110. G2+D3+G3+D4 at velocities 48, 56, 92,
  84 with `LINE` on G1 at `volume` 48 and an impact at velocity 50: the
  hit bar −23.2 (speech −29.9), the three bars after it −24.8 to −26.2
  (speech −30.2 to −31.5). The same with G2+D3+G3 at even velocities and
  the filter ending at 96: speech −31.6 falling to −36.8.
- **The groove as `kneeling` plays it** (`GROOVE` with filter 68 to 72,
  `BASS_MUTED` at 0.55, kick 72/56, snare 62 to 70 at kit `volume` 100):
  −23.3, speech −29.3, peak −8.2. On Ab2 and with a root a bar it is within
  1 dB of that. The snare alone in the mix: air −39 in the 150 ms round it.
- The recording's bar lines are about 40 ms late against the music (an
  onset on a bar line starts in the last 5% of the bar before). The
  per-bar table shows it as a peak in the bar before a hit.

## The quiet band (second palette)

What the first version lacked. All of it was recorded together, as the
sections will play it, in the first 26 bars of the audition; the "alone"
figures are from `experiments/e4.py` and `e5.py`.

| Bars of the audition | What plays | Level | Speech | Peak | Under voice |
|---|---|---:|---:|---:|---:|
| 1–4 | **Energy 2.** `CLEAN` squeezed figure on CELL, `LINE` on the G round | −28.3 | −33.1 (−31.4 in the take before) | −16.3 | 19.0 |
| 5–8 | The same, with a tock on each measure | −27.9 | −30.8 | −14.2 | 16.7 |
| 9–10 | **Energy 3.** The same, with the heartbeat on `KNOCK` | −27.7 | −30.9 | −14.9 | 16.8 |
| 1–10 | The ten seconds as a whole | −28.0 | −31.6 | −14.2 | 17.5 |
| 11–14 | **Energy 3 to 4.** `CLEAN` 8th-note arpeggio (open, C#), `LINE` on C#2 twice a measure, `KNOCK` on the measure | −27.7 | −29.8 | −14.4 | 15.7 |
| 15–18 | **Energy 4.** `MUTED` 8ths on G3 with CELL's accents, soft kick, rim, `LINE` once a measure | −27.0 | −28.9 | −11.1 | 14.8 |
| 19–22 | **Energy 5.** `GROOVE` 16ths on G2 with fifths on CELL, `BASS_MUTED` on CELL at 0.55 velocity, heartbeat kick, soft snare | −23.1 | −29.5 | −9.2 | 15.4 |
| 23–25 | **Energy 2, held.** `PAD_MID` on C#3+G#3+D#4 with its 1 s attack, `LINE` plucked | −28.5 (−27.4 once it is up) | −33.2 (−32.2) | −17.8 | 19.1 (18.1) |

So from energy 2 to 5 the speech band stays between −33 and −29 and
every passage is 15 to 19 dB under the voice, inside the 6 to 22 that is
asked. What rises with energy is the full level (−28 to −23) and what is
played. `common.LADDER` and `LADDER_SPEECH` are set from this table.

**Two takes of the same score differ.** Bars 1–4 measured −31.4 and −33.1
in the speech band in consecutive takes with nothing changed in them.
Leave 2 dB of margin at the far edge: do not plan a row below −33.

### Track 3, `CLEAN`: the picked guitar

`a_decay` 50 and `a_end` 20 (operator A falls after the attack: a pluck
that is bright for a moment and then nearly a sine), `a_level` 50, no
drive, filter fully open, amp decay 70 with no sustain (a note of 5 steps
rings through its length and is quiet by the end), release 16, `volume`
72, reverb send 30. `a_decay` and `a_end` are now keys of every track 3
state (`STEADY`, 100 and 100, in the four approved ones, which is what
the patch had).

Measured alone (at `volume` 80, figure with pickup, every measure):
squeezed figure G3 D4 Ab4 −27.3, speech −30.1, peak −17.8; open figure
C#4 G#4 D#5 −27.3, speech **−28.4** (higher notes are further into the
band: the ship's figures are about 2 dB hotter in the speech band than
scene 1's at the same `volume`). At `volume` 72 both are about 2 dB
lower. `a_level` 72 instead of 50 changed the level by less than 1 dB
and added a little air (−58 from −65): there is room to brighten the
pluck.

- **`volume` is the level control**, about 0.23 dB a unit near 72 (the
  square law). Velocity is the other: `figure(velocity=0.8)`.
- **It leaves almost no reverb tail.** One chord G3+D4, 6 steps: the bar
  it sounds in −28.6 (speech −33.7), the next bar **−74.8**. For the
  chord that must die into the silence at 0:21, and for `hull`, raise
  `reverb_send` first (90 to 110; `FAR` at 112 was 13 dB down two bars
  after its last note). Not recorded on this state.
- **Voices.** A figure's notes overlap in twos (two voices); the arpeggio
  with length 1.6 is one to two. The build counted 5 for the first ten
  bars with bass and tick.
- **Changing to and from it** needs the track silent for half a step,
  like every state. A `CLEAN` note of 5 steps is silent a step after it
  ends.

### Track 3, `MUTED`: the palm mute without drive

`CHUG`'s envelope (decay 40, no sustain) with drive 0, `filter_freq` 90,
`volume` 120. For `whisper`, `grit`, `orbit`, `ignite` bars 1–12:
`common.muted(pitch)`, 8ths on one string with accents on CELL.

Measured alone: at filter 66 and `volume` 110 it was not in the band (G3
−34.7, speech −39.5; D3 −33.1, speech −37.9); at filter 80, with kick,
rim and bass, −29.6 and speech −32.3; at filter 72 on D3 alone −31.6 and
speech −35.1. As it stands (filter 90, `volume` 120) with kick, rim and
bass: −27.0, speech −28.9. `volume` is near its top: to go down use
`volume` or velocity, to go up there is only the filter (not tested above
90).

### Track 3, `GROOVE`: the chug in the band

`CHUG` with `filter_freq` 70 (from 56). `CHUG` itself is unchanged, and
is still what turns into `RIFF` in the approved audition.
`common.muted(pitch, sixteenths=True, fifths=True, length=2)`. `length`
is the ring of the accent's fifth; the root is struck again on the next
16th, so the helper never holds it longer than one step.

Measured alone, the riff head on G2 with fifths: `CHUG` at filter 62
−27.1, speech −34.5, peak −12.3; filter 66 with drive 30: −28.5, speech
−34.4. At filter 70 and drive 60, in the groove with bass and kit: speech
−29.0 to −29.5. **The groove's level is the bass and the kick, not the
guitar**: with `BASS_MUTED` and the kick at full velocity the four bars
were −21.6 with a peak of **−7.2**, as loud as the peaks; with the bass
at 0.55 velocity and kicks at 72 and 56, −23.1 and a peak of −9.2, with
the speech band unchanged. Keep the bass and kick down in every groove
before 18:03.

### Track 3, `PAD_MID`: held chords in the middle register

`PAD` with `a_level` 70, `filter_freq` 90, `volume` 54. For `inventory`.
C#3+G#3+D#4 (`stack("C#3")`), velocity 90, with a plucked `LINE` under
it: −27.4, speech −32.2 once the attack is over. Earlier settings on the
same chord: `PAD` with filter 70, `volume` 72: −24.2, speech −30.8;
filter 85: −22.9, speech −28.8 (low-heavy: 6 dB between level and
speech band); `a_level` 55, filter 90, `volume` 54: −27.0, speech −32.6.
The chord is 5 dB louder as a whole than in the speech band because
C#3 and G#3 are under 300 Hz; for more band and less weight, voice it an
octave higher (not tested).

### Track 2, `LINE`: a bass heard as pitch

Attack 0, decay 100, sustain 60, release 20, **`a_level` 80, drive 35**,
`volume` 60. Octave 2 (G2 to Db3 measured). A note held for a measure
falls to a sustain; a note of 4 steps is a pluck.

Measured alone at `volume` 90, a note held 14 steps:

| Setting | G2: level | speech | Db3: level | speech |
|---|---:|---:|---:|---:|
| `a_level` 70, drive 20 | −26.4 | −35.8 | −26.4 | −33.7 |
| `a_level` 80, drive 35 | −27.3 | −30.7 | −27.3 | −29.0 |

The brighter one is the state: its speech band is only 2 to 3 dB under
its level, where the darker one's was 9. At `volume` 60 that is about −33
as a whole and −36 in the band on G2, which sits under the picked figure
without owning the row. Lower notes will have less in the band (not
measured below G2); for B1 and C#2 expect 2 to 3 dB less.

### Track 1, `KNOCK`: a soft kick that is heard

`SOFT_KICK` with `a_level` 80 and `volume` 112; played on D2 (the
heartbeat is `heartbeat("D2")`). The plan's "soft kick" is this state.

| Sound | Level | Low | Speech |
|---|---:|---:|---:|
| `SOFT_KICK` on D2, once a bar (as it was: never recorded before) | −32.7 | −33.0 | −45.1 |
| `KNOCK` on D2, once a bar | −35.6 | −38.2 | −38.9 |
| The same settings on G2 with less pitch drop (`lfo1_depth` 70) | −36.9 | −41.4 | −38.7 |
| `KIT` snare at velocity 40, once a bar (too soft for a rim) | −41.5 | −50.0 | −46.2 |
| Hammer: `TICK` on D4, velocity 110 | −43.4 | | −50.4 |
| Clock: `TICK` on C5, velocity 100 | −44.1 | | −55.1 |

`KNOCK` has 6 dB more in the speech band than the thud and 5 dB less
below it: by design it reads as a knock on small speakers and still has
a body. Under the picked figure at −31 it is 8 dB down in the band: a
pulse, not a drum. The rim is the snare at velocity 64 to 70 with the
kit at `volume` 100 and drive 20 (`c.KIT | dict(volume=100, drive=20)`,
as in the audition's bars 15–22); the ticks have almost nothing in the
speech band and are heard, if at all, above 5 kHz. **A tick alone does
not keep time for a listener on a small speaker; the picking does.**

---

*Everything below is the first palette, unchanged except where a line
says otherwise.*

## How the tracks work

One patch per track for the whole piece. A role is a **state**: a dict of
the parameters that differ, all states of a track having the same keys.

- `common.state(sec, track, STATE, at)` jumps to a state. Do it while the
  track is silent, half a step before the next note. Measured: every state
  in the audition was set this way and each sounded as it did when it was
  the starting sound.
- `common.morph(sec, track, STATE, start, end)` crosses to a state on
  straight lines (the mute coming off, the drive going out).
- Effects work the same way with track `"fx"`.

Never change a state under a ringing note of another kind: the tail takes
the new sound (a far note's release would turn to noise if the track became
`SWISH_STATE` under it). Leave the release time first: `amp_release` / 125
seconds, roughly.

**The build's voice count undercounts.** It reads each track's *starting*
release, and `common.setup` gives it short ones (14, 14, 12, 16) so that
the chugs and lead of `mouse` are not counted as ringing for half a second
each. The real releases are set by automation at step 0. In the long
states add a voice yourself for every note, for about half a second after
it ends: drone (release 64), verdict bass (50), pad (56), wall (60), far
(70), swish (66), shriek (50), impact (60).

## Level

Measured in the final audition: whole-file peak −5.8 dBFS, no flat-topped
samples. All "clicks" the analyzer lists are onsets of ticks, clanks,
impacts, snares and hats.

| Passage | Level | Speech | Peak | Under voice |
|---|---:|---:|---:|---:|
| The flood: THRONE twice, wall, bass, impacts, shriek, wet (bars 37–43) | −17.1 | −26.7 | −5.8 | 12.6 |
| MOUSE: kick, snare, bass, open riff (bars 50–53) | −17.4 | −26.0 | −6.6 | 11.9 |
| MOUSE with hats and the lead doubling (bars 54–57) | −17.2 | −25.2 | −6.6 | 11.1 |
| Heartbeat alone, once a bar | −31.3 | −55.7 | −20.2 | 41.6 |
| Clock tick and tock alone | −41.7 | −52.0 | −21.8 | 37.9 |
| Drone G1, velocity 90, with its 1 s attack | −29.4 | −54.8 | −22.3 | 40.7 |
| TEARS over a drone at velocity 60 | −31.6 | −39.7 | −23.1 | 25.6 |

So the two peaks sit at the ladder's 8 (−17) with 11 to 12 dB under the
voice where 6 is needed, and the quiet states are far inside the limit.

**The ladder** (`concept.md`, `common.LADDER` and `LADDER_SPEECH`) is now,
by row level and speech band: 2 −29 / −31.5, 3 −28 / −31, 4 −27 / −30,
5 −24.5 / −29, 6 −22.5 / −28, 7 −20 / −26.5, 8 −17 / −25. Energies 2 to
5 and 8 are measured (the table in "The quiet band" and the one above);
6 and 7 are placed between. Reaching each step: velocity gives
14 dB (20 against 100), and `volume` roughly follows the square of its
value (Slack Water's finding; here cutting the riff's three loud tracks
from 127, 116 and 114 to 116, 104 and 102 lowered the same bars from −15.5
to −17.4, which fits).

There is headroom in the controls, unlike Slack Water: the loud states sit
at volumes 88 to 116. **Do not raise them**: an earlier take 2 to 3 dB
hotter peaked at −3.5 dBFS in the riff with double kick.

## Track 1: PULSE

**Role.** The second, in every form: heartbeat, impacts, armoured feet,
winch clicks, clock, hammer, soft kick, and the kit of `mouse`. Mono,
centre. One voice; two for a moment in the double kick and under an impact.

**Sound.** Algorithm value 1. Output X: the carrier with operator A at the
same pitch on it, A's envelope falling to nothing in about 0.2 s (a knock
at the front). Output Y: the B pair, an FM pair of its own; with `b_level`
127 its partials measured at 2, 10, 12, 18 and 26 times the played pitch
(C5: 5.2, 6.3, 9.4, 13.6 kHz), and `feedback` turns them into noise. `mix`
crossfades X (0) and Y (127). LFO 1 is a one-shot pitch drop: `lfo1_depth`
64 is none, 76 starts two octaves up, 88 four.

| State | Play | What it is | Measured |
|---|---|---|---|
| `HEART` | G1, `common.heartbeat()` | Sine thud, 4 semitones of drop, no drive | 49.8 Hz, 2nd and 3rd harmonic 16 to 28 dB down; lub-dub once a bar −31.3, speech −55.7 |
| `IMPACT` | G1, 4 steps | Four octaves of drop, slower; drive 100; long decay; reverb send 70 | alone over 3 bars −25.0, speech −36.9, peak −13.8 |
| `CLANK` | D3 | Body and metal together (`mix` 56, `feedback` 40) | partials 146, 732, 1025, 2642, 3820 Hz; two in a bar −36.5, speech −41.4 |
| `TICK` | C5 (clock), A4 (tock), A4 B4 C5 D5 (winches), D4 (hammer) | Y alone, no feedback, 24 units of decay, no reverb | C5 with a tock: −41.7, speech −52.0, nothing below 5 kHz in the five strongest partials |
| `SOFT_KICK` | D2 | Between heart and kick: a thud | once a bar −32.7, speech −45.1 |
| `KNOCK` | D2 | The soft kick heard as a knock (second palette) | once a bar −35.6, speech −38.9 |
| `KIT` | `common.drums()` | Kick B1 (two octaves of drop, drive 60), snare G3, hat F#5 | kick alone, at `volume` 127: −27.4 for one a bar, peak −16.7, 64 Hz with harmonics 14 to 19 dB down, speech −41.2. Snare alone: −31.2, body at 220 to 250 Hz, noise from 1.5 kHz up, speech −36.0, air −34.1 |

`common.drums(sec, hits, at)` plays the kit. Kick, snare and hat differ in
four parameters (`mix`, `b_level`, `feedback`, `lfo1_depth`), which it sets
three eighths of a step before each hit of a new kind. Measured in the
riff: no click other than the hits themselves.

**Two things that went wrong, and the rule that came of them.**

- `ratio_c` 0 was meant to put the body two octaves under the played pitch
  (so that Y, 16 times up, would sit clear of the voice). It did not: the
  carrier stayed at the played pitch (G3 measured 199 Hz) and X came out
  harsh. Not used.
- A "pure" thud (A off) measured with odd harmonics up to 1 kHz and hiss
  (speech −37, air −35) when `b_level` was 127 and `feedback` 0, and as a
  clean sine (speech −56 to −63, air below −59) with B off, and also, in
  one test, with `b_level` 127 and `feedback` 127. I do not understand the
  third result. **The rule: the body states keep `b_level` 0 and
  `feedback` 0**, which is the combination that measured clean three times.

**To automate.** `volume` (heart 104, kit 116; receding feet by volume down
and `reverb_send` up); `amp_decay` 24 to 100; `lfo1_depth` 64 to 88;
`drive` 0 to 100; `reverb_send` 0 to 70 (never on the tick). The hammer is
`TICK` on D4 at high velocity: its partials start at 587 Hz, so it is the
one tick with something in the speech band, briefly.

**Not tested.** `SOFT_KICK`; the hammer; hats alone; the snare's level at
the kit's final `volume` 116 (about 1.6 dB under the figures above, by the
square law).

## Track 2: FLOOR

**Role.** The drone the piece hangs on, and the bass. One voice; two for
the doubled drone (C#1 with C#2) and the G under D in `cat`.

**Sound.** Algorithm value 1, X only: carrier with A at the same pitch.
`a_level` adds a second and third harmonic. No filter envelope, no
feedback.

| State | What it is | Measured |
|---|---|---|
| `DRONE` | 1 s attack, full sustain, release 64, `a_level` 56, `volume` 64 | at `volume` 100, velocity 100: G1 −20.2, C#1 −20.4, B0 −20.4, C#1 with C#2 −16.4; speech −47 or lower. At `volume` 64: velocity 90 −29.4, velocity 60 about −33 |
| `BASS_MUTED` | decay 34, no sustain, drive 30 | CELL on D1 −28.2, on G1 −28.0; speech −51.5 |
| `BASS_OPEN` | decay 96, sustain 80, `a_level` 58, drive 40 | B1 held, at `volume` 116: −18.7, speech −36.7; 61.5 Hz, 2nd harmonic −19 dB, 3rd −13. Now `volume` 104 |
| `VERDICT_BASS` | slow-ish attack, full sustain, `a_level` 62, drive 45 | at `volume` 118: Db2 −16.4, speech −32.2; G1 −16.4, speech −36.0. Now `volume` 96 |

**The low limit.** B0 (31 Hz) and C#1 (35 Hz) record as loud as G1, but
the mix cuts track 2 below 35 Hz. So: the riff's bass is **B1**; the fall
in `ignite` is D2 → C2 → B1 (`arrangement.md` is corrected); and the drones
on C#1 and D1 should always sound with their octave (C#2, D2), which was
measured (4 dB louder than one note) and is what `arrangement.md` already
asks of `hull`.

**Do not raise `a_level` much.** At 82 with drive 55 the bass's fundamental
was 14 dB *below* its third harmonic and its speech band rose to −27.6.

**To automate.** Muted to open with `common.morph(sec, 2, c.BASS_OPEN, …)`
(measured over two bars: −28.2 rising to −23.7); `volume`; `delay_send`
for the wake (not tested); `drive` 0 to 60.

**The drone does not beat.** `detune` 20 changed nothing (level within
0.6 dB over six seconds). For a slow tremor use `common.breathe(sec, 2,
"volume", low, high, period, start, end)`: automation, the same on every
take (written, not recorded).

**The glide C# to D (11:32).** Tested once: hold C#1, bend 0 → +0.5 over
two bars, set `amp_release` to 6 a bar before the end, and at the arrival
release the note, return the bend 0.2 steps later and strike D1 0.25 steps
after the release (with `amp_attack` 40, not the drone's 100). Measured: no
click, the pitch reads 35 Hz throughout at this resolution, and the level
dips 4.5 dB for one step (125 ms) at the handover. Whether that dip is
heard, nobody knows; `inventory` should preview it. Restore `amp_attack`
and `amp_release` afterwards.

## Track 3: WALL

**Role.** The Queen's wall of driven fifths; the dark pad; Amelia's muted
chug and, at 18:03, her riff. Two voices (a fifth), three with the chug
under a hit or a stacked pad chord.

**Sound.** The bass's structure an octave up. Distortion is `a_level` (FM
depth) and `drive`; `filter_freq` decides how much of it reaches the
voice's band.

**The measurement the concept asked for** (state `RIFF`: drive 127,
`a_level` 96, at `volume` 114, dry):

| `filter_freq` | G2+D3 held: level | speech | Riff head in B, hits and chugs: level | speech |
|---:|---:|---:|---:|---:|
| 40 | −25.5 | −41.2 | −37.4 | −48.6 |
| 55 | −20.9 | −31.0 | −24.2 | −32.9 |
| 70 | −16.5 | −22.2 | −19.0 | −25.1 |
| 90 | −14.1 | −17.4 | −17.2 | −19.9 |

At 40 a held fifth is two sines (second harmonic 24 dB down); the saw edge
arrives between 55 and 70. **70 is the open riff**, and it leaves the whole
band (riff, bass, kit, lead) at −25 to −26 in the speech band. **Above 75
the riff alone breaks the limit.**

| State | What it is | Measured |
|---|---|---|
| `PAD` | 1 s attack, no drive, `a_level` 35, filter 50, `volume` 72, reverb 50 | G2+D3 at velocity 96, filter opening 50 → 70 over four bars: −24.8, speech −39.8. (At `volume` 92: filter 50 −23.4 / −39.3, filter 70 −18.9 / −33.6.) |
| `WALL` | attack 22, drive 110, `a_level` 92, filter 60, reverb 90 | dry, at `volume` 108: −19.5, speech −26.2. Now `volume` 88 |
| `CHUG` | decay 40, no sustain, drive 60, filter 56 | riff head in B: −29.6, speech −39.0. (The first draft, filter 45 and decay 28, measured −40.2: too quiet to be a growl.) |
| `RIFF` | decay 90, sustain 90, release 10, drive 127, `a_level` 96, filter 70 | see the table; now `volume` 102 |

`CHUG` → `RIFF` with `common.morph` is the mute coming off and is process D
in small: measured in the audition on G2 over four bars, −28.3 rising to
−21.2, speech −33.5 to −27.9.

**To automate.** `filter_freq` 40 to 75 (the numb second wave of `flood`:
60 down to 40); `drive` 0 to 127 and `a_level` 35 to 96 (the end of
`mouse`, tested in the audition's last bars: level −17.8 over the three
bars, speech −27.3); `reverb_send` 0 (whisper) to 90; `volume`; `pan` and
bend in `list`.

**Not tested.** `WALL` quiet and dry for `whisper` (use low velocity and
`reverb_send` 0; the state's timbre at velocity 30 is unheard and
unmeasured); the pad's stacked fifths and thirds.

## Track 4: SIGNAL

**Role.** Everything that recurs as a signal. One voice; two when far
notes overlap in their release.

**Sound.** Algorithm value 1. X: a tone with A at twice the pitch, its
envelope falling (bell-like by design; at `a_level` 36 it measured as a
plain sine). Y: the B pair with full feedback, which is noise.

| State | What it is | Measured |
|---|---|---|
| `FAR` | soft attack, release 70, `volume` 46, reverb send 112 | TEARS on Bb5, Ab5, G5 alone: −40.3, speech −40.4 (it is all speech band, and 26 dB under the voice). Tail about 13 dB down two bars after the last note. At `volume` 84 and velocity 70 it was −25.9: too loud |
| `SWISH_STATE` | Y alone, slow attack, played on C5 | noise from 5.2 to 15.7 kHz; three bars: −29.3, speech −40.9, air −31.6; left minus right +1.7, +4.1, +7.3 dB bar by bar with `pan` 64 → 20 |
| `SHRIEK` | X, `a_level` 80, drive 40, reverb 100, delay 40, `volume` 70 | C8 bent up a semitone: 4.28 kHz, −26.6, speech −32.6, air −27.9. On A7 at `volume` 90 it was −21.6 with speech −25.5: too near the band, so the notes are **C8, D8, E8** (`SHRIEK_NOTES`) |
| `LEAD` | X, `a_level` 78, drive 50, dry, `volume` 54 | at `volume` 100: MOUSE in octave 4, short notes, −22.8, speech −23.4; a held F#5 −20.6, speech −20.9. At 54 the doubling raised the full band's speech level from −26.0 to −25.2 |
| `CREAK` | `a_level` 110, short, with a falling bend | one D3: −33.1, speech −35.2 |

`common.swish(sec, at, bars, pan, volume, reverb)` writes one SWISH with
its three moving parameters; the defaults are 3:13 (centre, away to the
left, into the reverb).

**The held note of `mouse` bars 25–32.** A held F#5 cannot go under the
voice (speech −20.9 on its own at full level). What was measured instead:
**F#8** (5.9 kHz) in `SHRIEK` with `reverb_send` 10 and `common.wobble`:
−26.9, speech −37.7. It is the fifth, three octaves up, a squeal and not a
tune. Whether it is bearable is for a listener.

**To automate.** `volume` and `reverb_send` together for distance (far 46
and 112; closer for `brownies` and the last line: try 60 and 40, not
tested); `delay_send` for memory (not tested); `pan` (free on this track
only); bend.

**Not tested.** The delay on anything: echo level and timing at
`delay_time` 95 are by the README's formula (12 steps). `FAR` close and
nearly dry, as the last line needs it. The shriek's delay send.

## Effects

| Parameter | Start | Range | Notes |
|---|---|---|---|
| `delay_time` | 95 | fixed | one echo 12 steps (a bar and a half) later, by the README's formula |
| `delay_feedback` | 36 | 30 to 48 | never above 56 |
| `delay_lowpass` | 90 | | |
| `reverb_decay` | 100 | 48 (`REVERB_ROOM`) to 112 (`REVERB_VAST`) | measured at 112: after the flood stops at bar 44 the next two bars are at −29.4 (12 dB down) |
| `reverb_highpass` | 24 | | keeps the drone's octave out of the tail |
| `reverb_lowpass` | 90 | | |
| `pattern_volume` | 127 | fixed | pinned by automation in `setup` |
| chorus | not used | | |

## Tools and experiments

- `tools/win.py RECORDING [A-B …]` measures bar ranges of a preview: peak,
  level, below 300 Hz, the speech band, above 3.4 kHz, left minus right,
  and the margin under the voice. The audition preview prints no "against
  the outline" table, so this is how the numbers above were made.
- `experiments/e1.py` to `e3.py` are the three test scores (driven fifths
  against the filter; track 1 and track 4 variants; the riff in four
  stages). `e1` and `e2` were recorded with an earlier `common.py` and no
  longer reproduce their numbers.
- `experiments/e4.py` and `e5.py` are the second palette's (each new
  sound alone; then the quiet band together at energies 2 to 5). `e5`
  was recorded before `CLEAN`, `MUTED` and `PAD_MID` got their final
  volumes and filter. `experiments/audition_v1.py` is the audition the
  listener approved.
- To run an experiment, copy it over `audition.py`, set `audition_bars`
  in `arrangement.json`, run `./compose.py preview starwitch-ch1
  --audition`, and put both back.

## Not tested in the second palette

- `CLEAN` with a high reverb send (the 0:21 chord, `hull`); `CLEAN` at
  half speed; the figure's pan and bend for `list`.
- `LINE` below G2; `LINE` with `delay_send` (the wake).
- `MUTED` on D3 and B2 at its final filter; `GROOVE` on D2.
- `PAD_MID` an octave higher, and its chord changes.
- `KNOCK` under a groove (the audition's grooves use the kit's kick).
- The peaks in the audition measured −4.9 and −4.8 in the flood in two
  takes (−5.8 in the first palette, same score): the reverb swell varies
  by a dB between takes. `flood` should aim for −6, as `arrangement.md`
  says, not for what the audition shows.
