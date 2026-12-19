# Slack Water: progress

## 2026-12-19, concept and arrangement

**What this stage did.** Wrote `concept.md`, `arrangement.md` and
`arrangement.json`. No notes, no sounds, no recordings: nothing in those
files has been measured or heard.

The plan in one paragraph: "Slack Water", 120 bpm, G with a contested sixth
degree (Eb in the first half, E in the second). Seven sections of 12, 16,
20, 10, 24, 16 and 8 bars plus 4 bars of tail, 3:40. A five-note motif is
played by track 2 from the first bar, as noise ticks that slowly become
tuned; only four of its notes are heard until bar 59, where the fifth (E)
arrives together with the returning kick, the 12-step cell locks to the
bar, and the pad's moving voice rises a whole tone instead of a semitone.

**What I am unsure about.**

- Whether track 2 can travel from noise to a tuned mallet by automation
  alone, smoothly, at the pitches G4 to E5. The whole of process A rests on
  it. `concept.md` ("Risks") gives two fallbacks. Palette stage: test this
  first, before designing anything else.
- Whether delay echoes are loud enough to carry a rhythm (README: about 30
  dB below the dry note). The fallback is quiet played notes.
- Whether one track can be both a kick and a sub thud by moving
  `lfo1_depth` between 76 and 64, and whether the step 10 note reads as a
  bass note when it shares the kick's sound. If the pitch drop makes F, Bb
  and C at step 10 indistinct, lengthen `amp_decay` or lower the drop depth.
- The piece is short for seven sections. `slack` at 10 bars (20 seconds) is
  the one to lengthen first if a listener finds the stop too brief; adding
  bars there in multiples of 3 keeps the half-speed motif crossing into
  `turn` the same way. The total may grow by up to 10 bars and stay under
  4 minutes.
- Voice counts in `eddies` and `turn` are 8 on paper. The plans say how to
  hold them to 7; the build's voice estimate decides.

**What the next stage should know.**

- The section lengths carry arithmetic. The 12-step cell starts at
  `current` bar 1 and must reach phase 0 at `slack` bar 1: `current` +
  `eddies` = 576 steps = 48 cells. The 20-step accent cycle fits `eddies`
  exactly 16 times. If either length changes, redo this and update
  `concept.md` process C.
- Motifs to write in `common.py`, as named in `concept.md`: `tide` (five
  notes, 16-step cell, plus the four-note 12-step form), `ebb`, `heartbeat`,
  the pad voicings P0 to P4, and a helper for the pad's "breath" that holds
  G4 and A4 and restrikes only the moving voice.
- The audition should include: track 2 at noise, halfway and tuned, playing
  the same four notes; track 1 as thud and as kick; the pad on P1, P2, P3
  with a swell; the lone E6 over P2 and over P4; one track 4 note with its
  echoes at 3 and 6 steps.
- Automation that spans sections (process A across `current` and `eddies`,
  track 1's `lfo1_depth` across `turn` and `open`) is written as two
  gestures that meet at the boundary, never as one gesture crossing it.

## 2026-12-19, sounds and motifs (palette)

**What this stage did.** Designed the four sounds by experiment on the
Digitone (six test recordings, then five takes of the audition), wrote the
motifs and helpers in `common.py`, the audition in `audition.py`, and
`instruments.md` and `motifs.md`. `./compose.py build slack-water` prints no
PROBLEM lines. The final audition take: peak -13.1 dBFS, no flat-topped
runs, no clipping; the only clicks listed are the onsets of track 2's noise
ticks.

**For the listener: what is in `previews/audition.wav`** (20 bars, 40
seconds, then the reverb tail). It is quiet on purpose (see below): turn it
up about 10 dB.

| Time | Bars | What |
|---|---|---|
| 0:00 | 1-2 | Track 1 as the sub thud. Two hits per bar; the second is G in bar 1 and F in bar 2 |
| 0:04 | 3-4 | The same track as the kick, four beats with the off-beat note still inside. In bar 4 that note is C |
| 0:08 | 5-8 | Track 2 plays the motif four times. Bar 5 is noise ticks; over bars 6 and 7 they turn into a tuned sound; bar 8 is the whole five-note tune |
| 0:16 | 9-12 | The pad: two held notes and a low voice that steps D, Eb, Eb, E, brightening and settling once (bars 10-11) while its filter opens. A quiet high E from track 4 at the end of bar 10, against the Eb |
| 0:24 | 13-14 | Track 4 nearer: one note and its two echoes, then a falling four-note answer |
| 0:28 | 15-18 | Everything together, as at the peak of the piece |
| 0:36 | 19-20 | The ending: thud, a wide chord, the tune once quietly, the high E again, long reverb |

What to listen for, in the order I am least sure of them:

1. **Bars 5 to 8: does the tick turn into the tune gradually?** Measured,
   the share of energy at the note's pitch rises evenly and the peak level
   stays within 3 dB. Whether it sounds like one thing changing, or like a
   noise and a tone played together with one fading out, measurements
   cannot say. The whole piece rests on this.
2. **Is the tuned sound of bar 8 a sound you want to hear a tune on for two
   minutes?** By design a hollow mallet (odd harmonics, bright only in the
   attack). It may be too plain or too hard.
3. **Bars 5 and 19: are the noise ticks audible but not harsh?** They are
   very short (peak -21 dBFS but RMS 7 dB below the tuned notes) and sit
   around 10 kHz.
4. **Bars 3-4 and 15-18: is it a kick, and is it strong enough against the
   rest?** It peaks about 3 dB above the tuned notes and 2 to 6 dB above
   the pad. Can you hear the off-beat note change to C in bars 4, 15, 16?
5. **Bar 10 and bar 19: can the high E be heard at all, and does it sound
   wrong in bar 10 and right in bar 19?** Its level against the pad was not
   measured.
6. **Bar 13: do the echoes read as a rhythm (long, long, short)?** Measured
   2 and 8 dB below the note.
7. **Bars 9 to 12: is the pad's attack too slow, and is the swell in bars
   10-11 noticeable?** Measured: about a second to full level; the swell
   raises the band above 2 kHz by 19 dB and gives it back.
8. **Overall balance in bars 15 to 18**, and whether the ending is as open
   as the start is closed.

**What changed in the plan, and why.**

- Process A is a crossfade, not a detuning. The concept's first idea
  (`patches.HAT` with feedback and operator levels turned down) measured 26
  dB quieter at the noise end and changed to a pitch in one jump. Track 2
  now has a noise output and a tuned output that do not affect each other,
  and `mix` crossfades them. `concept.md` (track table, risks) and
  `arrangement.md` (parameter table) are updated.
- The pad's swell is `a_level` (45 to 85), not `b_level`, which had a
  near-silent point in the middle of its range. Both plan files updated.
- Echoes are loud (2 dB below the note at `delay_send` 70), so the
  fallback of playing them as ghost notes is not needed.
- Peak target lowered from -3 dBFS to about -13.5 dBFS (`concept.md`),
  because of the flat-top check described under "Harness wishes".
- `arrangement.json`: `audition_bars` is 20 (was 16).

**What I am unsure about** beyond the listening points above.

- The level rule is tight. The audition's busiest bars peak at -13.5 dBFS
  with no flat-topped runs in three takes; at -12.3 there were 3. `turn`
  must not be louder than those bars.
- Voices: those bars are estimated at 8 of 8. `instruments.md` says where
  one can be saved.
- `pattern_volume` set in `s.fx()` measured as doing nothing, while set by
  automation it works. I do not know why. `common.pin_levels(sec)` works
  around it and **the first section must call it**.
- Not tested: `delay_width` off centre, `delay_feedback` above 40,
  `reverb_mix` above 100, track 2's longest decay in the long reverb, and
  the 12-step cell over many bars. Preview those when first used.
- `lfo1_depth` was measured only at 64, 70 and 76, and the thud-to-kick
  change was heard by nobody. The ramp over eight bars in `current` is the
  place a listener should check.

**What the next stage should know.**

- Read `instruments.md` "Level" before writing track 1. Use
  `tools/flat.py` on each preview.
- Everything is in `common.py`: `TIDE5`, `TIDE4`, `EBB`, `FLOW`,
  `heartbeat(low)`, `kick(low)`, `P0` to `P4`, `HELD`, `breath`, `swell`,
  `LONE_E`, `tick_process`, `tick_at`, the states `KICK_ON`, `THUD_ON`,
  `VOICE_FAR`, `VOICE_MID`, `VOICE_NEAR`, and `pin_levels`.
- Process A across two sections: `current` calls
  `tick_process(sec, 0, 1/3, 0, sec.steps)` and `eddies`
  `tick_process(sec, 1/3, 1, 0, sec.bar(17))`. The two meet exactly because
  both take their values from `tick_at`.
- Track 2 starts with `delay_send` 20 and `reverb_send` 10, track 3 with
  `reverb_send` 30, track 4 with `reverb_send` 127: `sluice` is dry but not
  dead. Lower them in `sluice` if a preview shows too much room.
- Change track 1's state (`KICK_ON`, `THUD_ON`) slowly or in silence:
  moving `drive` under a ringing note lifted its tail by 2.5 dB.
- Notes in a recording arrive about half a step before the grid the side
  file implies; `tools/win.py` windows should start half a step early.

## 2026-12-19, sounds and motifs, second attempt: levels only

**What this stage did.** The listener approved the sounds and motifs and
asked only for more level: busiest bars of the audition peaking between -8
and -5 dBFS, balance unchanged. Nothing else was touched: no notes, no
motifs, no sound parameter other than `volume`, no effect other than
`pattern_volume`. `audition.py` is unchanged. Two audition runs were used
of the three allowed. `./compose.py build slack-water` prints no PROBLEM lines.

- `pattern_volume` 96 to 127 (its maximum), still set by `pin_levels`.
- Track volumes, every state, times about 1.167: track 1 108 to 126; track
  2 100 to 117 (noise) and 70 to 82 (tone); track 3 62 to 72; track 4 far,
  mid, near 66, 72, 80 to 77, 84, 93.

**Measured, final take** (`previews/audition.wav`): whole-file peak -5.8
dBFS, RMS -24.0. Bars 15 to 18 (everything together) peak at -6.6, -6.3,
-7.4 and -7.3 dBFS. No flat-topped samples reported. Against the first
attempt's take, bar by bar, RMS rose 7.1 to 7.7 dB where track 1 is alone,
7.3 to 7.8 where track 2 is alone, 7.3 to 7.5 for the pad, 7.7 for track 4
(one bar), and 7.7 to 7.9 in the busiest bars: the balance is the same
within about half a dB, by measurement. Nobody has heard this take.

**For the listener.** The timetable of the audition in the entry above
still holds; ignore its "turn it up about 10 dB". The eight things to
listen for are the same. One addition: at this level, is anything
unpleasantly sharp about the noise ticks in bars 5 and 6? Their peaks (-12
dBFS in bar 5) are now the loudest thing outside the busiest bars, by
measurement, though their RMS is the lowest in the audition.

**What I am unsure about.**

- The analyzer lists 23 clicks where the first attempt's take had 7. Its
  click test is an absolute jump between samples, so a louder recording of
  the same noise ticks crosses it more often, and the eight positions it
  prints are all tick onsets in bars 4 to 6 (the motif's steps 0, 3, 6, 8).
  It prints only the first eight; I could not list the other fifteen (the
  tools that would were not permitted to run in this session), so I have
  not confirmed that none of them is outside the tick bars. The section
  stages should look at the click list of their first previews, above all
  where track 1 changes state and where the pad's chorus send moves.
- Track 4's level rests on one comparable bar (13). If the lone E6 or the
  echoes seem to have moved against the pad, that is where to look.
- The square-law guess for track `volume` came out as predicted for all
  four tracks at these values (predicted +7.6 dB in total, measured 7.1 to
  7.9). It is not checked at low values.
- There is no level control left to raise: see below.

**What the next stage should know.**

- Level target: busiest bars peak between -8 and -5 dBFS, nothing above
  -5. `concept.md` and `instruments.md` ("Level") say so now. `turn` bars 9
  to 16 should measure like the audition's bars 15 to 18 (peak about -7,
  RMS about -18).
- `pattern_volume` is at 127 and track 1's `volume` at 126, so the mix
  cannot be made louder as a whole. The audition's busiest bars have 1.3 dB
  to spare below -5 dBFS. Anything a section adds on top of that texture
  (a reverb and delay swell, higher `delay_feedback`, the shimmer octave on
  track 2, which measured 3 to 6 dB louder) has to be paid for with
  velocities or sends in that passage.
- Absolute levels in `instruments.md` marked "at the earlier level" are
  about 7.5 dB below what the same thing measures now.
- `tools/flat.py` and the rule about keeping track 1 under -13.5 dBFS (in
  the entry above) are obsolete; the analyzer fault is fixed.
- Everything else in "What the next stage should know" in the entry above
  still holds, including: the first section must call
  `common.pin_levels(sec)`.

## 2026-12-19, section 1, `sluice`

**What this stage did.** Wrote `sections/01_sluice.py` (12 bars) and
`continuity.md`. `./compose.py build slack-water` prints no PROBLEM lines; voices
up to 6 of 8. Two previews were recorded; the second is
`previews/sluice.wav`.

The section, by design, in three four-bar phrases: the room (thud alone in
bar 1, one tick per bar, then two; pad enters in bar 3), the figure (three
ticks, then all four from bar 7, with the dark chord, F in the bass and the
first lone E), the lesson (the complete figure in every bar from 7 to 12,
the second lone E, a small pad swell in bars 11-12; bars 11 and 12 alike).
Slow lines: the thud's and the ticks' velocities rise to bar 9, the pad's
filter opens 62 to 70 from bar 3 to the last step, and track 2's
`delay_send` falls from 36 to 20 over bars 3-6.

**Changes to the plan** (`arrangement.md`, section 1, is updated to match).

- Bar 1 has no tick: the piece begins with the thud alone, as the plan's
  "Inherits" line asked, and the first tick is on the downbeat of bar 2.
  The plan's track list had ticks from bar 1.
- Track 2's `delay_send` starts at 36 and returns to its `common.py` value
  of 20 by bar 7. Reason: an echo is 3 steps, so one tick on step 0 has
  echoes on steps 3 and 6, the places the next ticks will be played. The
  echoes sketch the figure before it is played and step back as the played
  ticks arrive. Nothing later depends on it: it is at 20 and at rest from
  bar 7.
- Two ghost ticks (bar 8 step 11, bar 10 step 14) sit where echoes of the
  D5 tick fall. Step 12 is never played by track 2 in this section.
- The held G4 and A4 of the pad end one step before `current` bar 4
  (`HELD_INTO_CURRENT` in the section file), the first place the plan
  allows a restrike.

**Measured** (second take). Section peak -10.7 dBFS, RMS -25.1. RMS per bar
rises without a step back of more than 0.3 dB from -28.4 (bar 1) to -23.3
(bar 12). Against the audition's busiest bars (RMS about -18, peak about
-6.5) the last bars are 5 to 6 dB lower in RMS and about 4 dB lower in
peak. The pad's entry shows in the mid band (-8.3 in bar 2, 8.8 in bar 3,
14.5 by bar 12); the ticks in the high and air bands, which step up with
each added onset; the thud in the low band from bar 1, 1.5 dB lower in
bars 6 and 10 where the limp is softened on purpose. No flat-topped
samples, no silent bars, stereo within 0.2 dB of centre. The analyzer
lists 36 clicks; the eight it prints are all at tick onsets (bar 2 step 0,
bar 3 steps 0 and 6, and so on), and 36 is exactly the number of ticks played
(34 plus two ghosts), but I could not list the rest to confirm each one.

