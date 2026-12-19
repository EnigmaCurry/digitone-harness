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
`instruments.md` and `motifs.md`. `./compose.py build trial` prints no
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
of the three allowed. `./compose.py build trial` prints no PROBLEM lines.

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

## Harness wishes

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
