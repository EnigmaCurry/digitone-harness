# What a Weak Witch Can Do: arrangement

120 bpm in 2/4 (`"beats_per_bar": 2`): **one bar = one second = 8 steps.**
1209 bars of music plus 4 bars of tail: 1213 bars, 20:13. Second N of the
recording is the start of song bar N+1, so a time inside a section is
section bar (time − section start + 1), step (that bar − 1) × 8. Check with
`./compose.py at starwitch-ch1 M:SS`. This file matches `arrangement.json`;
change both together.

**This is the second version of the plan** (2026-12-19). The sections,
their bars and times are unchanged. What each one plays is rewritten: the
first version was drones, a heartbeat and a tick, and a listener heard "a
very low note … not music". Now every row of energy 2 or more is a band
playing in the middle register. The files `sections/01_credits.py` and
`02_kneeling.py` and `continuity.md` were written to the old plan and are
to be written again.

Read `concept.md` first. CELL and the picked figure, MOUSE, THRONE,
VERDICT, TEARS, MASTS, the sail figure and SWISH, the G round and the other
rounds, the track states, the processes A to E, the level ladder and the
words *bar*, *measure* (2 bars) and *phrase* (4 bars) are defined there and
only named here.

Rules for every section:

- **The ladder.** "Energy 4" below means the ladder's row for 4 in
  `concept.md`: its row level, its speech-band level (which moves only
  about 1 dB a step) and its kind of playing. Every row must measure
  between 6 and 22 dB under the voice; `tools/rows.py` gives the window
  for each row as recorded.
- **Track 3 is in the band in every bar** unless the section says who has
  taken over for it. When it changes state (clean ↔ chug ↔ driven) it
  needs about half a bar of silence; each such gap is named below and is
  covered by another track.
- **The figure repeats.** Changes fall where this file puts them, which is
  on the outline's rows and cues. Between them, vary by dropping or
  softening a hit, not by inventing.
- Everything is plan, not measurement. Events *inside* a row that the
  outline gives no time for are my placements, marked "placed".

| # | Section | Bars | Song bars | Start | End | Outline rows | Energy | Purpose |
|---|---------|-----:|-----------|------:|-----:|---|---:|---|
| 1 | credits | 25 | 1–25 | 0:00 | 0:25 | 0:00, 0:21 | 2 | The band at its barest: the squeezed figure and the G round. Stop at 0:21. |
| 2 | kneeling | 33 | 26–58 | 0:25 | 0:58 | 0:25, 0:31 | 5 | One hit; then the first groove, muted, with a heartbeat for a kick. |
| 3 | flood | 56 | 59–114 | 0:58 | 1:54 | 0:58, 1:27 | 8 | First peak. THRONE laid across a kit that keeps time. Twice; the second numb. |
| 4 | floor | 39 | 115–153 | 1:54 | 2:33 | 1:54 | 3 | The figure again, dry and stuck. TEARS for the first time. |
| 5 | whisper | 40 | 154–193 | 2:33 | 3:13 | 2:33 | 4 | A held-breath chug on one note; the Queen's lean, close, in the bass. |
| 6 | dragged | 45 | 194–238 | 3:13 | 3:58 | 3:13, 3:23 | 6 | SWISH and one guitar; then a march of driven fifths that walks away. |
| 7 | surge | 31 | 239–269 | 3:58 | 4:29 | 3:58 | 7 | Iris: a riff stands up in time, opens, and is cut off by the wall. |
| 8 | verdict | 64 | 270–333 | 4:29 | 5:33 | 4:29, 5:10 | 5 | A pacing groove, VERDICT named, a collapse, one note left in the silence. |
| 9 | hull | 54 | 334–387 | 5:33 | 6:27 | 5:33 | 3 | Space. The figure opens (MASTS) and slows over the hum. |
| 10 | sails | 43 | 388–430 | 6:27 | 7:10 | 6:27 | 4 | The only bright colour: a running arpeggio, the sail fourth, a major third. |
| 11 | list | 61 | 431–491 | 7:10 | 8:11 | 7:10, 7:37 | 3 | The figure limps and is corrected; then steadies. |
| 12 | winches | 76 | 492–567 | 8:11 | 9:27 | 8:11, 8:57 | 3 | Inside. A dry work pattern, winch clicks on CELL, a walking bass. |
| 13 | monolith | 37 | 568–604 | 9:27 | 10:04 | 9:27, 9:39 | 5 | G under C#: the Queen sighted across her pulse. Then distance. |
| 14 | clock | 45 | 605–649 | 10:04 | 10:49 | 10:04 | 2 | The barest figure; from 10:27 the clock on every bar. |
| 15 | inventory | 60 | 650–709 | 10:49 | 11:49 | 10:49, 11:32 | 2 | Held chords and a plucked bass as the clock runs down. The hum rises to D. |
| 16 | grit | 67 | 710–776 | 11:49 | 12:56 | 11:49, 12:31 | 4 | The first muted guitar on her side: one pitch, a hammer for a backbeat. |
| 17 | alone | 74 | 777–850 | 12:56 | 14:10 | 12:56, 13:51 | 5 | The contour as a progression. Then the first drive that is hers. |
| 18 | brownies | 61 | 851–911 | 14:10 | 15:11 | 14:10 | 3 | Warmth: the figure with a major third, a bass that goes to the fourth. |
| 19 | wake | 66 | 912–977 | 15:11 | 16:17 | 15:11, 15:49 | 5 | The groove with the head hidden in the bass; then a motor and its echo. |
| 20 | cat | 50 | 978–1027 | 16:17 | 17:07 | 16:17, 16:47 | 6 | G under her D; THRONE against her groove; thrown back into the G round. |
| 21 | ignite | 56 | 1028–1083 | 17:07 | 18:03 | 17:07, 17:24, 17:33 | 7 | Layers on bar lines; the head, loud, cut off; the floor falls D–C–B. |
| 22 | mouse | 41 | 1084–1124 | 18:03 | 18:44 | 18:03, 18:35 | 8 | Second peak. MOUSE complete, dry and exact, in four stages. |
| 23 | orbit | 45 | 1125–1169 | 18:44 | 19:29 | 18:44, 19:21 | 4 | The riff's first measure, muted, clean; then its bass line and a tick. |
| 24 | book | 40 | 1170–1209 | 19:29 | 20:09 | 19:29, 19:47, 19:50 | 2 | The coda round, TEARS in B, the figure under the last line, the theme one note short. |
|   | (tail) | 4 | 1210–1213 | 20:09 | 20:13 | | 0 | Reverb dies. |

The six seconds 8:05–8:11 that the outline gives to no row belong to
`list`; 15:09–15:11 belong to `brownies`.

No two neighbouring sections are carried by the same thing. In order: the
bare figure (1), a muted groove with a heartbeat (2), a wall across a kit
(3), the figure stuck (4), a one-note chug and a growl (5), a march (6), a
riff that opens (7), a pacing groove and two notes (8), the figure slow
and open (9), a running arpeggio (10), a limp (11), a work pattern (12), a
sting across a pulse (13), two notes and a clock (14), held chords (15), a
muted guitar on one pitch (16), a progression (17), a warm figure (18), a
groove, then a motor (19), two metres, then a memory (20), layers and a
head (21), the riff (22), half the riff (23), a line with almost nothing
under it (24).

---

## 1. credits (25 bars, 0:00–0:25)

Energy 2, then 1. The band at its barest, from the first step. This is
the outline's "room for a theme statement": the statement is the figure's
rhythm and the round's last two notes.

**Tracks.** 3: `clean`, the picked figure, squeezed (G3 D4 Ab4, pickup
D4). 2: `line`, the G round, one note a measure in octave 2. 1: a soft
tick on the first bar line of each measure, bars 5–16 only. 4: silent.
Voices: 4.

**Harmony and rhythm.** G. The figure on CELL every measure, ten measures
(bars 1–20). The bass walks the G round once (bars 1–16): G2 G2 Ab2 G2 |
G2 G2 Db3 G2, then Ab2 (bars 17–18) and G2 (bars 19–20). Over Ab the
figure's top note stays Ab4 and its bottom moves to Ab3 (Ab3 Eb4 Ab4);
over Db it is Db4 Ab4 with the third hit left out. So the top note Ab4 is
a common tone through the whole section and the bass is what moves.

**Shape.** Bars 1–4: figure and bass, the figure starting on step 0 of bar
1 at full (quiet) level: no fade-in. Bar 5: the tick joins. Bars 13–16
(the round's cadence, **VERDICT** in the bass: Db3 at bar 13, G2 at bar
15): the figure opens slightly (velocity, a little `filter_freq`), the
section's one swell. Bar 17: the tick stops and the pickups are dropped.
Bar 21: one picked chord, G3+D4, alone, left to ring.

**Cues.** 0:21 (bar 22 step 0): **the band stops.** The chord of bar 21
ends there and nothing starts in bars 22–25. What is left is its reverb
tail (the clean state has a reverb send; the first version's dark pad left
none). Bars 22–25 are energy 1: one sound dying.

**Sound.** Reverb moderate (a hall heard from a distance). No drive.

**Hands over.** Silence. Track 3 must be set for the hit of `kneeling`
bar 1 (a driven state) during bars 23–25; track 1 to `impact`.

**Processes.** A: a tick, tentative. B: G, walking. C: CELL's first
measure of the piece; the figure squeezed. D: no drive.

**As composed** (2026-12-19; measured: row 0:00–0:21 −27.3, speech band
−30.3, 16.7 dB under the voice; row 0:21–0:25 −41.7). Differences from
the plan above:

- The chord of bar 21 is **G3+D4+Ab4**, the figure's three notes strummed
  half a step apart, not G3+D4. The squeeze is stated once as a chord and
  left unresolved over the held breath; the G of `kneeling`'s hit answers
  it.