**What I am unsure about.**

- **The lone E was not measured.** `tools/win.py` was not permitted to run
  in this session, and the bar table cannot separate E6 (1318 Hz, in the
  mid band) from the pad restriking on Eb in the same bars. Whether it can
  be heard at all against the pad, at velocities 56 and 62, is unknown.
  The listener after `current` should check bars 7-8 and 11-12 (0:13 and
  0:21).
- **Peaks are high for a section of energy 2.** They are the noise ticks,
  which are short: RMS says the section is quiet, the peak says it is 4 dB
  under the piece's loudest bars. Lowering tick velocities from 0.74-0.95
  of the motif's to 0.62-0.82 lowered the section peak by only 1 dB and the
  high band by 0.2 dB, so velocity is a weak control for the noise output
  (the palette measured velocity on a sine). The control that would work is
  track 2's `volume`, which belongs to process A and which I left alone. If
  the ticks are too forward in the first minute, `tick_at(0)`'s volume of
  117 is the thing to lower, in `common.py`.
- Whether the echoes at `delay_send` 36 read as the figure in bars 2-4 or
  only as blur. Not measurable from the bar table.
- Whether a pad at `filter_freq` 62 to 70 is audible on small speakers: it
  is in the mid band, measured, but 5 dB below where it ends.

**What the next stage should know.**

- `continuity.md` has the exact state. No gesture of `sluice` crosses the
  boundary; every process parameter of tracks 1 and 2 is at its starting
  value.
- Do not strike G4 or A4 on track 3 before `current` local step 47.
- Track 3 `filter_freq` is at 70, `a_level` at rest at 45.
- Because velocity barely moves the noise ticks, "let the D5 be the loudest
  tick" in `current` may not be audible while the sound is still noise; it
  should become so as process A brings the tone in.

## 2026-12-19, section 2, `current`

**What this stage did.** Wrote `sections/02_current.py` (16 bars) and the
"State at the end of `current`" entry in `continuity.md`. `./compose.py
build slack-water` prints no PROBLEM lines; voices up to 7 of 8. Three previews
were recorded: the section at the first draft's level, bars 1 to 28 after
the revision (`previews/bars-1-28.wav`), and the section again so that
`previews/current.wav` matches the final score.

The section, by design: eight bars of build, eight of plateau.

- Bars 1-4: the thud gains a beat on step 8 (soft, growing) and the tick
  figure becomes a 12-step cell, so its first unexpected tick is on step 12
  of bar 1, a step `sluice` kept empty. Pad P1 x3, P2; the held G4 and A4
  are struck again at bar 4.
- Bars 5-8: beats 2 and 4 enter under 1 and 3 and rise; `lfo1_depth`,
  `drive` and `amp_decay` reach their kick values at bar 9 on one line each
  from bar 1.
- Bars 9-16: nothing new. Two ticks left out (bar 10, bar 14), two ghost
  ticks, two ghost kicks on step 14 (bars 11, 14), swells a little larger
  in each dark bar (58, 63, 67, 71). Bar 16 has no beat 4.
- Across the whole section: process A from 0 to 1/3, pad filter 70 to 78,
  `reverb_decay` 62 to 70, track 2 `reverb_send` 10 to 18.
- The cell starts on a downbeat in bars 1, 4, 7, 10, 13, 16; the G4 of
  those cells is leaned on (+8). Cell and harmony coincide at bars 4 and
  16, as planned.

**Changes to the plan** (`arrangement.md`, section 2 and the parameter
table, are updated).

