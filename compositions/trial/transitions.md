# Slack Water: transitions

Written in the transitions stage, 2026-12-19. One entry per boundary: what
the join does (by design), what was measured before and after this stage's
changes, and what a listener should check. Nobody has heard any of it.

## How to read the measurements

- **A boundary preview does not sound notes struck before it starts.** The
  pad's G4 and A4 are held for many bars (struck in song bars 3, 16, 30, 59
  and 82), so in `previews/into-eddies`, `into-slack`, `into-turn`,
  `into-open` and `into-estuary` the bars before the boundary are missing
  two of the pad's three voices and read low, mostly in the mid band. The
  step that `into-eddies` shows at bar 31 (mid 11 to 16), and the 3 to 4 dB
  by which `into-slack` reads `slack` too quiet, are that and nothing in the
  music. Only `into-current` is truthful as it stands.
- For each join I therefore give figures from a take that starts early
  enough to have the held notes: `previews/bars-16-36`, `bars-30-56` (two
  takes; the first is kept as `bars-30-56-take1.txt`), `bars-59-86`,
  `bars-82-106`, and for `turn` the earlier `bars-30-60` and `turn`.
- The driver's recordings as they were before this stage are kept for the
  three boundaries I re-recorded: `previews/into-current-before.txt`,
  `into-eddies-before.txt`, `into-slack-before.txt`. The other three
  `into-*` files are the driver's own, unchanged.