- The swell of bars 13–16 is velocity and a brighter pluck (`a_level` 50
  → 66 over bars 9–12, kept to the end). `CLEAN`'s filter is already
  fully open, so there is no `filter_freq` to move.
- The guitar's reverb send opens from bar 13 (30 → 70 at bar 17 → 112 at
  bar 21), and **the reverb's high-pass is 0 and its decay 110 from bar 20
  step 4**: with the effects as they start, the chord left no tail at all
  (measured). `kneeling` inherits those two values.
- The pickup is also left out of measure 4 (bar 8), the end of the round's
  first half. The guitar is at `volume` 76, not `CLEAN`'s 72.
- Tracks 2 and 3 are left in `LINE` and `CLEAN`; `kneeling` sets its own
  hit states at its step −1. Only track 1 is set here (`IMPACT`, bar 24).
- The patches now **start** in `TICK`, `LINE` and `CLEAN`
  (`common.STARTING`): a state set at step 0 was not in place for the
  notes of step 0.

## 2. kneeling (33 bars, 0:25–0:58)

Energy 3 for six bars, then 5: the first groove.

**Tracks.** 1: one `impact` at bar 1; then the soft kick as a heartbeat
and the kit's snare, soft. 2: `verdict`-like held bass for the hit, then
`bass muted`. 3: a half-driven chord at bar 1, then `chug`. 4: silent.
Voices: up to 6.

**Bars 1–6 (0:25–0:31, energy 3).** "Episode 1 Prejudice, Chapter 1
Lonely." Bar 1 step 0, out of the silence: **one impact**, the bass on G1,
and track 3 on G2+D3+G3 with part of the wall's drive. The chord is held
four bars while its drive, FM depth and level go out (the first version's
gesture, which measured well; the added G3 keeps it in the band as it
cleans). Bars 3 and 5: a heartbeat (soft kick, steps 0 and 3). Bar 5: the
bass leans, Ab2 for two bars, falling to G on bar 7. Bars 5–6: track 3
silent (it becomes `chug`); the bass and the heartbeat cover the gap.

**Bars 7–33 (0:31–0:58, energy 5).** Three sisters on their knees. **The
groove**: track 3 muted, 16th chugs on G2 with accents in fifths (G2+D3)
on CELL's three hits, a little drive; the bass doubles CELL an octave
down; track 1 plays the heartbeat as its kick (steps 0 and 3 of each
measure) and a soft snare on step 8, the bar line CELL leaves empty.
Half-time, slow, heavy, close.

- Bars 7–22: the G round once (G G Ab G | G G Db G), chug and bass moving
  together. The Db falls on bars 19–20.
- Bars 23–29: **the walls close**: the root changes every bar (G Ab G Ab
  G Ab G) and the heartbeat comes every bar. Same level; twice the
  harmonic speed.
- Bars 30–33: stuck on **Ab**. Nothing moves, nothing swells. `flood`
  cuts it off unresolved, and the G it wanted arrives as the wall.

**Cues.** 0:25 bar 1: the hit. 0:31 bar 7: the groove starts on the step.
The cut at 0:58 is `flood`'s; do not prepare it.

**Sound.** Dry and close from bar 7 (reverb sends near 0): this is inside
her chest. The chug's `filter_freq` is set by measurement so the row's
speech band is at the ladder's −29.

**Hands over.** The pattern runs to the last step. Track 3's last chug and
track 1's last hit must be short enough that both tracks can change state
on `flood`'s first step (the first version set states one step before the
boundary and it measured clean).

**Processes.** A: the heartbeat as a kick; the first snare, soft. B: the G
round, then squeezed to two notes, then one. C: CELL as a muted riff for
the first time. D: the Queen's drive for one chord; then a little, muted.

*This is the second section, so a person listens after it. Say in
`progress.md` what to listen for: is it music from 0:00, is the figure
heard under the credits, does the groove at 0:31 read as a band, does
anything cover the words.*

**As composed** (2026-12-19; measured: row 0:25–0:31 −25.6, speech band
−30.9, 17.6 dB under the voice; row 0:31–0:58 −23.3, speech band −29.3,
15.0 under). Differences from the plan above:

- The hit chord is **G2+D3+G3+D4**, the upper two struck harder, held to
  bar 4 step 5, and the bass under it is `LINE` on G1 (not a
  `verdict`-like state). With G2+D3+G3 the ringing chord fell out of the
  band as its drive left (measured −37 in the speech band by bar 4).
- **Bars 5–6 are not empty of guitar.** Track 3 picks the figure once,
  clean, on the lean (Ab3 Eb4 Ab4 over the bass's Ab2), as in `credits`
  bars 5–6. A bass and a heartbeat alone for two bars is what the
  listener called "not music". The state changes fit round it: clean at
  bar 4 step 6.5, `GROOVE` at bar 6 step 6.
- The heartbeat and the soft snare are both the kit played soft (`KIT`
  at `volume` 100, `drive` 20; kick on G1 at velocities 72 and 56, snare
  at 62 to 70), as in the audition, not `KNOCK`.
- The Db measure (bars 19–20) has a hole in the guitar and bass at steps
  10 to 13, where `credits` left out the figure's third hit; the pickups
  of bars 14 and 22 are plain chugs.
- From bar 23 "the heartbeat every bar" is lub-dub in the first bar of
  each measure and **snare-dub** in the second: the snare keeps its bar
  line.
- The chug's `filter_freq` is 68 at bar 7 and 72 from bar 19 (`GROOVE`
  has 70).
- **The pattern does not run to the last step.** Bar 33 chokes: guitar
  and bass stop after step 5, the kick after step 3, and steps 6 and 7
  are silent. A state set half a step before a note was not reliably in
  place (measured here), so `flood` needs the room. By design it is a
  quarter second of air before the cut.
- The reverb is put back to `FX_START` (high-pass 24, decay 100) at bar 6
  step 7.

## 3. flood (56 bars, 0:58–1:54)

The first peak: done to the sisters, wasteful, across the bar line.

**Tracks.** 1: `kit`. 2: `bass open`/`verdict`, THRONE in octave 1. 3:
`wall`, THRONE in fifths an octave up (G2+D3, Ab2+Eb3, Db3+Ab3 sliding).
4: `shriek`, wave one only. Voices: up to 7 (wall 2–3, bass 1, kit 1–2,
shriek 1; the wall's and the shriek's releases are long, count them).

**Harmony and rhythm.** G. **THRONE on its 27-step cycle** on bass and
wall, entries on fractional steps, never on a bar line after the first.
Under it **the kit keeps the band's half-time** (kick on each measure's
first bar line, snare on step 8), heavy and unmoved: the grid is what
THRONE is heard to cross. An extra kick lands with every Db of THRONE,
wherever it falls: the kit is being dragged. No fills.

(As `kneeling` was composed, it stops a quarter of a second before this
section, dry, on Ab: all three tracks are free from local step −2. Set
this section's states at −2 to −1.5, not at −1: see `continuity.md`.
Bar 1 here is the second bar of `kneeling`'s last measure; this section
starts its own grid.)