- **The kick is played about 14 velocity units below `common.kick`, and
  `drive` stops at 70, not 90.** The first take, with the motif file's
  velocities and `drive` 90, measured RMS -19.6 dBFS in bars 9-16 with
  peaks to -6.9: within 1.5 dB of the audition's busiest bars, which is the
  level planned for `turn` (energy 8), in a section of energy 4. After the
  change the plateau is at -20.8. `eddies` and `turn` have the velocities
  and the last 20 of `drive` to add.
- "Reverb mix up slightly" is done with `reverb_decay` and track 2's
  `reverb_send`: `reverb_mix` is already 100 in `common.py` and above that
  is untested.
- The pad's first D4 is released four steps early (bar 3 step 12). With it
  held to the bar line the restrike at bar 4 was estimated at 8 of 8
  voices; now 7.
- The held G4 and A4 are struck again at bar 4 (the plan allowed it) and
  end one step before `eddies` bar 3.

**Measured** (final takes). RMS per bar: -23.4 in bar 1, equal to
`sluice`'s last bar, then rising every bar to -20.8 at bar 9 and flat
within 0.2 dB to bar 15; -21.1 in bar 16. So: continuous at the boundary,
3.6 dB above `sluice` as a section (-21.5 against -25.1), about 2.5 dB
below the audition's busiest bars. Section peak -7.5 dBFS on one take and
-7.1 on the other, each in a single bar (bar 12 on one, bar 6 on the
other); most bars of the plateau peak between -9.1 and -8.0. Low band up 4
dB over bars 1-9 (kick forming), mid band steady. Stereo centred. No flat
tops reported. Clicks: 122 for bars 1 to 28 and 94 for the section with
its two bars of lead-in; the score has exactly 122 and 94 ticks in those
ranges, so by count nothing clicks at the pad restrike or while track 1
changes state. Only the first eight positions are printed, so that is an
inference from the count.

**What I am unsure about.**

- **Peaks against energy.** Peak level here (-7 to -9) is already inside
  the -8 to -5 window meant for the busiest bars of the piece, although RMS
  says the section is in its place. The peaks are noise ticks landing on
  kicks, and they move from bar to bar between takes. Velocity barely
  changes the noise tick (measured in `sluice`); the control is track 2's
  `volume` in `tick_at(0)`, which the listener approved, so I left it.
  Process A lowers it from here on (117 at the start of this section, 105
  at the end, 82 by `eddies` bar 16). If `eddies` peaks above -5 early on,
  that is where to look.
- **The high and air columns are not reliable for this section.** They
  swing by 9 dB with a period of three bars (about 9, 0, 5). The analyzer
  takes six short windows per bar, and the ticks are short: in the bars
  where the cell starts on the downbeat a window catches a tick, in the
  next it does not. The swing follows the cell's phase exactly and the
  bars' peaks do not, so I read it as sampling, not as ticks going
  missing; I could not check single ticks (`tools/win.py` was not
  permitted to run).
- **Process A was not measured here.** By the palette's measurement
  t = 1/3 is about 0.14 of the energy at the note's pitch. Whether pitch is
  "a suspicion" by bar 16 is for the listener.
- **The restrike at bar 4.** Measured as a 1.4 dB dip in the mid band for
  one bar. By design it is covered by the Eb's entry and the swell; whether
  it is heard as a seam is for the listener (0:30).
- **The thud-to-kick change** (0:24 to 0:40) has still been heard by
  nobody, and `lfo1_depth` between 64 and 76 was measured only at 70.
- Whether the slipping cell reads as the figure from `sluice` displaced, or
  as a new irregular pattern. The lean on the G4 at the meeting bars is
  there to help, but velocity is a weak control while the sound is noise.
- Whether eight bars with so little change (9-16) hold. The plan asks for
  them.

**For the listener** (bars 1 to 28, 0:00 to 0:56). 0:24: does the figure
begin to slip without a jolt? 0:24 to 0:40: does the thud become a kick
gradually? 0:30: is there a seam in the pad? 0:40 to 0:56: is the groove
worth staying in, and is the kick strong enough against the ticks at this
deliberately held-back level? 0:55: is the missing beat noticed? And still
from `sluice`: can the high E be heard at 0:13 and 0:21?

**What the next stage should know.**

- `continuity.md` has the exact state, including the cell's phase: `eddies`
  begins 4 steps into cell 21, so its first ticks are A4 on step 2 and D5
  on step 4, and cell 22 starts on step 8.
- Do not strike G4 or A4 on track 3 before `eddies` local step 31.
- A section preview does not sound notes struck before its lead-in, so the
  pad's held pair is missing from the first bars of `--section` previews
  (here bars 1-3: mid band 9.4 instead of 13.8). Use `--bars` from the bar
  where the pair was struck (song bar 16) when the pad's level matters.
- Track 1 has room: velocities 98, 88, 94, 88 and `drive` 70. Raise them
  gradually.
- Process A: `tick_process(sec, 1/3, 1, 0, sec.bar(17))`. All five lines
  end on `current`'s last step, and a gesture may begin on the step where
  the previous one ends (checked in `score.py`: only an earlier start is
  an overlap).

## 2026-12-19, section 3, `eddies`

**What this stage did.** Wrote `sections/03_eddies.py` (20 bars), the
"State at the end of `eddies`" entry in `continuity.md`, and three small
tools. `./compose.py build slack-water` prints no PROBLEM lines; voices up to 7
of 8. Three previews were recorded: the section (first draft), bars 16 to
48 (`previews/bars-16-48.wav`, with the pad's held notes sounding and the
boundary with `current`), and the section again so that
`previews/eddies.wav` matches the final score.

The section, by design: a build of 16 bars in four phrases and a 4-bar
extension in which it lets go.

- Three cycles: the 12-step tick cell (continued from 4 steps into cell
  21, ending cell 47 on the last step), the 16-step kick (unvaried to bar
  18), and a 20-step accent pattern over the ticks' velocities (+14, -10,
  -2, +8, -16 by beat; faded in over bars 1-8). They start together once,
  at bar 6 step 0, and track 4 marks it.
- Track 4 returns after 16 bars of silence, at mid-distance and a little
  right: D5 alone (bar 3), D5 C5 (bar 6), C5 (bar 8), D5 C5 A4 (bar 11),
  the whole "ebb" (bars 13-14), "ebb" at half speed (bars 15-17), and D5 at
  bar 20 step 12 held into `slack`. In bar 11 the tick cell leaves out its
  own D5 on the downbeat and track 4 plays it.
- Harmony P1 P1 P2 P2 with the bass's step 10 on G, Bb, F, F; the fourth
  time the Eb is not taken back (one Eb4 from bar 15 to the end).
- Process A completes at bar 17 on the lines `current` began.
- Bars 17-20: the kick softens, drops beats 2 and 4 (bar 19), then
  everything but the downbeat (bar 20); the pad's swell half closes, opens
  to 82 in bar 19 and closes on the last steps; track 2's `delay_send`
  rises from 30 to 48.

**Changes to the plan** (`arrangement.md` section 3 is updated; section 2's
"Inherits" line too).

- **The pad's G4 and A4 are struck again on beat 4 of bar 2, not at bar
  3.** At bar 3 step 0 the old pair's release, the new pair, the Eb, the
  kick, a tick and track 4's first note would have been 9 voices. A beat
  earlier the old pair has gone by the downbeat, and the new pair's slow
  attack (about a second) arrives on it. For this I changed one constant in
  `sections/02_current.py`: `HELD_INTO_EDDIES` from 31 to 27 steps (its
  comment invited the next stage to move it). It changes nothing inside
  `current`. The pad's first D4 lets go a beat before the restrike (bar 2
  step 8) for the same reason. The new pair is held to `slack` bar 10 step
  0 (`HELD_INTO_SLACK`), so `slack` has its pad without writing a note.
- **The tune's velocities ease to 0.84 of the motif's over bars 5-16**, and
  track 4 plays at 0.72 to 0.80 of the motif file's velocities. The first
  take, at full velocities, measured bars 13-17 at RMS -18.4 to -17.3: the
  level planned for `turn`. The cause, by measurement: the mid band rose 5
  dB over the section as the ticks became tones (a tone carries far more
  RMS than a noise tick of the same peak), and track 4 added about 0.8 dB
  wherever it played. `turn` can give the velocities back.
- "Ebb" is played with its D5 and C5 shortened (4 and 6 steps to 3 and 3)
  so that track 4 never holds two voices at step 10, where track 1 already
  has two. `common.EBB` is unchanged. Track 4's `amp_release` is set to 25
  (from 40) for the same reason; `slack` or `open` may want it back.
- The bass Bb is played softer (velocity 74) than the G it replaces (82):
  at 90 the low band of the Bb bars measured 1.6 dB above their neighbours.
  It is still about 1.3 above.