- **Takes differ.** Two takes of the same score differed by up to 1.5 dB in
  single bars of `slack` (and by 2.8 dB in one bar of a preview without the
  pad). Where two tracks sound the same pitch (the tune's G4 and A4 against
  the pad's, the tune's D5 against track 4's) the sum depends on how the two
  line up in that take. Differences under about 1 dB in one bar are not
  evidence of anything.

All figures are RMS in dBFS per bar unless a band is named; band figures
are the analyzer's relative dB.

## Summary

| Boundary | Song bar | Kind of join (by design) | Changed in this stage |
|---|---|---|---|
| `sluice` to `current` | 13 | nothing announces it; a tick where none has been | no |
| `current` to `eddies` | 29 | a hole, and now a far note in it that returns near two bars later; process A as one curve | yes |
| `eddies` to `slack` | 49 | an eight-bar dissolve around a held note | yes, a little |
| `slack` to `turn` | 59 | the one break in the piece: an unfinished phrase finished by the downbeat | no |
| `turn` to `open` | 83 | a thinning that continues; a parameter line shared by both sections | no |
| `open` to `estuary` | 99 | a held note taken into a new chord; a cadence in the bass | no |

Four of the six were left as their sections wrote them. That is a finding,
not an omission: each section stage had read the state the last one left
and measured its own boundary, and with the held notes sounding none of the
four shows a step, a missing band or a moving parameter that jumps. The
joins also do not share a method (see the middle column), so I did not add
gestures to them.

---

## 1. `sluice` to `current` (song bar 13, 0:24)

**By design.** There is no fill and no gap. `sluice` bars 11 and 12 are
alike; the pad's G4 and A4, struck in bar 3, ring on for three bars into
`current`; the dark chord falls back from Eb to D and the bass from F to G
across the bar line. What changes is small and comes one thing at a time
inside `current` bar 1: a soft thud on step 8 (velocity 76, rising), and on
step 12 a tick where no tick has ever been, because the figure has started
again after 12 steps. Every sound parameter starts from the value `sluice`
left; the thud's pitch drop, the drive and process A all begin at zero
slope on step 0.

**Measured** (`into-current`, truthful; before and after agree within 0.1
dB in every bar). `sluice` bars 11-12: -23.9, -23.4. `current` bars 1-4:
-23.4, -23.1, -23.1, -22.5, then rising to -21.0 by bar 8. Low band 14.0 to
14.9 to 16.2 (the thud gaining beats), mid band 14.3 to 13.8 to 14.3.
Stereo within 0.2 dB of centre. No step at the boundary.

**Changed.** Nothing in the notes. Process A's values inside `current` are
slightly different (see the next entry); the first bars are within 0.1 dB
of the earlier take.

**For the listener.** 0:24: can the boundary be heard at all before the
tick on beat 4 of the first bar? It should not be.

## 2. `current` to `eddies` (song bar 29, 0:56)

**By design.** The tick cell runs straight through (the boundary falls 4
steps into a statement), the pad's pair is held through, the harmony turns
from the dark chord over F back to D over G, and process A carries on. The
announcement is in `current` bar 16: the kick leaves out beat 4.

Two things were wrong with it as a join.

- *The return of track 4 was not prepared.* The hole on beat 4 of bar 16
  was meant to point at track 4's entry, but that entry is two full bars of
  unbroken kick later (`eddies` bar 3), and the voice had been gone for 16
  bars. Now the far voice of `sluice` (centre, all reverb, no echoes) plays
  one D5 in the hole: 3 steps, velocity 60. Two bars later the same voice
  plays the same D5 over the same chord and bass (P2 over F), but at
  mid-distance, from the right and with its echoes. The return is an
  approach in two steps instead of a new entrance, and it is the far voice
  that survives the boundary: the note ends one step before it and its
  release and reverb cross it. `eddies` now moves track 4 to mid-distance
  on its step 8, not step 0, so that nothing is changed under that release.
- *Process A had a corner exactly on the boundary.* It was written as two
  straight lines, a third of the way in the 16 bars of `current` and two
  thirds in the next 16: every one of its five parameters began to move
  twice as fast on `eddies` bar 1 step 0. It is now one curve over the 32
  bars (`common.tick_line`), bent so that the boundary still falls at a
  third of the way. From the generated automation, track 2 `volume` per
  bar: -1.03, -1.12 before the boundary and -1.20, -1.28 after it (it was
  -0.73 then -1.46). The values at the boundary are unchanged
  (`tick_at(1/3)`); inside `current` the ticks stay noise a little longer
  (at bar 9, 11% of the way instead of 17%), and in `eddies` the difference
  is never more than about 3%.

**Measured before** (`into-eddies-before`, pair missing until bar 30; and
the section stages' truthful take, `bars-16-48`). Truthful: `current` bar
16 -21.1, `eddies` bars 1-3 -20.9, -20.6, -20.4.

**Measured after** (`bars-16-36`, the pair sounding). `current` bars 9-16:
-20.9 to -20.7, bar 16 -20.9. `eddies` bars 1-4: -20.8, -20.7, -20.3, -20.5.
Mid band 15.4, then 15.7, 14.8, 16.2; low band 17.4, then 18.0, 19.1 (the
bass's first Bb), 18.7. Stereo within 0.1 dB of centre until track 4 enters
on the right in bar 3 (-0.1). No step. The far D5, step by step
(`tools/partials.py`): absent at -62 dBFS on steps 10-11 of bar 16, then
-30, -30, -30, -32 on steps 12-15 (the pad's G4 is at -28 in the same
steps), and -36 falling to -43 over the first four steps of `eddies`. The
bar is 0.2 dB louder than in the earlier take, within what takes differ by.
Voices: the build's estimate does not reach 8 anywhere before `open`.

**For the listener.** 0:55: is the far note heard, and is it the voice of
the first minute? 0:59: does the note from the right sound like the same
voice come closer? If the far D5 gives the tune away too early (the ticks
are still mostly noise there), lower `FAR_D`'s velocity in
`sections/02_current.py` or remove it; nothing else depends on it.

## 3. `eddies` to `slack` (song bar 49, 1:36)

**By design.** The transition is eight bars long and the boundary is in
the middle of it. From `eddies` bar 17 the harmony stops turning (Eb to the
end), the kick softens, loses beats 2 and 4 (bar 19) and then everything
but one downbeat (bar 20): the last kick is 16 steps *before* the boundary.
The tune trails more echoes as it is exposed. Track 4 takes the tune's last
D5 in unison (bar 20 step 12) and holds it for two bars into `slack`,
fading under the tune; the pad's pair is held through for nine more bars;
the Eb is let go on the last step and never comes back. The tick cell
completes its 48th statement on the last step, so the half-speed tune
begins on `slack`'s downbeat without a seam. The room starts to deepen from
`slack` bar 1 and the width closes over eight bars.

**What was wrong.** With the kick gone, the one held note on track 4 was
enough to make the first bar of the stillness as loud as the last bar of
the current, and it had more mid band than any bar of the dissolve. The
plan (`concept.md`) also called this a "sudden drop", which the score never
was; that line now says what the score does.

**Changed.** The held D5 is played at velocity 66, not 76 (about 1.8 dB),
and its fade in `slack` reaches `volume` 58 on beat 4 of bar 1 instead of
at the bar line. Nothing else.

**Measured before** (`bars-30-60`, the pair sounding). `eddies` bars 17-20:
-19.6, -19.9, -20.8, -21.7. `slack` bars 1-5: -21.5, -22.1, -24.5, -25.3,
-26.9. Mid band 18.3 in `eddies` bar 20 and 20.2 in `slack` bar 1. Stereo
-1.0 (right) in `slack` bar 1.

**Measured after** (`bars-30-56`, two takes). `eddies` bars 19-20: -21.0,
-21.6 in both. `slack` bars 1-5: -22.0, -22.9, -25.6, -25.5, -25.4 and
-22.7, -22.7, -25.6, -25.1, -25.0. Mid band in `slack` bar 1: 19.3 and 18.5
against 18.1 and 18.2 in the bar before. Stereo -0.7 and -0.8. So the
descent now continues across the boundary by 0.4 and 1.1 dB where it was
level (+0.2); given how much takes differ, read that as "no longer a step
up" and not as a measured size. The low band falls from 13.5 to below -25
at the boundary: that is the kick's last note, by plan.

**For the listener.** 1:34 to 1:40: is there a moment where the current is
felt to stop, and where is it? By design it is the last kick (1:34), not
the bar line. In `slack` bar 2 the tune's D5 and track 4's D5 are the same
pitch: in one recording without the pad that bar came out 2.8 dB different
between takes, so listen for the two notes cancelling or swelling there
(1:38).

## 4. `slack` to `turn` (song bar 59, 1:56)

**By design.** The one place where the plan wants a break, and the most
important moment of the piece. `slack` does not end: its seventh statement
of the tune is cut off after three notes, the pad is let go a bar early so
that the last beat is one A4 and the room, and the echoes are turned down
over the last two bars so the downbeat is clean. `turn` bar 1 step 0 is the
kick, absent for ten bars, with the D5 the statement owed; the E5, the note
withheld since the start, follows on beat 3; the bright chord comes up under
it with the pad's slow attack. What survives is the phrase itself, and the
last A4's decay and echoes (on `turn` steps 2, 5 and 8). The room `slack`
built (reverb mix 112, decay 96) is still there for that first bar and is
taken back over three.

**Measured** (`bars-30-60` for `slack` with its pad; `into-turn`, truthful
from the boundary on, since nothing struck before `slack` bar 10 is still
held). `slack` bars 8-10: -24.6, -25.7, -28.2. `turn` bars 1-4: -19.5,
-19.2, -19.6, -19.4. A step of 8.7 dB (10 in `into-turn`, whose `slack`
bars lack the pad), which the analyzer lists as a level change and the plan
asks for. Low band from nothing to 19.0. Peak in `turn` bar 1 -8.7 dBFS.
Stereo within 0.5 dB of centre.

**Changed.** Nothing. The values at the boundary were checked against
`continuity.md` and agree.

**For the listener.** 1:54 to 1:58: is the last beat of `slack` empty enough
to make the downbeat land, and is the D5 on the downbeat heard as the end
of the phrase that was left hanging, or only as the start of something
loud? Does the kick sit in the long reverb of that first bar or fight it?

## 5. `turn` to `open` (song bar 83, 2:44)

**By design.** No break. Everything `open` does has been started in
`turn`'s last eight bars: the tune has lost its Bb and thrown single notes
up an octave (in `open` it is all up there); the kick's beats 2 and 4 have
faded to 30 under beats 1 and 3 (in `open` they are not played); the pitch
drop has shrunk half-way back to the thud on a line that ends exactly on
the boundary, and `open` continues it at the same slope for eight more
bars; track 4 has played the head of the tune at half speed (bars 19-20)
and been brought near in the silence after it. The pad's pair is struck
again a beat before the boundary so that its slow attack arrives on the
downbeat, and is then held for 15 bars. The one new thing on `open`'s
downbeat is track 4, close, beginning the whole tune.

**Measured** (`bars-59-86`, with the pair sounding throughout; the
driver's `into-open` lacks it in the `turn` bars and shows a step in the
mid band, 14.0 to 16.8, that is not in the music). `turn` bars 21-24:
-19.6, -19.4, -20.2, -20.5. `open` bars 1-4: -21.2, -20.8, -21.8, -21.7.
Mid band 17.2, 16.9, then 16.7, 17.4. Low band 18.2, 18.0, then 17.6, 17.4.
High band 5.3 then 3.9; air -7.0 then -9.4 (the tune leaving its octave).
Stereo +0.4 (left) to 0.0 to -0.4 as track 4 enters on the right.

**Changed.** Nothing.

**For the listener.** 2:44: the level falls 0.7 dB over the bar line while
a new close voice enters. Is the entry of that voice heard as an arrival,
or is it covered by the echoes of the tune's last low notes (they are the
strongest echoes the tune has had)?

## 6. `open` to `estuary` (song bar 99, 3:16)

**By design.** A cadence and a hand-over. `open` bar 16 lets the whole pad
go on its first beat, under track 4's last note of the tune, E5, at quarter
speed: that bar is thud, E5 and the room. The bass's last note is C; the
first note of `estuary` is G, the only fall of a fourth in the piece. The
four-note chord is struck with it, its top note two steps late and on the
same E5, so track 4's note is taken into the chord and ends four steps in.
Nothing is prepared by a sweep or a fade here: the preparation is one bar
without the pad.

**Measured** (`bars-82-106`, with the pair sounding; `into-estuary` reads
`open` about 2 dB low for want of it). `open` bars 13-16: -22.9, -23.8,
-23.5, -24.4. `estuary` bars 1-4: -25.5, -26.2, -26.8, -27.9. Mid band
16.6, 15.1, 15.4, 14.3, then 12.4, 11.1, 10.1, 9.4: one descent, about a
dB a bar, through the boundary. Low band 13.1 then 12.8. Stereo -1.3
(right) in `open` bar 16, where track 4 stands alone at pan 74, then -0.6,
+0.1 as the chord takes the note over at centre. No click is listed after
song bar 84 (the 8 in this take are in bars 80 to 84, on onsets of track 2
that fall with a kick, as the `open` stage found). After the last bar of
the piece -44.2.

**Changed.** Nothing.

**For the listener.** 3:14 to 3:18: does the chord arrive as the same pad
come back wider, or as a new instrument? Is the lean to the right in the
bar before it heard as the voice standing alone, or as the picture tipping?

---

## The long processes through the joins

Checked in the generated automation (`tools/dump.py`) and against the
tables in `continuity.md`, which agree at every boundary.

- **A, ticks to tune.** One curve from `current` bar 1 to `eddies` bar 17,
  now without a corner at the boundary (entry 2). Complete at `eddies` bar
  17, four bars before the tune is exposed.
- **B, the sixth.** Eb last sounds on `eddies`' last step; no Eb or E in
  `slack`; E5 first on `turn` bar 1 step 8. Unchanged. The new far D5 is
  not a sixth and sits over the dark chord as track 4's D5 does two bars
  later.
- **C, twelve against sixteen.** The cell crosses `current`/`eddies` in
  mid-statement, is on the downbeat at `slack`, is cut at `slack`/`turn`
  and finished there. Unchanged.
- **D, the room.** Reverb decay 62, 70, 80, 96, 96, 112 at the six
  boundaries; delay feedback 30, 30, 45, 35, 46, 40; pans centre, centre,
  54 and 72, centre, 46 and 88, 40 and 74. No value jumps at a boundary;
  the only parameters set in a step are track 4's (now on `eddies` step 8
  and on `turn` step 0) and the pad's release (`turn` step 0), each while
  that track is silent.
- **E, the far voice.** Two notes far (`sluice`); now one more far, on
  `current`'s last beat; mid from `eddies` bar 3; far again in `slack`;
  between mid and near in `turn`; near in `open`; far in `estuary`.