*Wave one, bars 1–29 (0:58–1:27, energy 8).* Bar 1 step 0: the cut. Kick,
bass G1, wall, all at once, at full level ("cut off by a minute of
screaming"). The shriek enters at bar 2: one held note above the speech
band (C8, then D8, E8), bending slowly upward, restruck three times, each
higher. Reverb and delay sends ramp up through the wave ("magic floods
the room"): by bar 20 the room is more tail than note. The README records
a reverb-and-delay swell reaching −0.8 dBFS: target peak −6.

*Wave two, bars 30–56 (1:27–1:54, energy 7).* Bars 30–33: Iris growls.
THRONE stops on the bar line and **the band answers in exact time**: two
measures of CELL on G, track 3 in fifths with the drive it has, bass and
kick on the hits, dry. It is the riff's rhythm, driven, for four bars.
Bar 34 (placed): THRONE crashes back in on a fractional step, a quarter
of a bar *early* against the CELL, which is interrupted, not finished.
From there THRONE goes on, numb: no shriek, no snare (the kick alone, on
each measure), the wall's filter closing from bar 36 to bar 56 (from 60
to about 50: no lower, or the row drops out of the band). The level falls
from the ladder's 8 to 7 by what is taken away, not by a fader. The extra
kicks stop by bar 44.

**Motifs.** THRONE complete, about six cycles. CELL once as a driven riff
on one pitch, cut off. VERDICT is inside THRONE (Db↘G) and is the loudest
part of each cycle.

**Cues.** 0:58 bar 1 step 0: the cut. 1:27 bar 30: CELL (defiance).
Bar 34 (placed): the second wave.

**Sound.** Track 3's drive and FM depth at their highest until 18:03. The
measured flood (wall, bass, impacts, shriek, wet) had its speech band at
−26.7, which is the ladder's 8; a snare adds to the band, so measure
again. If the row is too near the voice, lower the wall's filter, not the
bass.

**Hands over.** Sends ramped down by bar 56 so that `floor` is dry. The
last THRONE note (G) is held by the bass across the boundary. The wall's
last chord ends by bar 55.

**Processes.** A: the kit, hers, hammered across. C: CELL driven, four
bars. D: drive at the Queen's maximum. E: the widest, wettest point.

**As composed** (2026-12-19; measured: row 0:58–1:27 −17.9, speech band
−26.1, 12.1 dB under the voice; row 1:27–1:54 −19.9, speech band −28.8,
14.3 under; peak −4.2, and −4.1 to −5.1 over five takes). Differences
from the plan above:

- **THRONE goes round fourteen times, not six.** A cycle is 27 steps, 3.4
  seconds. Wave one is eight cycles, which is 27 bars exactly: the ninth
  start is the first to fall on a bar line again (bar 28, with the snare),
  and it is cut off on its Ab at bar 30. Wave two is six cycles from bar
  33 step 5.5.
- Wave one's cycles start on whole steps (never on a bar line); wave
  two's on half steps, so that there every entry is between the 16ths.
- **A Db kick within two steps of a snare replaces the snare** (bars 10
  and 24), and the kick of bar 27 comes a step late, with the Db: one
  track cannot switch from snare to kick in two steps (`common.drums`),
  and a ninth voice would cut the shriek.
- The shriek's notes start at bar 2, bar 9 step 7 and bar 18 step 2 and
  end at bar 26; each is bent up a whole tone.
- The wall's `filter_freq` is **66** in wave one and closes to **62**, not
  60 to 50: at 60 the first wave's speech band measured −28.7 and, closing
  to 52, the second's −32.4.
- The wall's and the bass's releases are 36 and 24 (from 60 and 50), for
  the voice count. The kicks are at velocity 106 and 110 and wall and bass
  go down a little (88 → 83, 90 → 84) as the sends come up, for the peak.
- Defiance: G2+D3 with G3 on top on the first hit of each measure; kick
  and bass on every hit; no snare. The wall keeps `WALL` and changes only
  attack, release and sends, set while the Ab before it is still held.
  The second measure's third hit is short and its pickup is THRONE's
  return.
- Wave two's grid restarts at bar 30, so its kick is on even bars; three
  more Db kicks (to bar 42); kicks softer from bar 44, the last at bar 52.
  The fifth cycle has no wall on its Db; the sixth ends on G held.
- **The wall's last chord ends at bar 56 step 4, not by bar 55**, and its
  level stays up while the bass's goes down: ending earlier and lower,
  the last two bars were a bass note alone (−35 and −41 in the speech
  band). The bass's G1 rings to `floor` bar 4 step 0.
- Track 3's reverb send is left at 40, not 0, so that the last chord has a
  tail; `floor` sets its own. The effects are back at `FX_START`.

## 4. floor (39 bars, 1:54–2:33)

Energy 3. Amelia stares at the granite floor. The band is what she has
left: the figure of `credits`, dry now, and stuck.

**Tracks.** 3: `clean`, the squeezed figure. 2: `line`. 1: the heartbeat
(soft kick, steps 0 and 3), once a measure. 4: `far`, TEARS once.
Voices: 5.

**Harmony and rhythm.** G. Bars 1–4: the wall's tail dies over the bass's
held G; track 3 changes to `clean`. Bar 5: the figure enters (G3 D4 Ab4)
with the heartbeat, every measure, dry. The bass does **not** walk the
round: it plays G2 for three measures and Ab2 for one, again and again
(bars 5–12, 13–20, 21–28, 29–36). Shame is static: the round's second
half, with the Db, never comes. Energy 3 against the credits' 2 is the
heartbeat and the complete figure with its pickup in every measure.

**Motifs.** **TEARS**, first time: Bb5 at bar 35 (2:28), Ab5 at bar 37,
G5 at bar 39, far, in the reverb, the only wet thing in the section.
From bar 35 the figure drops to its first hit and its pickup, leaving the
register above D4 to the tears.

**Cues.** 2:28 bar 35: TEARS.

**Sound.** Dry: reverb send only on track 4. Nothing swells.

**Hands over.** The bass's G and the heartbeat continue. Track 3's last
picked note is in bar 39, early: it changes to `chug` before `whisper`
bar 1. The G5 rings across.

**Processes.** A: the heartbeat. B: G, not walking. C: the theme's tail is
stated. E: the first dry room.

**As composed** (2026-12-19; measured: row 1:54–2:32 −27.3, speech band
−30.5, 16.4 dB under the voice; peak −13.0). Differences from the plan
above:

- **The heartbeat starts at bar 1 step 0, not bar 5.** It is what marks
  1:54: the wall has stopped and the first thing in the room is her
  heart. It is `kneeling`'s (the kit played soft, G1) with `a_level` 70,
  and it runs on every measure to bar 39.
- **The figure is picked from bar 1, not bar 5**: bars 1–2 without its
  root (D4 at step 6, Ab4, pickup D4; the G is still the Queen's held
  G1), bars 3–4 whole. `flood`'s notes asked for this: four bars of a low
  note alone is what the listener called "not music". The bass line
  enters at bar 5 as planned (`LINE` set at bar 4 step 4).
- **Under TEARS the figure keeps its second note**: root, fifth and
  pickup (the `bare` shape of `book`), not the first hit and pickup
  alone. The squeezed note's place is empty, and the second tear, Ab5,
  is that note an octave up.
- The four cycles differ by one small thing each: from the second the
  bass plucks its third G again on step 10; measure 8 only touches the
  Ab4; measures 14 and 17 have no pickup; the heart's dub is softer from
  bar 23.
- The guitar is not dry from the start: its reverb send is 60 at bar 1
  (the wall's tail is still in the hall) and falls to 0 by bar 13; the
  pluck dulls (`a_level` 50 → 42, bars 13–34). TEARS is at `volume` 62,
  not `FAR`'s 46.
- Bar 39: guitar (G3) and bass (G2) are plucked on step 0 and let go by
  step 4; this section does not set `chug` on track 3. `whisper` sets its
  own states at its step −2. The heart continues; the bass's G does not
  ring across; the G5 does, six steps.

## 5. whisper (40 bars, 2:33–3:13)

Energy 4. The Queen at Amelia's ear. Two things at once, one in time and
one not: the band holding its breath, and her voice leaning on it.

**Tracks.** 3: `chug`, no drive or almost none, **one note**. 2:
`verdict` state, quiet: the Queen's lean. 1: soft kick on the measure,
rim on step 8. 4: `far`, TEARS at 3:00. Voices: 5.

**Harmony and rhythm.** G with Ab. Track 3: muted 8th notes on G3 (not a
fifth: a single picked string), accents on CELL, every measure, never
changing pitch: the band is frozen. Track 1: a soft kick on each
measure's first bar line and the rim (the snare, very soft) on step 8.
**The kick and rim stop at bar 9 and stay out until bar 13**: four bars of
the chug alone ("she holds her breath"); they come back with the second
statement.

Track 2 is the Queen: **THRONE's lean, G2 Ab2 G2**, on a growling, driven
bass with **no reverb at all**, each note swelling in and out, entries on
fractional steps and unevenly spaced (11, 13, 17 steps), not in time with
the chug. Three statements: bars 2–8, 13–20 ("Have you no fight, child?",
placed), 31–38. Between them the bass holds a quiet G2 under the chug.
This is the driven sound at whisper level, close and narrow.

**Motifs.** THRONE reduced to its semitone, against CELL frozen on one
pitch. **TEARS** the second time at 3:00 (bar 28: Bb5; Ab5 at bar 30; G5
at bar 32), exactly as before: nothing has changed for her. The chug is
already below it in register and does not thin.

**Cues.** 3:00 bar 28: TEARS. No music for "cruel laughter".

**Sound.** The `verdict` state measured its speech band at −32 to −36 at
a high volume: at whisper level it is under the chug, which carries the
row. `filter_freq` on the chug set by measurement for the ladder's −30.

**Hands over.** The chug stops at bar 40 step 0 and track 3 changes to
`clean` during bar 40. Track 4 silent from bar 36 so it can be set to
`swish`. The bass's G ends with the section.

**Processes.** A: kick and rim, withheld for four bars. B: G. C: CELL
muted on a single note. D: drive close and quiet, on the bass. E: the
driest the Queen ever is.

**As composed** (2026-12-19; measured: row 2:33–3:13 −27.0, speech band
−29.1, 15.0 dB under the voice; peak −10.5). Differences from the plan
above:

- **The bass does not sound in bar 1.** The first second is the chug,
  the kick and `floor`'s last tear dying; the Queen's first note is the
  lean, at bar 2 step 2.5.
- The three statements are at bars 2–7, 13–18 and 31–36 (entries at bar
  2 step 2.5, bar 13 step 1.5, bar 31 step 3.5), their spacings 11/13,
  13/17 and 17/11 steps. **The "quiet G2 between them" is the lean's own
  last G**, which swells, sinks and is held until 2.5 steps before the
  next statement; it is not struck again.
- The swell is `volume` and FM depth together (`a_level` 58 at rest, 82
  to 94 at each note's peak; drive 55, fixed). With depth peaks of 72 to
  82 the lean measured only below 150 Hz; with these the second
  statement adds about 1 dB between 150 Hz and 2 kHz and 10 dB above.
  The second statement is the nearest, the third the furthest.
- The state is `VERDICT_BASS` with `volume` 30 to 66, `drive` 55,
  `amp_release` 24 (`GROWL` in the section file).
- The rim is the snare at velocity 54 to 60 (`kneeling`'s was 62 to 70).
- In bars 9–12 the notes between the chug's accents are softer (60 for
  74), as well as kick and rim being out. Measures 10 and 18 leave out
  the note on step 12.
- The chug's `filter_freq` is 85 at bar 1, 91 by bar 21 and 87 by bar 40
  (`MUTED` has 90).
- **The chug runs to bar 40 step 4, not step 0**, and there is a rim on
  bar 40 step 0. The bass lets go at bar 40 step 4. Track 3 is not set
  to `clean` here and track 4 not to `swish`: both are silent and
  `dragged` sets them at its step −2.
- TEARS overlaps the third statement: the G5 (bars 32–33) sounds over
  the bass's Ab2 for a bar. Chosen: the squeeze, three octaves wide.

## 6. dragged (45 bars, 3:13–3:58)

**Bars 1–10 (3:13–3:23, energy 2).** "The dress swishes away; silence,
Marta whimpering." The band drops to **one guitar**.

- Bar 1 step 0: **SWISH** on track 4, three bars, from the centre away to
  one side while its reverb send rises and its level falls. On the same
  step bass, kick and rim are gone.
- Track 3 `clean`, alone, from bar 1: the squeezed figure, but only its
  hits at steps 0 and 10 (G3 … Ab4) in bars 1–4, the whole figure from
  bar 5, with more reverb than it has had (the room is suddenly empty).
  The SWISH is noise above the band and cannot carry the row; the guitar
  must be in from the first bar and measure at the ladder's 2 on its own.

**Bars 11–45 (3:23–3:58, energy 6, fading).** Marta judged and dragged
off. **A march**: the grid in the hands of the Queen's servants, the only
time it is, and so not CELL but plain quarters.

- Track 1 `clank`: on every bar line from bar 11; a second, softer one on
  step 4 from bar 15 (two feet).
- Track 3: sustained **driven fifths** (between `chug` and `wall`: the
  drive up, the mute off, attack slow enough not to tick), one chord a
  phrase, restruck each bar: **G, F, Eb, D** (G2+D3, F2+C3, Eb2+Bb2,
  D2+A2): the floor sinking as she is taken. Track 3 changes state in
  bar 10 (the guitar's last picked note is at bar 10 step 0; the SWISH's
  tail and the note's ring cover half a bar).
- Track 2 `bass open`: the same roots an octave down.
- Bars 11–26: the descent once, at the ladder's 6. Bars 27–42: the
  descent again, **receding**: level down, reverb send up, filter closing,
  by automation, the clanks with it, to about the ladder's 3 by bar 42.
  Bars 43–45: G, held, far. The last clank is at bar 43.

The row as a whole should measure near the ladder's 6 for level; its
speech band is carried by the driven fifths in bars 11–26.

**Motifs.** SWISH (first, leaving). The descent G–F–Eb–D is the contour
4–b3–b2–1 of `alone` a fifth lower: grief here has the shape her theme
will have.

**Cues.** 3:13 bar 1: SWISH; the band thins to one guitar on that step.
3:23 bar 11: feet, fifths and bass enter together.

**Hands over.** Track 3's far G ends by bar 45; it goes to `chug` for
`surge`. Track 1 to `kit`. The bass holds G.

**Processes.** A: armoured feet. B: G, sinking and returning. D: the
Queen's drive, marching. E: distance made by reverb and level together.

**As composed** (2026-12-19; measured: row 3:13–3:23 −28.2, speech band
−32.1, 17.6 dB under the voice; row 3:23–3:58 −22.1, speech band −27.7,
14.2 under; peak −9.4). Differences from the plan above:

- **The lone guitar grows a note a measure**: bars 1–2 G3 and Ab4, bars
  3–4 the same with the pickup D4, bars 5–8 the whole figure twice
  (played softer, 0.88), bars 9–10 root, fifth and the Ab4 cut short.
  Its last note is CELL's third hit (bar 10 step 2, ending at step 5),
  not a note on bar 10 step 0. `volume` 74, reverb send 84.
- The SWISH is at `volume` 88 → 52 (the helper's default is 96 → 60).
  Track 4 is put back to `SWISH_STATE`'s own values at bar 8 and left
  there for `verdict`.
- The march's state is `MARCH` in the section file: attack 14, full
  sustain, release 16, FM depth 86, drive 90, `volume` 92, reverb send
  20, **`filter_freq` 66, opening to 70 by bar 24** (at 62 to 66 the
  row's speech band measured −30.3).
- **The last bar of each phrase of the first descent is struck twice**
  (steps 0 and 4). The bass walks in quarters in bars 15–30 and plays
  once a bar otherwise. The second foot is in bars 15–34.
- **Receding is also fewer strikes**: bars 27–34 a chord every bar, bars
  35–38 one every two bars, bars 39–42 one chord for four bars. By
  automation over bars 27–42: guitar `volume` 92 → 70, filter 70 → 61,
  reverb send 20 → 104; bass `volume` 74 → 48; clank `volume` 112 → 66
  and reverb send 10 → 90. The march ends at about −26 (bar 42), not the
  ladder's 3 (−28): closing further took the last bars out of the band
  (take 1: 10 dB under the march in the mid band).
- The last chord is **G2+D3+G3** (the octave keeps it in the band), held
  from bar 43 to bar 45 step 4, as is the bass's G1. **The bass does not
  hold G across the boundary**: `surge` needs track 2 silent to set its
  muted state. What crosses is the chord's reverb.
- Track 1 is set to `KIT` (full weight, the kick's parameters) at bar 44
  step 4. Track 3 is left in `MARCH`, silent; `surge` sets its own state
  at its step −2.

## 7. surge (31 bars, 3:58–4:29)

Energy 7. Iris, defiant: the band plays for her, in time, and opens.
Then it is cut.

**Tracks.** 3: `chug` → open (`riff` state, short of its full filter).
2: `bass muted` → `bass open`. 1: `kit`. 4: silent. Voices: 6.

**Bars 1–20.** A riff on CELL in G that gains something every four or
eight bars:

| Bars | Track 3 | Bass | Kit |
|---|---|---|---|
| 1–4 | Muted 16ths on G2, accents in fifths on CELL | CELL, muted | none |
| 5–12 | The same; the mute starts to come off | CELL | Half-time: kick on the measure, snare on step 8 |
| 13–20 | Open and driven; the second hit of each measure is **Ab** (G, Ab, G) | Open, doubling | Full time: kick on every bar line, snare on step 4 |

The riff G–Ab–G on CELL is THRONE's lean turned into something in time:
Iris throws the Queen's own notes back. The level climbs from the
ladder's 6 to 7. The narrator pauses for a second at 4:06 (bar 9): leave
the pattern alone there.

**Bar 21 (placed, 4:18): cut off.** THRONE's Db↘G on track 3 and the bass,
entering on a fractional step just *before* the riff's next downbeat,
with one kick, wet (a reverb swell on that one chord). The kit and the
riff do not resume. Bars 21–24: the chord dies, from the ladder's 8 at
the hit. Track 3 is silent from bar 25.

**Bars 25–31.** What is left is hers: the bass alone on CELL, muted, G2,
bright enough to be heard, with a soft kick on each measure. Small, dry,
in time. (The row is measured as a whole and is carried by bars 1–24;
these bars keep the band from stopping.)

**Motifs.** CELL as a riff with two pitches. VERDICT as the thing that
silences it.

**Cues.** 3:58 bar 1: the riff starts. Bar 21 (placed): the surge.

**Hands over.** Bass and soft kick continue into `verdict`. Track 3 to
`chug` again (it was open); track 4 to `swish`.

**Processes.** A: Iris's kit, half-time then full. C: CELL with two
pitches, open for eight bars. D: the open drive, briefly not the
Queen's.

**As composed** (2026-12-19; measured: row 3:58–4:29 −20.4, speech band
−27.3, 14.1 dB under the voice; peak −6.3). Differences from the plan
above:

- **Track 3 reaches the whole `RIFF` state** (filter 70), not a state
  short of it, and starts as `GROOVE` at filter 70: with 67 opening to 69
  the row's speech band measured −28.7, under the march's. The mute comes
  off along two lines, 45 % by bar 9 and all of it by bar 13. The open
  hits are 2.9 steps long.
- The half-time kit's velocities rise through bars 5–12 (kick 94 → 102,
  snare 90 → 100). Bar 4 and bar 28 have no pickup; bar 17's first hit
  has the octave on top.
- **The cut is at bar 21 step −0.5**: Db3+Ab3 (3.4 steps, bent down a
  tone through its second half) then G2+D3, in `WALL` (filter 66,
  `volume` 94, reverb send 100, **delay send 30**); bass Db2 into G1 in
  `BASS_OPEN`; one kick, dry. The riff's last hit is CELL's third of bars
  19–20 (bar 20 step 2); its pickup is not played, and bar 20 steps 5 to
  7.5 are empty on tracks 2 and 3 (the snare of step 4 is in them).
- The G is held to bar 24 step 4 (filter 66 → 56, `volume` 94 → 72 from
  bar 21 step 4), not to bar 24's end.
- **The bass comes back at bar 23, not bar 25**: on CELL on G2 under the
  dying chord, so that no bar is a tail alone. Its state is `LEFT` (in
  the section file: `BASS_MUTED` with `a_level` 84, decay 44, drive 35,
  `volume` 110). The soft kick is from bar 25 as planned, and **one rim
  at bar 30** announces `verdict`'s.
- Bar 31 is half a measure (hits at steps 0 and 6); `verdict` starts its
  own grid.
- Track 3 is left in `MUTED` (set at bar 27), track 1 as the soft kit
  (`volume` 100, `drive` 20).

## 8. verdict (64 bars, 4:29–5:33)

**Tracks.** 4: `swish` twice, then `far`. 3: `chug`, then driven for
VERDICT, then `chug`, then `clean`. 2: `bass muted`, the lean, VERDICT.
1: soft kick and rim; later the heartbeat. Voices: 6.

**Bars 1–33 (4:29–5:02, energy 4).** The Queen paces behind Amelia.

- Bar 1: **SWISH**, from far and to one side to close, dry and centred.
- The band: the muted groove of `whisper`, but **it walks**: track 3's
  muted 8ths follow the G round (G G Ab G | G G Db G, bars 1–16, and
  again from bar 17), a single note in octave 3 with CELL's accents; soft
  kick on the measure, rim on step 8; the bass on CELL's first hit of
  each measure. Pacing is the round going by.
- The Queen: the lean (G2 Ab2 G2) on the driven bass, out of time, twice
  (bars 6–12, 15–21), replacing the bass's CELL hits while it sounds. The
  narrator pauses at 4:39 (bar 11), inside the first.
- Bar 23 (4:51): **SWISH**, short and close, side to side, twice within
  three bars.
- The round's second pass reaches **Db at bar 29** and is not allowed to
  fall: the chug stays on Db through bars 29–33 (five bars of the
  tritone, muted), kick and rim stopping at bar 33. Track 3 stops at bar
  33 step 4 and changes state.

**Bars 34–41 (5:02–5:10).** **VERDICT**: Db at bar 34, G at bar 36, each
two bars, bass and track 3 in octaves (Db2/Db3 → G1/G2), driven, **dry**,
close, at the ladder's 5 to 6. Nothing else sounds: the band has been
playing these two notes at the end of every round since 0:13, and here
they are alone. Bars 38–41: the G rings and its drive goes out.

**Bars 42–61 (5:10–5:30, energy 5 → 2).** The order to drain the tanks;
the cackle; Amelia dragged away. Collapse is subtraction, a layer every
few bars:

| Bars | What plays |
|---|---|
| 42–49 | The `kneeling` groove at the ladder's 5: muted 16ths on G with accents in fifths, bass on CELL, heartbeat kick and soft snare; root changing every bar (G Ab G Ab …), as in `kneeling` bars 23–29 |
| 50–53 | The snare and the accents gone; 8ths; heartbeat once a measure |
| 54–55 | Bass and heartbeat only (track 3 changes to `clean`) |
| 56–60 | The clean figure, hits at steps 0 and 10 only (G3 … Ab4), with the bass's G2 once a measure; no pulse |
| 57–61 | **TEARS** (5:25): E5 at bar 57, D5 at bar 59, **C#5 at bar 61** |

The figure's Ab4 is G#4: under the C#5 it is no longer the squeezed
ninth but the fifth of C#, a fourth below it. The last picked notes are in
bar 60; the bass ends there too.

**Bars 62–64 (5:30–5:33).** The silence in the recording. **The music is
the only thing left:** the C#5, alone, in the reverb, fading. Energy 1.

**Cues.** 4:29 bar 1 SWISH. 4:51 bar 23 SWISH. 5:02 bar 34 VERDICT.
5:10 bar 42 the groove. 5:25 bar 57 TEARS. 5:30 bar 62 everything but the
C# gone.

**Sound.** Track 4 changes state twice (swish → far between bars 26 and
56). The reverb opens through bars 56–64 toward the size `hull` needs.

**Hands over.** The C#5 rings into `hull`. Track 3 is `clean` and stays
clean (one sting excepted) until 11:49.

**Processes.** A: kick and rim; the heartbeat running down. B: G ends;
the next floor is announced from above. C: the figure's top note changes
its meaning. D: the Queen's last drive until `monolith`. E: dry, then
opening.

**As composed** (2026-12-19; measured, second take: row 4:29–5:10 −26.4,
speech band −29.1, 15.0 dB under the voice; row 5:10–5:30 −24.9, speech
band −29.6, 16.0 under; peak −8.2). Differences from the plan above:

- **The chug's pickup steps to the next root** (step 14 of the measure
  before a change is already on the new note): the walking is heard as a
  step taken, not only as a root changing. The guitar is `MUTED` at
  `volume` 114, filter 87 → 91 by bar 29.
- **The leans are at bars 7–12 and 15–20** (entries at bar 7 step 2.5 and
  bar 15 step 1.5; spacings 11/13 and 13/17 steps), so that her Ab is
  over the band's G both times. The bass plucks one note a measure where
  she is not leaning (`surge`'s `LEFT`), including the Db3 of bar 13 and
  the Ab2 of bar 21; from bar 23 it also plays CELL's third hit. The
  first lean's last G swells in the voice's pause at 4:39.
- The SWISH of 4:29 comes from the left and far to the centre and dry
  (the reverse of 3:13). The two of 4:51 are 12 steps each, starting at
  bar 23 step 0 and bar 24 step 7, left to right and back.
- **The stuck Db loses its accents** (98, 95, 92 while the notes between
  rise 72, 75, 78): Db4 measured 1.5 dB hotter in the speech band than
  G3. Bar 33: three notes, then steps 5–7 empty on every track.
- **VERDICT** is Db3+Db4 then G2+G3 on track 3 (`NAMED` in the section
  file: `dragged`'s march sound, dry, `volume` 86) over Db2 and G1
  (`VERDICT_BASS` at `volume` 56). Measured −23.6 and −22.8 with the
  speech band at −27.2. The G is held to bar 41 step 3 while its drive
  goes to 30 (not out: with drive 10 the ringing G got *louder* and left
  the band) and the filter opens to 100.
- **A heartbeat under the ringing G** (bars 38 and 40).
- The groove of 5:10 is `kneeling`'s bars 23–30 (lub-dub, snare-dub).
- **Bars 50–55: the bass is on G2 in `LEFT`**, not an octave down; in bar
  55, with the kick gone, it plays the heart's rhythm (steps 0 and 3).
- **The figure's measures are bars 56–57, 58–59, 60–61**: G3 on bars 56,
  58, 60 and Ab4 on bars 57, 59, 61 at step 2. The last Ab4 (bar 61 step
  2 to step 7) sounds *under* the C#5, as its fifth; the last picked note
  is therefore in bar 61, not bar 60. The bass is `LINE`: G2 held in bars
  56–57 and 58–59, six steps in bar 60.
- The C#5 is held to `hull` bar 1 step 6; its `volume` falls 62 → 40 over
  bars 62–64 and its `pan` is 50 (at 64 it measured 5 dB to the right).
- The reverb opens by `reverb_decay` only, 100 → 112 over bars 54–59; the
  clean guitar's send is 84.

## 9. hull (54 bars, 5:33–6:27)

Energy 3. Space: cold, stately, vast. The figure opens and slows.

**Tracks.** 2: `hum`, C#1 with C#2, in over bars 1–4. 3: `clean`, MASTS.
4: `far`, single notes. 1: silent. Voices: 6.

**Harmony and rhythm.** C#. **The picked figure in its open shape, at
half speed**: C#4, G#4, D#5 on CELL stretched over a phrase (steps 0, 12,
20 of 32; pickup at 28), in the largest reverb of the piece, from bar 3.
The squeezed ninth of scene 1 is a true ninth. It is the same rhythm the
listener knows, twice as slow: stately. The hum is a pedal, and the
harmony moves in the figure above it, a phrase at a time:

    bars  3–18:   open (C# G# D#)   open   1–5–b3 (C# G# E)   open
    bars 19–34:   open   b7–4–1 (B3 F#4 C#5)   1–5–b3   open
    bars 35–54:   open   open   1–5–b3   open   open (the last one thinning)

No drums: the ship is seen from outside, and the picking is the pulse.
The energy-3 level comes from the hum underneath; the speech band from
the figure alone, so the clean state's level here is set by measurement.

**Motifs.** MASTS, as the figure and, an octave above it on track 4, as
three single far notes: C#5 (bar 9), G#5 (bar 22), D#6 (bar 37). At bar
48, where a fourth is due, a short, quiet, choked note (the broken stub),
dry.

**Cues.** 5:33 bar 1: the hum enters under the ringing C#5.

**Sound.** Reverb at its largest. Delay unused. No drive.

**Hands over.** Hum and figure continue. In the last phrase the figure
keeps only its first two notes, so that `sails` can begin it at speed.

**Processes.** B: C#, a hum. C: the figure open. D: drive gone. E: the
largest space.

**As composed** (2026-12-19; measured, third take: row 5:33–6:27 −27.2,
speech band −30.9, 17.4 dB under the voice; peak −14.4). The b7–4–1
phrase (bars 23–26) is B3 F#4 C#5 with the pickup F#4, as planned: in
the source, the open shape on B3. Differences from the plan above:

- **The figure starts at bar 1**: C#4 (with C#3 under it) on the cue, the
  pickup's G#4 at bar 2 step 4, and the thirteen phrases from bar 3 as
  planned. The hum alone is not in the speech band.
- **The far notes are at bars 9, 21, 37 and the stub at bar 49** (plan:
  9, 22, 37, 48): all on step 16 of a phrase, its middle bar line. The
  stub is A#5 (the fourth fifth of the stack, an octave down), 1.5 steps,
  dry, release 8.
- **The last phrase keeps its pickup** (G#4 at bar 54 step 4, velocity
  82) as well as its first two notes: it leads into `sails`' first C#4.
- Phrases 4 and 10 have no pickup; phrases 1, 5 and 9 have C#3 under
  their first note.
- The guitar is `CLEAN` with `amp_decay` 84 (back to 70 by bar 54),
  `volume` 68 and reverb send 100; its `a_level` goes 50 → 64 (bars
  11–38) and back (bars 45–53). The hum is `DRONE` at `volume` 46 to 56,
  breathing once every 12 bars, **let go at bar 54 step 5** so that
  `sails` can change the track's state.

## 10. sails (43 bars, 6:27–7:10)

Energy 4. Wonder: the brightest colour in the chapter. The figure runs.

**Tracks.** 3: `clean`, a continuous 8th-note arpeggio. 2: the hum
becomes a soft `line`: C#2 on CELL's first and third hits. 4: `far`, the
sail figure. 1: soft kick on the measure from bar 9. Voices: 6 to 7
(count the clean notes' ring).

**Harmony and rhythm.** C#, brightening. From bar 1 the figure is back at
full speed and its gaps fill in: rising 8ths through the shape (C#4 G#4
D#5 G#4 …), accents on CELL. The shapes change by phrase:

    bars  1–8:    open                       bars 25–28:  1–4–b7 (C#4 F#4 B4)
    bars  9–16:   1–4–b7, open               bars 29–36:  open, 1–5–b3
    bars 17–24:   **1–5–3 (C#4 G#4 E#5)**    bars 37–43:  open, thinning to the figure

Bars 17–24, "sunlight split into a rainbow": the major third, eight bars,
the only one before `brownies`. Track 4 plays the **sail figure**, C#5
rising to F#5, three times (bars 5, 14, 25), each over a 1–4–b7 or open
shape, the last answered by G#5–D#6 above. From bar 30 everything
recedes; by bar 40 the arpeggio is the plain figure again and the kick
has stopped (bar 37).

Brightness comes from register and from the arpeggio's motion, not from
opening a filter into the upper speech band. One step up from `hull`,
not three.

**Motifs.** The sail figure (1↗4): the theme's middle note, introduced as
the most hopeful interval in the piece.

**Cues.** 6:27 bar 1: the arpeggio starts on the step. No hit.

**Hands over.** The plain open figure, the bass back to a held hum by
bar 41.

**Processes.** A: a soft kick, for the first time on the ship. C: the
fourth degree. E: still vast.

## 11. list (61 bars, 7:10–8:11)

Energy 3 throughout: a limp, then steadiness.

**Tracks.** 3: `clean`. 2: `hum`. 1: thruster puffs (`tick` made soft and
airy), then a soft kick. 4: silent until bar 50. Voices: 5.

**Bars 1–27 (7:10–7:37).** The ship lists. The open figure, every
measure, at speed. Three times (starting bars 2, 11, 19) over four bars
it **goes lame**: its third hit drops out, the notes that remain sag in
pitch (bend, about a quarter-tone) and drift to one side (pan). Then two
puffs on track 1, on bar lines, and in one bar the bend and pan are back
and the third note returns. The correction is always a little late and
always works: "lopsided persistence". The hum does not bend. Nothing here
is off the grid: lopsided is a missing note, not a late one.

**Bars 28–55 (7:37–8:05).** "Weak but efficient." The narrator pauses at
7:36.5; on bar 28 the figure is whole and **a soft kick enters on every
measure**, and neither changes for 28 bars except that the shape goes
1–5–b3 for one phrase in every four. It is the first plainly regular
thing on the ship, and it is hers. One MASTS note (G#5) at bar 50, a last
look from outside.

**Bars 56–61 (8:05–8:11).** Moving inside: reverb size and sends ramp
down; the hum ends at bar 60.

**Cues.** 7:10 bar 2: the first limp. 7:37 bar 28: whole, with the kick.

**Hands over.** Figure and kick continue to the boundary. Track 1 to
`tick`; track 2 to `line`.

**Processes.** A: puffs, then a kick on the measure. B: C#. C: the figure
with a note missing. E: the reverb begins to shrink.

## 12. winches (76 bars, 8:11–9:27)

Energy 3. Inside the witch pit: functional, procedural. A work pattern.

**Tracks.** 3: `clean`, dry and short. 2: `line`, walking. 1: `tick`,
CELL. 4: `far` from bar 47. Voices: 5.

**Bars 1–46 (8:11–8:57).** Dry, small room. Track 3: **picked 8ths**,
short notes with no ring (C#4 and G#4 alternating, the accents on CELL):
the same figure as a tool. Track 2: a bass line that walks for the first
time on the ship, two notes a measure (steps 0 and 10), one root a
measure: **C# C# E D | C# C# B C#** (the D leans on C# as Ab leaned on G,
and plants the hum's rise). Track 1: **four winches = CELL as four dry
clicks**, four pitches of the tick; a measure of clicks, a measure
without, for 16 bars, then two and two, with single measures dropped
(from `s.rng`): work, not a beat. The clicks are the theme's rhythm with
no pitch, heard against the same rhythm's accents in the guitar.

**Bars 47–76 (8:57–9:27).** Scrying crystals: curiosity. The 8ths thin
back to the figure's three hits; the clicks to one measure in four.
Track 4 `far`, close (little reverb): C#5, G#5, then F#5 (the fourth),
single notes, each on a CELL position. The last, at bar 72, is G#5 again
and is left unanswered.

**Cues.** 8:11 bar 1: the work pattern and the first clicks. 8:57 bar 47:
crystals.

**Sound.** Reverb small. No reverb send on the tick.

**Hands over.** The last click is before bar 74; track 3's last note is
at bar 75 step 0 (it changes to `wall` for a sting). The bass holds C#2.
Track 1 to `soft kick`.

**Processes.** A: winch clicks. B: C#, walking. C: the rhythm as clicks.
E: a small room.

## 13. monolith (37 bars, 9:27–10:04)

**Bars 1–12 (9:27–9:39, energy 5).** The forward view: the granite
monolith. Bar 1 step 0, all at once:

- Track 1: a kick on **every bar line**, bars 1–12, plain and firm: her
  pulse, which does not react.
- Track 2: **G under the ship**: G1 and C#2 together, held (the tritone,
  low, driven like the verdict bass so that it is heard).
- Track 3 `wall`: THRONE's lean (G2+D3, Ab2+Eb3, G2+D3) with drive, far
  back in the reverb, on its own uneven spacing across the kicks. Once.
  The Queen, far off: a sight, not an attack. No impact, no swell.
- Bars 9–12: the wall's last chord dies; the G1 ends at bar 11.

Energy 5 here is not a groove: it is a pulse with the Queen's sound laid
across it, the piece's argument in twelve bars.

**Bars 13–37 (9:39–10:04, energy 3).** Other views: sun, stars, Junas.
Track 3 back to `clean` (silent bars 11–14; the kick and the bass cover
it). From bar 15 **the figure at half speed, as in `hull`**, and the
reverb opened wide again: this is the view from the hull, seen from
inside. The kick thins to one a measure. Three `far` notes, very high and
quiet, unevenly spaced: D#6, G#5, C#6. At "its red storm" (placed, bar
30) the figure's top note is **D5** for one phrase: the squeezed shape of
scene 1 (1–5–b9), a bruise, and D against C# before the hum rises.

**Cues.** 9:27 bar 1: G, the wall and the kick together. 9:39 bar 13:
clear.

**Hands over.** The figure (open), the bass on C#2; reverb closing again
by bar 37; kick out at bar 35.

**Processes.** A: a kick on every bar. B: C# with G shown under it. D:
the Queen's drive, far. E: small → wide → small.

## 14. clock (45 bars, 10:04–10:49)

Energy 2. Gauges, water levels, the clock. The band at its barest, then
the grid named.

**Tracks.** 3: `clean`, dry. 2: `line`. 1: `tick` from bar 24. 4: one
`far` note. Voices: 4.

**Bars 1–23 (10:04–10:27).** The figure reduced to **two notes a
measure**: C#4 on step 0, G#4 on step 10, dry, close, even. The bass one
note a measure, C#2, stepping down to B1 for every fourth measure (the
water levels). No track 1 at all: the picking is the only pulse. One
`far` note, C#5, at bar 9.

**Bars 24–45 (10:27–10:49).** **The brass alarm clock: one dry tick on
every bar line**, from bar 24 step 0 (the narrator pauses just before
it). No reverb, centre, the same velocity every time; a quieter tock on
step 4 from bar 28. Under it the two notes and the bass go on unchanged,
except that the bass's B1 comes every third measure, then every second:
time running out is the floor slipping while the tick does not move.

**Cues.** 10:27 bar 24 step 0: the first tick. It must be on the step.

**Hands over.** Clock, two notes and bass continue into `inventory`.

**Processes.** A: the clock, the grid itself. C: the figure at its
barest. E: fully dry.

## 15. inventory (60 bars, 10:49–11:49)

**Bars 1–43 (10:49–11:32, energy 2).** Calm inventory: the lowest
sustained stretch. The same energy as `clock` and a different thing:
**held chords.**

- Track 3 changes to `pad` in bars 1–2 (the clock and the bass cover it)
  and from bar 3 holds chords in the middle register, two phrases each,
  restruck softly with a slow attack: C#3+G#3+D#4 (open) … B2+F#3+C#4 …
  open … C#3+G#3+E4 … open. The filter is open enough that the chord is
  in the band (the pad measured −33.6 there at filter 70); this is the
  one long stretch of sustained sound, so set its level by measurement at
  the ladder's 2, no higher.
- Track 2: plucked, soft, on CELL's first and third hits of every second
  measure. With the chords held it is the pulse.
- Track 1: the clock runs down. The tock stops at bar 1; the tick every
  bar to bar 8, every second bar to bar 16, every fourth to bar 24, and
  stops.
- Bars 37–43: the bass holds one long C#2 (the hum again, with C#1).

**Bars 44–60 (11:32–11:49, energy 4).** **The hum rises from C# to D.**
Bar 44: the bass glides up a semitone over three bars (the recipe and its
one-step dip are in `instruments.md`, track 2), and the pad's chord is
restruck a semitone up at bar 47 (D3+A3+E4). The level rises with the
pitch. Track 4: two **creaks** (bars 46 and 50). The pad ends at bar 51.
"But they held", bar 53: **the picked figure in D** (D4 A4 E5), at speed,
with a soft kick on each measure and the bass on CELL: small relief, and
the first measure-by-measure pulse since the clock stopped. One MASTS
note (D5) at bar 57.

**Cues.** 11:32 bar 44: the rise begins. Bar 53 (placed): "they held".

**Hands over.** Figure, kick and bass in D to the boundary. Track 3
changes to `chug` at the boundary (its last picked note at bar 60 step
0).

**Processes.** A: the clock stops; a kick returns. B: C# → D. C: the
figure in D. E: dry.

## 16. grit (67 bars, 11:49–12:56)

**Bars 1–42 (11:49–12:31, energy 4).** Amelia in person: gritty, worn,
stubborn. **The first muted guitar that is hers.**

- Track 3 `chug` with **no drive**: muted 8ths on D3, accents on CELL,
  every measure, all on one pitch. From bar 1 step 0 (half a step of
  silence before it is enough; the bass covers).
- Track 2 `bass muted`: CELL on D2.
- Track 1: a soft kick on each measure's first bar line, and **the
  hammer** (a `tick`, lower and harder than the clock) on step 8, the
  backbeat, from bar 9. Half-time, with a hammer where the snare goes.
- Every fourth measure the pickup is dropped in guitar and bass (worn,
  not broken). Nothing else changes for 42 bars. Stubbornness is the
  point; do not decorate it.

**Bars 43–67 (12:31–12:56, energy 3).** The sisters' teasing, and what
they lost. The chug stops at bar 42 step 4; from bar 43 the **clean
figure in D** (D4 A4 E5), the hammer gone, the kick soft on each measure,
the bass on CELL's first hit only. Track 4: **TEARS in D (F5, Eb5, D5)**
at bars 45, 49, 53, far back and with the **delay** for the first time
since scene 1 (memory): each note returns a bar and a half later. Once
only. The figure keeps only its first hit and pickup while they sound.

**Cues.** 11:49 bar 1: the muted guitar. 12:31 bar 43: clean; TEARS from
bar 45.

**Hands over.** The clean figure and soft kick continue. Delay send back
to 0.

**Processes.** A: the hammer as backbeat. B: D, articulated. C: the
rhythm muted on one pitch. D: the muted guitar without drive.

## 17. alone (74 bars, 12:56–14:10)

**Bars 1–55 (12:56–13:51, energy 4).** Hair hacked off, the spell core
stolen, the only magic left aboard. On her side **the harmony moves for
the first time**, and what it moves through is her theme.

- Track 3 `clean`: a continuous 8th-note arpeggio on the open shape
  (accents on CELL), as in `sails` but dry and low: octave 3 to 4.
- Track 2: CELL, the root.
- Track 1: soft kick on the measure, the rim (not the hammer) on step 8.
- Track 4 `far`: the root's line, slow, two octaves up.

The roots, a phrase each: **the contour round, G F Eb D** (shapes G3 D4
A4; F3 C4 G4; Eb3 Bb3 F4; D3 A3 E4). That is MOUSE without its head
(4–b3–b2–1), as a chord progression.

    bars  1–8:    D
    bars  9–24:   G  F  Eb  D        track 4: G4 F4 Eb4 D4, one a phrase
    bars 25–32:   D
    bars 33–44:   G  F  Eb           track 4: G4 F4 Eb4
    bars 45–55:   Eb held; the D does not come

The second time the progression hangs on Eb, the flattened second, for
eleven bars: track 4 does not play its last note and the arpeggio thins
to the figure. Track 3 stops at bar 55 step 4.

**Bars 56–74 (13:51–14:10, energy 5).** "Needs must, when evil Dead
Witches drive." Bar 56 step 0: the D arrives, as **the groove**: track 3
`chug` with a little drive, **the first drive on Amelia's side**, muted
16ths on D2 with accents in fifths (D2+A2) on CELL; the bass doubling;
kick and a real snare in half-time. Tired: in every second measure the
third accent is soft. Nothing is ever late. The groove stops at bar 73
step 0; bar 73–74: the bass's D rings and track 3 changes to `clean`.

**Motifs.** MOUSE minus its head, as a progression and as a slow line.
The resolution withheld for eleven bars and delivered as the groove.

**Cues.** 12:56 bar 1. 13:51 bar 56: the groove enters on the bar line.

**Processes.** A: kick and rim; then kick and snare. C: the contour.
D: drive returns, hers, small.

## 18. brownies (61 bars, 14:10–15:11)

Energy 3. Warmth, whimsy: the only comfort in the chapter. Warm, not
jaunty: slow, no bounce, nothing short and bright.

**Tracks.** 3: `clean`, the figure with a major third. 2: `line`, slow.
4: `far`, MASTS. 1: one dull tick. Voices: 6.

**Harmony and rhythm.** D. The narrator pauses at 14:09; on bar 1 the
figure enters as **D4 A4 F#5** (1–5–3), at speed, every measure, with a
little reverb (a small kind room). The bass, for once, goes somewhere
gentle: one note a phrase, **D2 D2 G2 D2 | D2 B1 G2 D2** (the fourth and
the sixth below: the only plagal motion in the piece). Over G the figure
is G3 D4 B4. No drums: the picking is the pulse.

MASTS on track 4, one mast per repair, each left to ring, closer than in
`hull`: D5 (bar 9), A5 (bar 19), E6 (bar 29). At bar 39, the fourth: a
soft **choked** note (begun and stopped within half a bar) with one dull
tick under it: "the fourth is beyond them".

From bar 45 the comfort is withdrawn gently: the figure's top note goes
back to E5 (bar 45), the bass stops going to G and stays on D (bar 49),
the reverb send comes down. Bars 57–61: the plain open figure in D, as it
was in `inventory`.

**Cues.** 14:10 bar 1: the F#. Bar 39 (placed): the fourth mast.

**Hands over.** The figure ends at bar 61 step 0; track 3 changes to
`chug`. The bass's D holds. Track 1 to `kit`.

**Processes.** B: D, with a subdominant. C: the figure's third note at
its kindest. E: a warm, small room.

## 19. wake (66 bars, 15:11–16:17)

Energy 5 twice, and two different grooves.

**Bars 1–38 (15:11–15:49).** Cornered, resolve forming. The groove of
`alone` bar 56, lasting now: track 3 `chug`, light drive, muted 16ths on
D2 with accents in fifths on CELL; kick and snare in half-time. Track 2
on CELL, D2, and in some measures its second hit is **Ab2**: the head of
the theme (1–b5), in the bass, under the guitar's unmoved D. First at
bars 9–10, then every fourth measure, then (from bar 25) every second.
The guitar never follows it.

**Bars 39–66 (15:49–16:17).** She rides the monolith's wake. On bar 39:

- The bass leaves CELL for **even 8ths on D2** (a motor), and its
  **delay send comes up**: with a 12-step echo the repeats fall between
  her notes, so half of the motion is not hers.
- The guitar's accents go: continuous muted 16ths, level.
- The kick moves to every bar line; the snare stays on step 8.

Same level, different kind: resolve is a pattern with holes in it; the
wake is continuous and partly borrowed. By design, when the delay is
taken away in `ignite` the motor is heard to be half as strong as it
seemed.

**Cues.** 15:11 bar 1: the groove. 15:49 bar 39: motor and delay.

**Sound.** Delay feedback up to about 44 for bars 39–66 (never above
56). The kick is not yet the `mouse` kick: softer.

**Hands over.** Motor, chugs, kit and delay continue into `cat`
unchanged: the change at 16:17 is underneath them.

**Processes.** A: half-time kit; kick on every bar. C: the head, hidden
in the bass. D: light drive, lasting. E: delay = the wake.

## 20. cat (50 bars, 16:17–17:07)

**Bars 1–30 (16:17–16:47, energy 6).** The Queen engineered it. Bitter
anger.

- Bar 1 step 0: **the bass drops from D to G.** The motor's 8ths are now
  on G1/G2 under the guitar's D chugs: her D is audibly the fifth of the
  Queen's note. The delay stays on it.
- From bar 5: **THRONE on the bass**, on its own **27-step cycle against
  her 16-step measures** (state `bass open`, driven, octave 2: G2, Ab2,
  Db3 sliding to G2), three cycles, growing. The motor is gone from the
  bass; the guitar keeps it. Cat and mouse: two metres at once.
- Her side does not react and hardens: the chug's accents return (fifths
  on CELL), its mute comes half off and its drive up over bars 5–24; the
  snare moves to step 4 of every bar (full time) at bar 9. Anger is the
  groove getting harder, not louder chords.

**Bars 31–50 (16:47–17:07, energy 5).** The stench remembered. She is
thrown back.

- Bar 31 step 0: guitar and kit **stop**. THRONE's cycle is cut off with
  them. **SWISH** (the 3:13 shape), quiet, into the delay. Under it the
  bass alone, one muted G2 on each of CELL's hits (bars 31–32), so the
  band has not stopped.
- Bar 33: **the `kneeling` groove**, as it was at 0:31: muted 16ths on G
  with accents in fifths, the heartbeat for a kick, the soft snare. The G
  round: G G Ab G G (bars 33–42). The band is back on its knees in her
  hall, in her key, with the delay on everything (memory).
- Bar 43 (16:59, "throw her back"): the round reaches **Db**, and falls
  to **G** at bar 45: **VERDICT**, on bass and guitar as at 0:43, and on
  track 4 `far` two octaves up (Db4, then G3), soft, the delay answering.
- Bars 47–50: the groove thins on G (snare out, then accents) and stops
  at bar 50 step 0. Delay send to 0 and feedback down by bar 50.

**Cues.** 16:17 bar 1: G under D. 16:47 bar 31: stop, SWISH. 16:59 bar
43: VERDICT.

**Hands over.** A bar of the bass's G dying. Everything dry. Track 3
stays `chug`.

**Processes.** A: full time; then the heartbeat again. B: G shown beneath
D, then G alone. C: her groove against THRONE. D: the mute half off; the
Queen's drive, on the bass, for the last time. E: memory = delay.

## 21. ignite (56 bars, 17:07–18:03)

**Bars 1–17 (17:07–17:24, energy 4).** "It was true." Back in D, dry, no
delay: the wake and the memory are gone and what is left is small and
exact. Layers, each added on a bar line:

| Bar | Added |
|---|---|
| 1 | Track 3 `chug`, no drive: muted 8ths on D3, accents on CELL, alone |
| 5 | Track 1: CELL as dry ticks (the winch clicks) |
| 9 | Track 2: `bass muted`, CELL on D2 ("precision") |
| 13 | Kick on the measure; the guitar drops to D2 and its accents become fifths; a little drive ("engineering") |

The level climbs from the ladder's 3 to 5. The pride is in the order: one
thing at a time, each exactly placed.

**Bars 18–26 (17:24–17:33, energy 7).** "Show the old bat what a weak
witch could do." Bar 18 step 0: **the head of MOUSE, loud, in D**:
measure 1 of the riff (D ↗ Ab, G), bass in octave 1 to 2, track 3 in
driven fifths (D2+A2, Ab2+Eb3, G2+D3) with 16th chugs between the hits,
kick on every bar line and snare on step 4. Track 3's drive, FM depth and
filter go to their `riff` values by `set` half a step before, not by a
ramp. Measure 1 four times (bars 18–25) and begun a fifth time: it never
reaches measure 2. **Bar 26 step 4: cut off dead**, a beat before the row
ends (anticipated on purpose: the stop must be felt before the narrator
turns to the course change). Not the peak: one measure only, key of D, no
hats, no lead, nine bars.

**Bars 27–56 (17:33–18:03, energy 5).** Course change, out of the wake.
Cold calculation.

- Bar 27 step 0, after half a bar of nothing: the groove again, **cold**:
  track 3 `chug` (drive back down), muted 8ths on D2, straight, no
  accents; the bass in long plain notes, restruck every phrase, in octave
  2; a kick on each measure; **a tick on every bar line** (the clock
  again). No snare.
- **Bar 49 (17:55): the rigging drops to C.** Bass and chug move D → C on
  the bar line. **Bar 53 (17:59): C → B** (placed: the outline says only
  "C, then B" before 18:03). The bass is D2 → C2 → **B1** (B0 is under
  the mix's low-cut). Track 4 `far` doubles the fall quietly two octaves
  up: TEARS, augmented.
- Bars 53–56: four bars of the riff's own muted chugs on B, the tick on
  each bar. **No swell, no fill, no pickup into 18:03.**

**Cues.** 17:07 bar 1. 17:24 bar 18 step 0: the head. Bar 26 step 4: cut
(anticipated by a beat, on purpose). 17:33 bar 27. 17:55 bar 49: C.
17:59 bar 53: B.

**Hands over.** Chugs on B and the tick run to the boundary. Track 3 is
set for the riff, track 4 for `lead`, track 1 for the kit; reverb sends
low.

**Processes.** A: ticks, kick, kit, clock. B: D → C → B. C: the head,
alone. D: the open drive, hers, for nine bars. E: dry.

## 22. mouse (41 bars, 18:03–18:44)

The second peak: Amelia's, controlled, complete.

**Tracks.** 1: `kit`. 2: `bass open`, MOUSE in octave 1. 3: `riff`, MOUSE
in driven fifths, octave 2, chugs between hits. 4: `lead`. Voices: 7 at
most. Keep amp releases short.

**Harmony and rhythm.** B. **MOUSE complete, for the first time: B↗F, E |
D, C, B**, one phrase per statement, **eight statements in bars 1–32**,
in four stages of 8 bars. Kick, snare and driven fifths have been heard
before. What has not: both measures of the theme, its key, and each
stage's addition.

| Bars | Time | Drums | Riff | Lead | New |
|---|---|---|---|---|---|
| 1–8 | 18:03–18:11 | Half-time: kick on each measure's first bar line, snare on step 8 | Hits open and driven on CELL, chugs muted | none | The whole theme, in B |
| 9–16 | 18:11–18:19 | Full time: kick on every bar line, snare on step 4 | The mute comes off the chugs too | none | Speed |
| 17–24 | 18:19–18:27 | As before, plus 16th **hats** | Open | Doubles the six theme notes two octaves up, short | Brightness; the theme on top |
| 25–32 | 18:27–18:35 | **Double kick**: 16ths under the chugs, snare on step 4 | Open | Holds F#8 (the squeal `instruments.md` measured) with vibrato and a slow upward bend through the last phrase | Density; the held note |

All of it **dry and centred**. Compare `flood`: the same level, opposite
in everything. Measured in the audition: stages 2 and 3 at −17.4 and
−17.2, speech band −26.0 and −25.2, peaks −6.6. Stage 4 was measured only
at an earlier, hotter level: expect a peak near −5.5 and check it.

**Bars 33–41 (18:35–18:44, energy 6 → 4).** "…but that conflict was at
least two days away." Bar 33 step 0: one last B (bass, fifths with the
octave: B2+F#3+B3, kick) and **the kit stops on it**. The chord rings
and its drive is ramped out over six bars with the filter left open, so
it turns from saw-edged to clean while it fades and stays in the band.
From bar 35 a soft kick on each bar line under it, alone: the riff is put
down, not ended, and the pulse goes on. The chord ends at bar 40.

**Cues.** 18:03 bar 1 step 0: the riff. 18:11, 18:19, 18:27: the stages.
18:35 bar 33: the stop.

**Hands over.** Bass B1 held; soft kick; track 3 to `chug`, with no
drive.

**Processes.** A: the kit at full weight; hats and double kick, here
only. B: B. C: complete. D: drive at maximum, hers; then taken out for
good. E: the driest loud music in the piece.

## 23. orbit (45 bars, 18:44–19:29)

Energy 4 twice.

**Bars 1–37 (18:44–19:21).** The monolith recedes; tense calculation.
**Half the riff, without the drive**: track 3 `chug`, clean, muted 8ths
on B2 with single-note accents on CELL carrying MOUSE's **first measure
only** (B, F, E), every measure: the tail is missing again. The bass
doubles the three notes. Kick on each measure, **a tick on step 8**
where the snare was. At bar 9, for six bars, a quiet held G2 on track 4
`far`, low, in the reverb (the Queen, receding: against B it is only a
sixth). From bar 21 the calculation thins it: the accents every second
measure, then (bar 29) the chugs between them gone, leaving three notes
and a kick. Tense by regularity, not by dissonance. Track 3 stops at bar
37 step 4 and changes to `clean`.

**Bars 38–45 (19:21–19:29).** "Uncertain death was a slight improvement
over all other options." **The riff's bass line and a clock.** Track 2
alone plays the first measure (B2, F3, E3 on CELL), bright; **one tick on
every bar line**, eight of them; track 3 `clean` picks B3+F#4 together on
the first step of each measure, softly. The last tick of the piece is at
bar 45.

**Cues.** 18:44 bar 1. 19:21 bar 38: bass line and tick.

**Hands over.** Track 3 clean, the bass on B2. No pulse after bar 45.

**Processes.** A: ends here, as a clock. B: B. C: the theme falls back to
its first measure.

## 24. book (40 bars, 19:29–20:09)

**Bars 1–18 (19:29–19:47, energy 2).** Regret; tears floating in the
witch pit. Track 3 `clean`: the figure with its third note missing, **B3
on step 0, F#4 on step 6**, every measure, in a wide reverb again. Track
2 `line`: the coda round, a phrase each, **B2 G2 A2 B2** (bars 1–16),
then B2. The Queen's G, in Amelia's key, is one soft chord among four.
No track 1. **TEARS at bar 11 (19:39): D5, C5 (bar 13), B4 (bar 15)**, in
the gap the figure leaves: the cadence of the riff, clean and slow, as it
was at 2:28. The bass ends at bar 18.

**Bars 19–21 (19:47–19:50, energy 2).** "It had started so innocently
with a book." The figure's two notes go on, alone, once a measure (bars
19 and 21), with nothing under them. The voice is speaking, so this row
is measured: the two notes and their reverb must hold the speech band at
−34 or more through the three bars; if they do not, play them in every
bar (19, 20, 21) and not only on the measure. Nothing new begins.

**Bars 22–40 (19:50–20:09, no narration, energy 1 to 3).** The only place
with no voice, and the only place the theme is played as a melody.
Track 4, `far` but closer and nearly dry: **MOUSE at quarter speed**,
each note where CELL puts it, times four:

| Bar | 23 | 26 | 28 | 31 | 34 | (36) |
|---|---|---|---|---|---|---|
| Time | 19:51 | 19:54 | 19:56 | 19:59 | 20:02 | 20:04 |
| Note | B3 | F4 | E4 | D4 | C4 | *B, not played* |

Under it track 3 picks its two notes (B3, F#4) once, softly, at bar 23
and once at bar 31, the start of each of the theme's measures, and not at
bar 36. The C4 is held to about bar 38. The last note is withheld: the
listener, who heard the riff end on B eight times, supplies it. Level no
higher than the ladder's 3. Silence by bar 40; the tail is reverb only.

**Cues.** 19:39 bar 11: TEARS. 19:47 bar 19: the figure alone. 19:50 bar
22: the voice ends. 19:51 bar 23: the theme.

**Processes.** B: the floor is taken away at last. C: the tail; then the
theme, alone, one note short. E: wide for the tears, close for the last
line.

---

## Read through as a listener

With the narrator speaking, minute by minute:

**0:00–0:58.** A clean guitar picks three notes and a pickup under the
title, a bass moves under it, and it stops for the chapter heading. A
hit; then the same rhythm muted and heavy with a heartbeat. The figure
repeats from the first bar, so there is nothing to follow after the
second time round; the hit at 0:25 is under four words and a pause.

**0:58–1:54.** The wall. The loudest minute under continuous speech, and
now with a kit under it. The risk is the speech band (a snare adds to
it); it is measured at the ladder's limit and the composer has the
wall's filter to pull.

**1:54–5:33.** Five different quiet-to-loud things, not one drone: the
figure stuck, a one-note chug with a growl, one guitar and then a march,
Iris's riff, a pacing groove that ends in two bare notes and a collapse.
The TEARS line comes three times and each time the band makes room for
it. The march and the riff are the two places that could pull the ear;
both are one idea repeated.

**5:33–11:49.** Six minutes with no drive. The danger was monotony, and
is now the opposite: a clean arpeggio is easy to make too pretty. So the
figure is slow in `hull`, runs only in `sails` (43 seconds), limps, turns
into a dry work pattern, thins to two notes for the clock, and gives way
to held chords. Each section changes the picking's speed or kind, and
none adds a tune.

**11:49–15:11.** A muted guitar on one note for 42 seconds, on purpose;
then the only progression on her side, which hangs and resolves into the
first drive; then warmth.

**15:11–18:03.** The only stretch that builds, interrupted twice (16:47,
17:33). At 16:47 the piece returns to the 0:31 groove, which the listener
last heard sixteen minutes earlier.

**18:03–18:44.** The riff, 32 seconds, four stages.

**18:44–20:13.** Half the riff, its bass line and a clock, two notes and
three tears, two notes alone under the last line, five notes with no one
speaking.

Changed after the read-through: `hull` first had the figure at full
speed with a kick (it then had nothing to give `sails`; now it is at half
speed with no drums); `whisper` first walked the round (now frozen on one
note, so that the walking in `verdict` is the Queen pacing); the last
line first had a held chord under it (a clean note does not hold three
seconds at a measurable level; the figure simply goes on); `grit` first
had a moving bass (it is stubborn; the movement is saved for `alone`).