- Pad filter to 85 (the first draft's 88 was part of the excess level);
  `chorus_send` 0 to 20; `reverb_decay` 70 to 80, `reverb_lowpass` 60 to
  68; track 2 `pan` to 54, track 4 `pan` 72.
- Corrected two wrong locations the reviewer of `current` found (a ghost
  tick is at bar 9 step 3, not bar 8 step 11), in `continuity.md` and in a
  comment of `02_current.py`.

**Measured** (final take unless noted; RMS in dBFS by bar of the section).

- Boundary: `current` bar 16 -21.1, `eddies` bar 1 -20.9, bar 2 -20.6
  (second take, pad sounding). No step.
- Build: bars 3-5 -20.4; bars 7-10 -20.0 to -19.8; bars 11-16 -19.0 to
  -18.6 (bar 12, without track 4, -19.6). Extension: -19.6, -19.9, -20.8,
  -21.8; after the last bar -35.0.
- Section RMS -19.9 against -21.5 for `current` and -25.1 for `sluice`:
  energy 6 after 4 after 2. Section peak -6.9 (bar 11); -6.2 on the second
  take (bar 17).
- Bands: low steady, falling only in bars 19 (16.7) and 20 (13.1) as the
  kick leaves; mid up from 15.9 to 19.7; air from about +6 to -18 and
  lower as the noise half of track 2 is faded out. That last is the only
  measurement of process A in this section: the noise goes, as designed.
  The share of energy at the notes' pitch was not measured here.
- Stereo: within 0.4 dB of centre in every bar. The two pans balance each
  other; the widening is not visible in an overall balance figure and can
  only be heard.
- Clicks: 67 listed (final take). With `tools/clicks.py` I printed all of
  them: every one but one is on a scored tick. From about bar 8 the tuned
  ticks are listed less and less often (they stop being hard onsets out of
  silence), so the count can no longer be compared with the number of
  ticks.
- **The one click that is not a tick is in the recording, not the music.**
  Final take, section bar 14, step 13.69: a single jump between two samples
  (800 to -8819) with no change of level after it, and every click after it
  in that take is listed 0.17 step (21.3 ms, 1024 samples at 48 kHz)
  earlier than before it. The same shift happens once in each of the other
  two takes, at different places (bar 13 of the section in the first, bar 2
  in the second). So the recorder dropped one buffer of 1024 samples in
  each take. `tools/near.py` shows the samples.

**What I am unsure about.**

- **Headroom for `turn`.** Bars 11-16 are at -19.0 to -18.6; `turn`'s
  peak is planned at about -18 (the audition's busiest bars: -17.8 to
  -19.0). That is under 1 dB of difference in RMS between energy 6 and
  energy 8. `turn` adds the kick's last 6 to 8 of velocity and 20 of
  `drive`, the tune back at full velocity, the bass C and the fifth note,
  and it comes after ten bars at energy 2, which may matter more than the
  number. If it does not measure louder, lower this section further
  (`TICK_EASE`, track 4's velocities in `ANSWERS`) before pushing `turn`
  past -5 dBFS peak.
- **Whether the accents can be heard.** While the ticks are noise, velocity
  hardly moves them (measured in `sluice`); the accent pattern can only
  emerge as the tone does. That may be right (the pattern comes into focus
  with the tune) or may mean bars 1-8 have no audible 20-step cycle at all.
- **Whether the tune's easing (to 0.84) hides the arrival of pitch** instead
  of only holding the level.
- **Track 4 against the tune.** Its notes are in the tune's register (G4 to
  D5) and it is now quieter than first written. Whether the answers read as
  a second voice from the right or are lost in the tune's echoes, only a
  listener can say. The echoes of its single D5 (bar 3) are the "spatial
  gesture" of the concept; they were measured in the palette, not here.
- **The restrike in bar 2.** Hardly visible in the measurements (mid band
  15.4, 14.8, 15.9 over bars 1-3 on the second take, a dip of 0.6 dB).
  Whether the beat without the pad's D4 before it is heard as a breath or a
  hole is for the listener (0:59).
- **Track 4's D5 against the pad's Eb4** (bars 11 and 15) is a major
  seventh by design, and the half-speed "ebb" resolves it downward over the
  long Eb. Not something a measurement shows.
- **Bar 20 into `slack`.** It still measures -21.8, with the pad's swell
  closing and the tune at delay send 48. `slack` is energy 2 (`sluice` was
  -25): the fall has to continue in `slack` bar 1, where the Eb4 and the
  swell are gone. I did not thin the tune in bar 20; `slack`'s half speed
  does that.
- Voices are 7 by the estimate, but the estimate uses track 2's starting
  envelope (decay 26); as a tone it rings about twice as long, so the real
  count is sometimes 8. I found no sign of a cut voice in the click lists.

**For the listener** (0:56 to 1:36). 0:59: a seam in the pad? 1:00: is the
single note from the right heard, and its two echoes? 1:06 (bar 6): two
notes. 1:16 (bar 11): three. 1:20 to 1:30: the falling answer, then slower.
Somewhere between 1:00 and 1:28: when do the ticks become a tune, and is
there a moment? 1:28 to 1:36: the kick thinning to nothing; is the tune,
left alone with its echoes, worth the exposure? And is the bass Bb (0:59,
1:07, 1:15, 1:23) heard as a different note?

**What the next stage should know.**

- `continuity.md` has the exact state. The cell is at phase 0; nothing of
  `eddies` is still moving at the boundary.
- `slack`'s pad is already sounding (G4 and A4 to its bar 10 step 0) and
  track 4's D5 to the end of its bar 2. Do not strike those pitches on
  those tracks before then.
- A `--section slack` preview will not contain the pad (it was struck in
  song bar 30). Use `--bars 30:58` when the pad matters; it takes a
  minute.
- Track 4 is at `VOICE_MID` with `pan` 72 and `amp_release` 25. Track 2 is
  at `pan` 54, `delay_send` 48, `reverb_send` 30. `delay_feedback` is 45:
  with send 48 and feedback above 45 on a long-decay tune in a long reverb,
  watch the level (untested above 45).
- The tune's velocities are at 0.84 of the motif's.
- `python3 compositions/slack-water/tools/voices.py 7 FIRST LAST` lists where
  the voice estimate reaches 7 between two song bars, per track;
  `tools/clicks.py RECORDING` prints every click by bar; `tools/near.py
  RECORDING BAR STEP` shows the samples around one. Run them with
  `python3 PATH`: that was permitted in this session, running them
  directly was not.
- If the positions in a click list shift by 0.17 step partway through a
  take, the recorder dropped a buffer there; a click at that point is not
  in the music.

## 2026-12-19, section 4, `slack`

**What this stage did.** Wrote `sections/04_slack.py` (10 bars), the "State
at the end of `slack`" entry in `continuity.md`, and brought
`arrangement.md` section 4 up to date. `./compose.py build slack-water` prints no
PROBLEM lines; voices up to 7 of 8 in the piece, 5 at most in this section
(at its first step, while the Eb4 of `eddies` releases). Two previews were
recorded, both of song bars 30 to 60 so that the pad's held pair and track
4's D5 are in them; the second is `previews/bars-30-60.wav`. No other
section's file was changed.

The section, by design: the tune alone at half speed, seven statements of a
24-step cell started on the downbeat and never reset.

- Bars 1-3, statements 1 and 2: the tune as `eddies` left it (0.84 of the
  motif's velocities, then 0.78), while the room deepens. Track 4's held D5
  fades under it.
- Bars 4-6, statements 3 and 4: statement 3 stops before its D (12 steps
  with nothing played but echoes); statement 4 holds its D, and track 4
  answers from far off with one A4 on step 12 of bar 6, the place in the
  bar where the lone E stood in `sluice`.
- Bars 7-9, statements 5 and 6: an octave down (ending on D4, the note the
  pad has been missing), then back up at the lowest velocity (0.60) and
  behind the grid by a quarter to half a step.
- Bar 10, statement 7: exactly on the grid, on the bar line, as the pad
  lets go. G4, Bb4, A4; its D5 is left for `turn` bar 1 step 0.
- Slow lines: reverb decay 80 to 96 and mix 100 to 112, track 2's reverb
  send 30 to 58 and decay 48 to 62 (bars 1-4); pad filter 85 to 77 and
  reverb send 30 to 50, both pans to centre (bars 1-8); delay feedback 45
  to 50, then to 35, and track 2's delay send 48 to 38 (bars 9-10).

**Changes to the plan** (`arrangement.md` section 4 and the parameter table
are updated).

- **Track 4's held D5 is faded by `volume`, 84 to 40 over bars 1-2.** The
  first take, without the fade, measured bars 1 and 2 at RMS -19.9 dBFS:
  2 dB above the last bar of `eddies`, in the section that is meant to be
  the drop, and 1.2 to 1.5 dB right of centre. One sustained note carried
  more level than the tune, the pad and the echoes together. With the fade
  the bars are -21.5 and -22.1. The alternative was to change the note's
  velocity or length in `03_eddies.py`; I left that file alone.
- Track 4 is moved back toward the far voice while it is silent (`volume`
  77, `reverb_send` 112), so that its one A4 comes from further away than
  its answers in `eddies` did. `turn` must set it again before its
  counter-melody.
- The pad's `reverb_send` rises (30 to 50) as well as its filter closing;
  track 2's `delay_send` falls a little in bars 9-10. Neither was in the
  plan. Both are there so that the last bar is as empty as the plan asks.
- The plan's "one quiet A4 around bars 6-7" is fixed at bar 6 step 12, 8
  steps long.
- Track 1's sound was not prepared for `turn` (the plan allowed it):
  `drive` is still 70. `turn` can set it in its own time; the plan wants
  the highest drive only from its bar 9.

**Measured** (second take; RMS dBFS by bar of the section). -21.5, -22.1,
-24.5, -25.3, -26.9, -25.6, -24.6, -24.6, -25.7, -28.2, after -21.7 in the
last bar of `eddies`: the fall that began in `eddies` bar 17 continues
without a step up. Section RMS -24.5 against -25.1 for `sluice` (both
energy 2) and -19.9 for `eddies`. Section peak -11.5 in bar 1; -16.4 to
-14.1 from bar 3. The low band is empty (30 dB or more below `eddies`).
The mid band is lowest in bar 5 (14.5, the refused D) and bar 10 (13.4),
and 1 to 2 dB higher in bars 7-8 than around them (the low statement).
Stereo within 0.5 dB of centre from bar 2. Clicks: three listed in the
section, each on a scored D5 of track 2 (I printed the whole list with
`tools/clicks.py`); nothing at the pad's release, at the track 4 fade or
where `reverb_mix` moves. No flat tops. Nothing played after bar 10 in this
take: the next bar measured -42.9, the one after -74.9.

**What I am unsure about.**

- **`reverb_mix` 112 and `reverb_decay` 96 were measured only as level.**
  They did not raise it (bars 3-9 sit at -24.5 to -26.9), but "reverb as
  the foreground" is a claim about balance between the tune and its tail
  that the bar table cannot show. The tail one bar after the last note is
  about 15 dB down, which says the room is long, not that it reads as
  foreground.
- **The fade on track 4's D5** is a volume ramp on a held note. By
  measurement it removes the bump; whether it is heard as the voice
  withdrawing or as someone turning a knob is for a listener (1:36 to
  1:40). Bar 1 is still 1.0 dB right of centre.
- **The low statement (bars 7-8)** measures 1 dB louder than the bars
  around it at a higher velocity share (0.80); I do not know how the mallet
  sounds an octave down: it was designed and measured at G4 to E5 only.
- **The dragged statement 6.** A quarter to half a step late is 30 to 60 ms
  at this tempo. Its echoes drag with it. Whether that is heard as
  hesitation or as a mistake, I cannot tell; it is the first note off the
  16th grid in the piece. If it is wrong, set `DRAG` to zeros.
- **Track 4's A4 at velocity 58 through a reverb send of 112** was not
  measured on its own; the bar it is in (6) is 1.3 dB above bar 5, which
  also has a D5 that bar 5 lacks. It may be inaudible.
- **Ten bars may be short** for a stop that has to earn `turn` (the concept
  stage raised this). Lengthening by 3 bars adds one statement and keeps
  the D5 on `turn`'s downbeat.
- The step from statement 7 (0.70 of the motif's velocities, no kick, -28
  dBFS) to `turn` bar 1 is the largest in the piece on purpose. Whether
  `turn` can be made to measure about 10 dB above bar 10 without passing -5
  dBFS peak is the open question the reviewer of `eddies` raised; `slack`
  makes it easier, not harder.

**For the listener** (1:36 to 1:56). 1:36: does the note from the right
fade naturally? 1:42 (bar 4): is the missing fourth note missed? 1:47 (bar
6, beat 4): can the single far note be heard, and its echoes? 1:48 to 1:52:
the tune an octave down. 1:52 to 1:54: the dragging statement. 1:54 to
1:56: the last three notes and the room; is it empty enough, and is 20
seconds long enough?

**What the next stage should know.**

- `continuity.md` has the exact state. Nothing is moving at the boundary
  and nothing is held; all three pad voices are free.
- The D5 on `turn` bar 1 step 0 is owed by statement 7 (G4 at local 144,
  Bb4 at 150, A4 at 156, velocities 67, 56, 62).
- The room `turn` inherits is the deepest and narrowest in the piece:
  `reverb_mix` 112, `reverb_decay` 96, track 2 `reverb_send` 58 and
  `amp_decay` 62, pad `reverb_send` 50 and `filter_freq` 77, both pans at
  64, `delay_feedback` 35, track 2 `delay_send` 38. A kick has never been
  recorded in this reverb setting together with the other tracks' tails;
  preview `turn` bars 1-4 before writing the rest.
- Track 4 is at `volume` 77, `reverb_send` 112, pan 64, silent since bar 7
  step 4.
- A preview of `turn` or of its boundary needs no early start: no note
  struck before `slack` bar 10 is still held.
- `python3 compositions/slack-water/tools/clicks.py RECORDING` and
  `tools/voices.py` ran in this session as single commands; commands joined
  with `&&` or a pipe were refused.

## 2026-12-19, section 5, `turn`

**What this stage did.** Wrote `sections/05_turn.py` (24 bars), the "State
at the end of `turn`" entry in `continuity.md`, two small tools, and brought
`arrangement.md` section 5 (and two lines of section 6 and of the parameter
table) up to date. `./compose.py build slack-water` prints no PROBLEM lines;
voices up to 7 of 8. Two previews of the section were recorded; the second
is `previews/turn.wav` and matches the final score. No other section's file
was changed. No notes from a listener had arrived (`state.json` has none).

The section, by design, in three phrases of eight bars.

- Bars 1-8, arrival: kick on the downbeat with the D5 that `slack` owed,
  E5 on beat 3 of bar 1, long, still in `slack`'s decay and reverb; the
  bright chord under it. From bar 2 the five-note motif on the bar line.
  The room dries and widens over bars 1-4. Track 4 enters in bar 5: G4, A4,
  a bar's rest, C5 (bar 8), the note the bass takes in bar 9. A ghost kick
  on bar 8 step 14 marks where the second C will be.
- Bars 9-16, the peak: bass C2 on steps 10 and 14 in the bright bars, the
  kick at `common.kick`'s velocities and `drive` 90, swells to 85. Track 4
  says "flow" whole (bars 9-12) and then on to E5 (bar 16 beat 4, in unison
  with the tune, on a beat the kick leaves out). Bars 11-16 add nothing.
- Bars 17-24, thinning: the tune loses its Bb, then throws single notes up
  an octave; track 4 takes the Bb in the head of the motif at half speed
  (bars 19-20) and rests; the kick's beats 2 and 4 fade, `lfo1_depth` goes
  76 to 70, the second C stops after bar 18.
- A three-bar lean on the tune's first note (bars 3, 6, ... 24) keeps the
  period of the old slipping cell, in phase with it, against the four-bar
  harmony.

**Changes to the plan** (`arrangement.md` is updated).

- **The kick is 4 under `common.kick` in bars 1-8 and `drive` rises over
  those bars** instead of standing at its strongest from bar 1. That leaves
  something for bar 9, and the plan itself kept the highest drive for bars
  9-16. Bar 1 is still 2 to 6 above `eddies`' velocities.
- **The pad's held pair is struck again on beat 4 of bar 24** and held to
  `open` bar 16 step 0 (`HELD_INTO_OPEN`). The plan did not say where the
  pair should be struck. Reasons: the same breath before a section as in
  `current` bar 4 and `eddies` bar 2, with the slow attack arriving on
  `open`'s downbeat; and a `--section open` preview then contains the pad.
  The last D4 lets go a beat before it.
- Track 4's counter-melody is fixed as three statements of growing length
  (3, 4, 5 notes), and it adds G4, Bb4, A4 in bars 19-20. It rests from
  bar 20 step 6, not only in bars 21-23, and plays no pickup in bar 24.
- **Track 4 is moved to `VOICE_NEAR` and `pan` 88 in the silence of bars
  21-24**, so `open` does not have to move it under its first note.
- The pad's `amp_release` is 32 (from 50), set at step 0 with no pad note
  sounding. The plan asked for a short release.
- Bar 16 has no beat 4; bar 8 has a ghost kick. `delay_feedback` and track
  2's `delay_send` rise over bars 17-24 (to 46 and 62); `delay_width` goes
  to 84, `reverb_lowpass` to 80; `reverb_decay` is left at 96.
- The parameter table's `slack` column for track 2 `delay_send` now says
  what `slack` does (the reviewer of `slack` noted it).

**Measured** (second take; RMS dBFS).

- Boundary: `slack` bar 10 -29.5, `turn` bar 1 -19.5. The analyzer flags
  the 10 dB step; it is the step the plan asks for.
- Bars 2-8 -19.2 to -18.7 (mean -18.9); bars 9-16 -18.0, -17.7, -18.8,
  -18.3, -18.3, -18.0, -18.7, -19.0 (mean -18.4); bars 17-24 from -18.3
  down to -20.5. Section RMS -18.8, against -19.9 for `eddies`, -24.5 for
  `slack`, and -17.9 to -18.9 for the audition's busiest bars.
- Peaks: section -6.2 (bar 10; -5.9 in the same bar on the first take); no
  bar above -5, the busiest between -8 and -6.
- Low band 1.1 dB higher in the C bars of the peak than in bars 1-8 and
  about 1 dB above the G bars between them. Air band rises 4.7 dB from bar
  2 to bar 15 and falls again (track 2's `a_level`, the reverb's lowpass).
- Stereo +0.0 to +0.6 dB left in every bar, with `delay_width` at 84.
- Clicks: 83 listed, all printed (`tools/clicks.py`), every one on a note
  of track 2 that the score has; none on a kick alone, at the pad's
  restrikes, at the start or end of an automation line or where track 4's
  sound is set. No sign of a dropped buffer in either take.
- Voices: 7 by the build's estimate; 7 also when counted with the values
  this section really has (track 2 decay 46, pad release 32, track 4
  release 25), with `tools/voices_real.py`.
- First take to second: track 4's first phrase and its last E5 were made
  softer and shorter. Bar 6 had measured 0.7 dB above its neighbours (its
  A4 is in unison with the pad's A4) and bar 17 as loud as the peak.

**What I am unsure about.**

- **The peak is 0.5 dB above the arrival, by RMS.** There is no more room:
  the audition's busiest bars are the ceiling and bar 10 peaks at -6.2. By
  design the difference between bars 1-8 and 9-16 is in what happens (the
  bass C, the full swell, the whole counter-melody), not in level. Whether
  bar 9 is felt as a second arrival is for a listener (2:12).
- **Bar 1.** Whether the kick, D5 and then E5 land as the event the piece
  has been built toward, after a bar at -29.5. And whether the E5, at the
  motif's weight in a long decay, is heard as *new* by someone who has not
  read the plan. Nothing measures that.
- **The bass C** is 1 dB more low band, measured; the palette measured its
  pitch (64 Hz). Whether it is heard as the harmony moving, on small
  speakers above all, is not known.
- **Track 4 against the tune.** As in `eddies`: its notes are inside the
  tune's register. It is nearer and further right than before. The unison
  E5 in bar 16 may be heard as the tune's E5 only.
- **Unisons with the pad.** Track 4's A4s and G4s are the pad's held
  notes; one of them measured as a bump. They may sound like the pad
  swelling rather than like a voice.
- **The octave throws** (bars 19-24) were measured only as part of whole
  bars (high band falls 2 dB over bars 17-24, so they are not loud).
  Whether they read as the tune beginning to float or as wrong notes is for
  a listener (2:32 to 2:44).
- **The Bb on track 4 in bar 19** is by design over D (P1). Its echoes at
  `delay_feedback` 41 last into bar 20, also P1; a late echo could reach
  bar 21 (P3, with E): not measurable from the table.
- **`delay_width` 84** is first used here. Measured only as overall balance.
- **The three-bar lean** is +8 on one note; it may be inaudible.
- The restrike in bar 24 shows no dip in the table (mid 17.1 and 16.8 in
  bars 23-24, falling with everything else).

**For the listener** (1:56 to 2:44). 1:56: does the downbeat land, and at
1:57 is the new note noticed? 1:58 to 2:04: does the room dry out without a
lurch? 2:04 to 2:12: the three notes from the right, the last one hanging.
2:12: the bass moves; is it heard? 2:12 to 2:28: does it hold for sixteen
bars? 2:27: one beat with no kick. 2:28 on: the tune thinning and jumping;
2:32, three slow notes from the right.

**What the next stage should know.**

- `continuity.md` has the exact state. Only `lfo1_depth` touches the
  boundary (its last point is on it, at 70); continue it from `open` step 0.
- The pad's G4 and A4 are sounding until `open` bar 16 step 0. Do not
  strike them on track 3 before then.
- Track 4 is at `VOICE_NEAR`, `pan` 88, `amp_release` 25, silent since bar
  20 step 6.
- Track 2: `delay_send` 62, `pan` 46, `amp_decay` 46, `a_level` 95; fx
  `delay_feedback` 46, `delay_width` 84. The octave notes were played at
  0.72 of their velocity.
- `python3 compositions/slack-water/tools/dump.py FIRST LAST [AT_BAR]` prints the
  notes of a range of song bars and every automated value at a bar;
  `tools/voices_real.py` counts voices with envelope values you give.

## 2026-12-19, section 6, `open`

**What this stage did.** Wrote `sections/06_open.py` (16 bars), the "State
at the end of `open`" entry in `continuity.md`, and brought `arrangement.md`
section 6 (with a few lines of section 7 and two rows of the parameter
table) up to date. `./compose.py build slack-water` prints no PROBLEM lines.
Four previews of the section were recorded; the fourth is
`previews/open.wav` and matches the final score. No other section's file
was changed (`HELD_INTO_OPEN` in `05_turn.py` is as `turn` left it). No
notes from a listener had arrived (`state.json` has none).

The section, by design, 8 + 4 + 4 bars.

- Bars 1-8: track 4, near and on the right, plays the whole motif at half
  speed four times. Track 2 plays its last low note (E5) in bar 1, a bar
  before track 4's first E5. The second statement stops on D5 and track 2
  gives the E, a beat late and an octave up (E6, bar 4 step 12). The third
  is the fullest, the fourth plain. Kick on beats 1 and 3; beat 3 fades out
  over bars 5-8 and what remains is the heartbeat.
- Bars 9-12: "ebb" in its falling form at half speed, each note softer.
  Thud on steps 0 and 10. Track 2 one note a bar. Bar 12 is a breath:
  track 4 stops on beat 2, no step 10, one E6 on step 12.
- Bars 13-16: the motif at quarter speed, quiet; its E5 on bar 16 step 0,
  where the whole pad is let go with a long release. Bar 16 is thud, E5,
  bass C and the room.
- Track 2 above it all: G5, A5, D6, two a bar, the pair rotating every
  three bars in phase with the old slipping cell (leaned G5 in bars 3, 6,
  9, 12), slightly late on some notes from bar 5; last notes in bar 13.

**Changes to the plan** (`arrangement.md` is updated).

- **Track 4 plays no E6.** The plan offered one in the third statement and
  said to drop it if it weakened `estuary`. Instead track 2 has E6 twice,
  on step 12 of bars 4 and 12, the lone E's place in the bar. Bar 4 is by
  design `estuary` bar 5 with the tracks exchanged.
- **Track 2 has no E of its own in the shimmer and no Bb**: G5, A5, D6.
  Two notes a bar, not "two or three".
- **The pad steps back from bar 9**: `volume` 72 to 62 and `filter_freq`
  95 to 72 (the plan said only "slowly closing"), and it has no swell
  after bar 10. Reason, measured: see below. `estuary` inherits it quiet.
- **The pad is let go on bar 16 step 0**, not "during bar 16", with
  `amp_release` raised from 32 to 90 over bars 13-14 while the chord is
  held.
- **Track 4's `pan` comes back from 88 to 74 over bars 9-16** (measured
  lean, below). Its `amp_release` stays 25: with 40 its E5 and the pad's
  restrike on the next downbeat would have counted 8 voices.
- "Ebb" takes three bars and bar 12 is a rest; bar 12 has no step 10; a
  ghost kick on bar 4 step 14. `reverb_mix` goes to 106, not as far as
  `slack`'s 112.

**Measured** (fourth take; RMS dBFS).

- Boundary: `turn` bars 23-24 -21.3, -21.4; `open` bars 1-2 -21.1, -20.9.
  No step. Low band 18.2 to 17.8, mid 14.4 to 17.0 (track 4 entering),
  air -4.5 to -7.0.
- Bars 1-8: -21.1, -20.9, -22.0, -21.7, -21.8, -21.2, -22.6, -22.3. Bars
  9-12: -22.0, -21.9, -24.1, -25.1. Bars 13-16: -24.1, -23.7, -23.4,
  -24.4. Section -22.5 (`turn` -18.9, `eddies` -19.9, `slack` -27.6,
  `sluice` -25.1). Peak -9.3 (between -8.3 and -9.3 over four takes).
- How it got there. First take: bars 13-16 at -21.7 to -22.5, as loud as
  bars 3-8, and bar 16 leaning 2.5 dB right. Second take, track 4 about 6
  dB softer in bars 9-16 and panned back: bars 13-15 still -22.2 to -22.8.
  So the level in the second half is the pad's, not the voice's; third
  and fourth takes lower the pad.
- Stereo: -0.8 to +0.1 dB through bar 15, -1.4 (right) in bar 16.
  `delay_width` 104 is first used here.
- Track 2 shows in the air band: -3.3 and -6.2 in the two E6 bars, below
  -36 once it has stopped.
- Clicks: 7, all in the lead-in and bars 1-2, on scored onsets of track 2
  with the kick. None at the pad's release, at `amp_release` moving under
  a held chord, or anywhere after bar 2.
- **One recorder fault, first take only**: a click at song bar 96 step
  11.29, a single jump in both channels at sample 1531904 (1496 x 1024
  exactly) with no onset after it. It was absent from the next three
  takes of the same notes. The same dropped buffer as in `eddies` and
  `turn`.
- Voices: 7 with the real envelope values (`tools/voices_real.py 7 83 99
  80 46 22 32 25`); the build's estimate says 8 of 8.

**What I am unsure about.**

- **The descent is 3.5 dB, not "all the way".** The section ends at about
  -24 and `estuary` is planned at energy 1. The section is also 2.6 dB
  under `eddies`, with which it shares energy 6. I kept bar 1 level with
  the end of `turn` so that there is no drop at the boundary.
- **Bars 9-10 measure 0.5 dB above bars 7-8** (P3 bars measure about 1 dB
  above P1 bars throughout, in `turn` as well). I softened "ebb" and the
  swell there twice and stopped.
- **Bars 11-12 dip to -24 and -25 and bar 13 comes back to -24.** The dip
  is the intended breath, but part of it may be track 4's long G4 against
  the pad's held G4 (mid band 14.3, the lowest in the section): two voices
  on one pitch can partly cancel. Not separable from the table.
- **Whether track 4 reads as the tune.** It is the same five notes at half
  speed, nearer and brighter than it has ever been, but nothing measures
  recognition. At quarter speed (bars 13-16), at velocity 40 to 58, it may
  be heard as slow single notes and not as the motif.
- **E6 twice on track 2.** By design it prepares the lone E; it may
  instead spend it.
- **The pad's release in bar 16**: bar 16 is 1 dB below bar 15. Whether
  it is heard as a letting go or as something missing is for a listener
  (3:14). `amp_release` was moved under a held chord; no click measured.
- **The shimmer's late notes** (0.12 and 0.25 step) and the three-bar
  rotation may be too small to hear.
- **Bass C as the last bass note** before `estuary`'s G: by design a
  cadence; on small speakers it is a 64 Hz thud.

**For the listener** (2:44 to 3:16). 2:44: does the voice on the right
take over the tune without a seam? 2:50: the high note that answers when
the tune stops short. 2:52 to 3:00: is the kick's last beat missed when it
has gone? 3:00: the falling line. 3:06: a bar with almost nothing in it.
3:08 on: is the slow line still the tune? 3:14: the chord lets go.

**What the next stage should know.**

- `continuity.md` has the exact state. Nothing is moving at the boundary
  and nothing of track 3 is held.
- Track 4's E5 sounds until `estuary` bar 1 step 4; it is P4's top note.
- The pad is at `volume` 62, `filter_freq` 72, `chorus_send` 80,
  `amp_release` 90. Four voices in that state have not been measured.
- Track 2 (`volume` 70, `amp_decay` 36, `pan` 40, `delay_send` 84,
  `reverb_send` 64) and track 4 (`volume` 82, `reverb_send` 76, `a_level`
  64, `pan` 74, `delay_send` 50) must be set for bar 5 in silence.
- Track 1 is at `THUD_ON` exactly.
- `estuary` bar 5 is in phase with the three-bar period.
- A click in a take at a sample position that is a multiple of 1024 is
  the recorder (`tools/near.py` shows it).

## 2026-12-19, section 7, `estuary`

**What this stage did.** Wrote `sections/07_estuary.py` (8 bars), the
"State at the end of `estuary`" entry in `continuity.md`, and corrected
`arrangement.md` section 7 where the score differs from it. `./compose.py
build slack-water` prints no PROBLEM lines. Three previews were recorded; the
third is `previews/estuary.wav` and matches the final score. No other
section's file was changed. No notes from a listener had arrived
(`state.json` has none).

The section, by design: things leave one at a time and one thing comes
back once.

- Bar 1: G1 under the bass's last C2; P4's G3, D4, A4 with it, and its E5
  two steps later, under track 4's E5, which ends on step 4.
- Bars 2-4: thud, limp, chord, nothing else. The limp is shorter and
  softer in bar 4. In the silence tracks 2 and 4 go back to their first
  states (tuned mallet at centre with `delay_send` 20; `VOICE_FAR` at
  centre).
- Bar 5: `sluice` bar 7 again: four ticks on 0, 3, 6, 8 (G4 Bb4 A4 D5, now
  pitched, at 0.6 of the motif's velocities) and E6 far off on step 12.
- Bar 6: the E6 held through the bar; the last limp. Bar 7: the last thud;
  the chord is let go at the end of the bar. Bar 8: nothing played.
- Slow lines: the thud's velocity falls every bar (94 to 66); the pad
  fades by `filter_freq` 72 to 66 and `volume` 62 to 48 over bars 2-7 while
  its `reverb_send` goes 36 to 56 and `amp_release` 90 to 120. No effect
  parameter moves.

**Changes to the plan** (`arrangement.md` is updated).

- **P4's top note is struck on step 2, not step 0**, so that it comes up
  under track 4's E5 instead of doubling its start (the reviewer of `open`
  warned that two voices on one pitch add or cancel differently on each
  take).
- **The chord's notes have different velocities** (G3 62, D4 84, A4 84, E5
  100). Measured on the first take at about 80 each: D4 and A4 were 9 to
  13 dB below G3 and E5 19 dB below; the inherited dark filter (72) takes
  the upper notes. With the final velocities, in the tail: D4 8, A4 7, E5
  14 dB below G3. It is still a chord weighted to its lowest note.
- **The fade is filter and volume together**, not the filter alone (to 66,
  not lower), for the same reason. Pad `reverb_send` and `amp_release`
  move; the plan did not mention them.
- The E6 is 20 steps long (the plan's "to the end of bar 6"), not the 12 of
  `common.LONE_E`.

**Measured** (third take; RMS dBFS; section bars).

- -25.9, -26.2, -26.8, -27.9, -26.3, -27.7, -30.7, -37.1; after the last
  bar -44.1. Section -27.6 (`sluice` -25.1, `slack` -24.5, `open` -22.5):
  the quietest section, as energy 1 asks. Peak -15.0.
- Boundary: `open` bar 16 measured -24.5 with its pad (`previews/open.wav`);
  bar 1 here is -25.9. The lead-in of this preview reads `open`'s last bars
  at -26.5 and -26.1 because the pad notes struck before the lead-in are
  missing from it, so the boundary cannot be read from one take.
- First take (pad at equal velocities, filter to 64, `reverb_send` to 64,
  no volume line): bars 1-7 stayed between -25.1 and -27.6 with bars 1-6
  within 1.3 dB, and bar 8 was -31.1: no descent, the rising reverb send
  made up for the filter. The second and third takes have the descent.
- Bar 5 is 1.6 dB above bar 4 and has the only high-band energy (3.2
  against below -45): the statement. The D5 tick's window has 0.59 of its
  energy at D5 (pitched). E6 is present from step 12 (6 dB below the
  strongest partial in steps 12-15) and still in the reverb in bar 7.
- Low band 12.9 to 7.9 over bars 1-7 (the thud fading), none in bar 8.
- Stereo: within 0.2 dB of centre to bar 5, then +0.7 to +1.1 left in bars
  6-8, including the bar where only the pad's tail sounds.
- No clicks and no problems listed on any of the three takes, including at
  the pad's entry, its release, and `amp_release` and `volume` moving under
  the held chord.
- Voices: 6 at most in the section with the real envelope values.

**What I am unsure about.**

- **Whether P4 is heard as fifths or as a low G with a haze.** G3 is still
  7 to 14 dB above the other three. E5 is already at velocity 100, and
  moving `a_level` or opening the filter here would change the pad at the
  one place it should be the pad already known. If a listener finds it only
  a low note, let `open` close `filter_freq` less far than 72 in its bars
  9-16.
- **The handoff of E5** from track 4 to the pad: measured, the E5 partial
  is strong while track 4 holds it and 8 to 9 dB weaker by the second half
  of bar 1. By design the voice dissolves into the chord; it may simply
  stop.
- **The 1 dB lean to the left in bars 6-8.** It is there with only the
  pad's tail sounding, so it is the pad's chorus or the reverb, not the
  E6. Small, but it is the last thing in the piece.
- **Whether bar 5 is recognised** as the opening figure after three
  minutes, at velocity 48 to 67 and once only. Bar 2 (in phase with the
  three-bar period) was deliberately left empty; a single G4 tick there, as
  in `sluice` bar 2, would prepare it and would cost the statement its
  singleness.
- **The descent from `open`.** `open` ends at -24.5 and bar 1 here is
  -25.9; the piece's last fall is mostly inside this section's bars 6-8.
  Bars 1-4 fall only 2 dB.
- **The tail.** -44 dBFS in the first bar after the section; the four tail
  bars were not recorded here.

**For the listener** (3:16 to 3:32). 3:16: does the chord arrive as a
chord, and does the voice's last note sink into it? 3:24: four ticks and a
far high note: is it the opening? Does the high note fit now? 3:28: the
last thud. 3:30: does the ending die away or is it cut off?

**What the next stage should know.**

- Nothing is owed and nothing is moving at the end; `continuity.md` has the
  table.
- A preview of `estuary` with the true end of `open` under it must start at
  song bar 81 or earlier (the pad's G4 and A4 were struck in `turn` bar 24);
  `--section estuary` plays `open`'s last two bars without their pad.
- Of the corrections the reviewer of `open` asked for in `continuity.md`,
  the "41 steps" line is fixed; the click position in the `open` entry's
  "Measured" paragraph describes an earlier take and was left as written.

## 2026-12-19, section 7, `estuary`, second attempt: the D5 tick

**What this stage did.** One fix, asked for by the reviewer. In
`sections/07_estuary.py`, `MEMORY` meant to make the D5 tick of bar 5 three
steps long but tested `p == "D5"` after `c.scale()`, which returns pitches
as MIDI numbers, so the test was never true and the note was built 2 steps
long. The test is now on the step (`st == 8`), with an `assert` that the
four lengths are 2, 2, 2, 3, so the build fails if it slips again.
`song.toml` now has `[1640, 74, 3, 67]`. Nothing else in the section
changed; the source comment and the continuity entry already said 3.
`./compose.py build slack-water` prints no PROBLEM lines.

**Measured** (fourth take, `previews/estuary.wav`, the whole section, which
replaces the third; the entry above describes the third take and differs
from this one by 0.1 to 0.2 dB per bar, except as noted).

- RMS dBFS by bar: -26.0, -26.2, -26.8, -27.9, -26.1, -27.6, -30.8, -37.1;
  after the last bar -44.2. Section -27.6. Peak -14.6 in bar 5 (was -15.0).
- Bar 5 high band 1.7 (the third take read 3.2; the band columns come from
  six short windows per bar, see "Harness wishes", so I do not read this
  as a change in the ticks). Mid 12.8.
- The D5, step by step (`tools/partials.py`, new): -27, -27, -30 dB on
  steps 8, 9, 10, then -38. The other three ticks are 11 to 13 dB down on
  their third step. So the longer note is in the recording, not only in
  the score.
- E6 -31 on bar 5 step 12, between -27 and -39 through bar 6.
- 0 clicks, no problems listed. The longer tick with `amp_sustain` 0 and
  `amp_release` 22 made none.
- The chord in bar 8: D4 8.5, A4 6.5, E5 14.5 dB below G3 (as before).

**Unsure.** The earlier entry's figures "0.59 of its energy at D5" and "E6
6 dB below the strongest partial" were made with a script that was not
kept; I did not reproduce them and `continuity.md` no longer quotes them.
Its "Measured" paragraph now holds only fourth-take figures. The voice
count (6) was not run again; see the note in `continuity.md`. Everything
listed as unsure in the entry above still stands.

**For the next stage.** `tools/partials.py FILE BAR STEP NSTEPS PITCH...`
prints the level of named pitches step by step in a preview.

## 2026-12-19, transitions

**What this stage did.** Read every boundary in the sources beside its
recording, recorded each join again with the held pad notes sounding, and
wrote `transitions.md` (one entry per boundary, and the long processes
through the joins). Four of the six joins are unchanged: with the held
notes sounding none of them measures a step, a missing band or a jumping
parameter, and each already joins by a different means. Two were changed.

- **`current` to `eddies`.** (1) Track 4 plays one far D5 (3 steps, velocity
  60, `VOICE_FAR`) on beat 4 of `current` bar 16, in the hole the kick
  leaves: the note with which it returns at mid-distance two bars later, so
  the return is prepared. `eddies` now sets track 4 to `VOICE_MID` on its
  step 8, not step 0, to stay clear of that note's release. (2) Process A
  was two straight lines with a corner on the boundary (every parameter
  twice as fast from `eddies` step 0). It is now one curve over the 32 bars,
  `common.tick_line`, with the same values at the boundary. Measured after:
  `current` bar 16 -20.9 dBFS, `eddies` bars 1-3 -20.8, -20.7, -20.3; the
  far D5 at -30 dBFS on its four steps.
- **`eddies` to `slack`.** Track 4's held D5 at velocity 66 (was 76), and
  its fade in `slack` reaches `volume` 58 four steps earlier. Measured
  before: `slack` bar 1 at -21.5 after -21.7; after, in two takes, -22.0 and
  -22.7 after -21.6.

**Plan files changed, and why.** `concept.md`: the dynamic shape said
"sudden drop" at `slack`; the score has always been an eight-bar dissolve,
and it now says so. Process E there and in `arrangement.md` mention the far
D5; `arrangement.md` no longer says process A has "the same slope" in both
sections (it never had) and gives track 4's new velocity and fade.
`continuity.md`: the `sluice`, `current`, `eddies` and `slack` entries are
corrected for the above and have a paragraph of new measurements each for
`current` and `eddies`. `instruments.md`: one sentence on `tick_line`.
`arrangement.json` is unchanged.

**What I am unsure about.**

- The far D5 breaks the plan's "track 4 is silent in `current`". By design
  it is one quiet note on the section's last beat; whether it prepares the
  return or spoils the absence is for a listener (0:55). It is one constant
  (`FAR_D`) and one line in `sections/02_current.py`; if it is removed,
  `VOICE_SET` in `03_eddies.py` can stay at 8.
- The size of the improvement at `slack` bar 1 is inside what two takes of
  the same score differ by (up to 1.5 dB in a bar). Its direction was the
  same in both takes; I claim no more than that.
- That variation itself: where two tracks play the same pitch at once (the
  tune's G4 and A4 against the pad's all through `slack`; the tune's D5
  against track 4's held D5 in `eddies` bar 20 and `slack` bar 2; track 4's
  A4s against the pad's in `turn`) the level depends on the take. In a
  preview without the pad, `slack` bar 2 was -29.0 in one take and -26.2 in
  another. I did not change it: the unisons are the design. The final
  recording may need a second take if one of them cancels badly.
- `current` was measured again only from its bar 4 on with the new curve
  (`bars-16-36`) and in its first eight bars (`into-current`); both agree
  with the earlier takes within 0.2 dB. Process A's pitch share along the
  new curve was not measured again; the palette's figures are for equal
  steps of t, and the curve only changes when each t is reached.

**For the next stage (final review).**

- Boundary previews (`--boundary`, `--section`) do not sound notes struck
  before they start, so they misreport every join that has a held pad pair.
  Use `--bars` from the bar the pair was struck: 3, 16, 30, 59, 82. The
  truthful takes of this stage are `previews/bars-16-36`, `bars-30-56`
  (and `-take1.txt`), `bars-59-86`, `bars-82-106`; the driver's recordings
  from before my changes are `previews/into-*-before.txt`.
- Peaks seen in this stage's takes: -6.1 dBFS in `eddies` (one take), -6.2
  in `turn`; nothing above -5.
- The whole piece has still never been recorded in one take.

## 2026-12-19, final review

**What this stage did.** Read the plan, the seven sections and the driver's
whole take (`previews/full.txt`; measured again bar by bar with
`./digitone.py analyze --group 1`), checked it against the plan, made one
change, tried and withdrew a second, and wrote `listening-guide.md` and
`retrospective.md`.

Checks, all measured on the whole take: level by section follows the
planned energy (2, 4, 6, 2, 8, 6, 1 against -25.1, -21.5, -19.9, about
-24.8, -18.9, -22.9, -29.5 dBFS); the loudest stretch is bars 67 to 76,
around the planned peak; whole-file peak -6.2 dBFS, nothing above -5; no
flat tops, no unplanned silence; all 265 listed clicks are on scored ticks,
kicks or ghost notes; the one step of 9 dB or more is the arrival at bar 59
(+9.4), which is intended; the tail falls 4.6 dB per bar to -55.5 in bar
110 and -62.6 after it. The fifth note at bar 59 step 8 is measurably there
(`tools/win.py`: 26% of the window's energy at E5).

- **Changed: the first half's level.** `eddies` bars 41 to 44 measured as
  loud as `turn`'s arrival. `common.FIRST_HALF_VOLUME` (116) is pinned by
  `sluice` in place of 127, and `slack` ramps `pattern_volume` back to 127
  over its bars 2 to 10 (`common.restore_level`). Measured in
  `previews/bars-30-62`: bars 31 to 47 down 1.4 to 2.0 dB (2.6 in bar 44),
  bars 59 to 62 unchanged within 0.1 dB, no new clicks.
- **Tried and withdrawn:** `reverb_lowpass` 108 in `open`. No measurable
  gain in the high or air band; back to 90. That take is kept as
  `previews/bars-82-106-lowpass108.*` (the transitions stage's
  `bars-82-106` take was overwritten by it; the whole take covers those
  bars with the score as it stands).

**Plan files changed, and why.** `concept.md` (dynamic shape),
`arrangement.md` (a `pattern_volume` row and a note under the parameter
table), `instruments.md` ("Level" rule, effects table) and `continuity.md`
(`pattern_volume` rows of `sluice` and `slack`) now say that the level is
116 until `slack` and 127 from `turn`. `arrangement.json` is unchanged; the
audition still pins 127.

**What I am unsure about.**

- The change was measured on `eddies`, `slack` and the start of `turn`
  only. `sluice` and `current` were not recorded again; I assume the same
  control lowers them by the same amount.
- **`previews/full.wav` is not the current score**: bars 1 to 58 are at the
  old level in it. A final recording has to be made again.
- Whether a 1.6 dB lower first half is what a listener wants. It is one
  number; 127 undoes it (the ramp in `slack` then does nothing).
- Everything in the first list of `retrospective.md`. No stage of this
  piece had a listener's notes.
- In the whole take's section summary `slack` reads -23.3 dBFS, while the
  mean of its ten bars is about -24.8; I used the bars. I did not find the
  cause (possibly `turn`'s first kick falling inside the section's window).

**For whoever plays it.** Start with `listening-guide.md` for the times and
`retrospective.md`, "What only a listener can settle", for the thirteen
things to check.

## Harness wishes

- (Final review.) The whole-take report groups bars in fours, so a
  reverb tail falling evenly reads as a "-17 dB level change", and the
  9 dB step at the piece's main arrival is not listed at all. Checking
  steps bar by bar whatever the row size would report both correctly.
- (Final review.) A final-review change before a section boundary makes
  `full.wav` stale for everything it touches; a `preview --bars` that could
  be spliced into the summary table, or a re-record of the whole piece at
  the end of the stage, would leave one take that matches the score.

- `score.scale()` (and the other phrase functions) return pitches as MIDI
  numbers whatever was passed in, so a later test against a note name is
  silently never true (the D5 above). Keeping the name, or a note in the
  docstring, would prevent it.
- The reviewer and the next stage need the exact notes and automation
  values at a boundary; `tools/dump.py` here reads them out of `song.toml`.
  A `./compose.py state NAME --bar N` would do it for every piece.

- The recorder dropped one buffer (1024 samples, 21.3 ms) once in each of
  the three `eddies` takes: everything after that point is 0.17 step early
  against the grid, and in one take the splice itself was listed as a
  click. A count of dropped buffers in the side file, or a retry, would
  keep such a click from being taken for a fault in the music.
- The click detector stops listing track 2's ticks as they become tuned,
  so in a section where the sound changes the click count cannot be
  checked against the score. Marking each listed click as "on a scored
  note" or "not" would do the check directly.
- A way to see where the voice estimate peaks (step and count per track)
  from `./compose.py build`; `tools/voices.py` here does it.

- The band columns of the bar table are taken from six short windows per
  bar, so for short sounds that are not bar-aligned (the 12-step tick cell)
  the high and air figures follow where the windows fall, not how much is
  played: 9 dB of swing between bars with 5 and 6 ticks. Band energy over
  the whole bar would be comparable between bars.
- (Transitions stage.) `preview --boundary` overwrites the driver's own
  `into-NAME.txt`, so the "before" measurements are lost unless copied
  first; a numbered take, or keeping the first as `into-NAME.1.txt`, would
  keep them. And since the boundary recordings of five of this piece's six
  joins lack the held pad pair (next wish), the transitions stage is handed
  measurements that show steps which are not in the music.
- `preview --section` and `--bars` do not sound notes that were struck
  before the range and its lead-in. A pad note held for many bars is then
  missing from the measurement. Starting such notes at the first step
  played would make section previews truthful.
- The analyzer prints only the first eight click positions. With a full
  list (or a count per bar) a section could confirm that every click is a
  scored tick instead of inferring it from the total.

- (Fixed in the harness since; kept for the record.) `analyze.flat_tops` reported the crest of any clean sub-bass sine above
  -14.7 dBFS as "flat-topped (limiting or clipping)": at 49 Hz about a
  hundred consecutive samples are within 0.2% of each other. Because the
  driver fails the palette stage on that word, the whole piece has to be
  mixed some 10 dB quieter than the -3 dBFS the instructions allow. A test
  that the run is exactly flat, or that ignores runs shaped like a sine
  crest, would remove the limit.
- `pattern_volume` in a song's `[fx]` table measured as having no effect on
  this Digitone (127, 115 and 100 gave the same level within 0.2 dB), while
  the same parameter in `[fx.automation]` works.
- The side file's `song_start` is about half a step (45 to 75 ms) later
  than where the notes are in the recording, so bar tables are shifted by
  that much: a note on a downbeat is counted partly in the bar before.
- The voice estimate uses a track's starting `amp_decay` and `amp_release`
  even when they are automated.
- `preview --audition` can only play `audition.py`; a way to preview any
  scratch file would save copying experiments over it.
