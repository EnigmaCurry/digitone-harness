"""kneeling: 33 bars, 0:25 to 0:58. One hit; the figure once more; then the first groove.

Out of four seconds in which only a reverb tail was left: one hit under the
chapter title, a chord with part of the Queen's drive whose drive is taken
out while it rings. The band answers it with the picked figure of
`credits`, once, on the lean (Ab). At 0:31 the figure's rhythm comes back
as something else: the first groove of the piece, palm-muted 16ths with
accents in fifths on CELL, a bass under the accents, a heartbeat for a kick
and a soft snare on the bar line CELL leaves empty. It walks the G round
once, then the walls close (a root a bar, a pulse a bar), then it is stuck
on Ab, and `flood` cuts it off there.

A bar is one second and 8 steps; a measure is 2 bars. The section sets its
own measure grid twice: from bar 1 (the hit) and again from bar 7 (the
cue at 0:31). By design:

  bars    track 3 (guitar)                 track 2 (bass)     track 1
  1-4     G2+D3+G3+D4 held, half driven,   G1 held            impact at bar 1;
          the drive going out (bars 1-3)                      heartbeat at bar 3
  5-6     clean: the figure, Ab3 Eb4 Ab4   Ab2 held           heartbeat at bar 5
  --- 0:31, bar 7: the groove. One line per measure -----------------------
  7-8     G   chugs on G2, fifths on CELL  G1 on CELL         lub-dub, snare on 8
  9-10    G
  11-12   Ab  (THRONE's lean)              Ab1
  13-14   G   no pickup: a breath
  15-16   G
  17-18   G   a little harder
  19-20   Db  (VERDICT) and a hole where   Db2
              the third hit was
  21-22   G   (VERDICT falls) no pickup    G1
  23-24   G | Ab   a root a bar            G1 | Ab1           a pulse in every
  25-26   G | Ab                                              bar: lub-dub,
  27-28   G | Ab                                              snare-dub
  29-30   G | Ab
  31-32   Ab  stuck                        Ab1
  33      Ab  half a measure, choked:      Ab1, one hit       lub-dub
              chugs to step 5, then a
              quarter of a second of air

The round of bars 7-22 is the one the bass walked under the credits; its
Db measure has the same hole the figure had there (credits bar 14).

Three timescales:
  - between repetitions: a pickup left out (bars 14 and 22), the hole in
    the Db measure, the measure before it a little harder;
  - the phrase: four measures and four measures (the round, its second
    half reaching Db), three and a half measures of two roots, two of one;
  - the section: the hit's drive going out over three bars; the chug's
    filter opening a little from bar 7 to the Db at bar 19 and the snare
    coming up with it, then nothing moving at all for the last fourteen
    bars. The harmonic rhythm is the slow change after that: a root every
    two bars, every bar, none.

Voices: the chord 4, bass 1, impact 1 (6); the groove: chug 1, fifth 1,
bass 1, kit 1 (4).
"""
import common as c

GROOVE_BAR = 7             # 0:31: the cue
CHOKE = 5                  # the last step of bar 33 on which guitar and bass play
# How long before a note its track's state is set. Measured in this section:
# with half a step, the heartbeat of bar 3 came out one take in two with the
# impact's level and decay (5 dB more below 150 Hz), and the first chug of
# bar 7 differed between takes; the kit's kick/snare switch at three eighths
# of a step did not take at all (common.drums). 1.5 steps and more were
# always in place.
LEAD = 1.5

# ---------------------------------------------------------------- the hit (bars 1-4)
# Track 3 part of the way from clean to WALL: struck with the impact, some
# drive and FM depth, wet. Every key of a track 3 state is here. The G3 and
# D4 on top are struck harder than the fifth under them, so that the chord
# stays in the middle register as it cleans (G2+D3 alone, clean, is two
# sines under 150 Hz: measured in the first take, the ringing chord fell to
# -37 in the speech band by bar 4).
HIT_CHORD = c.STEADY | dict(amp_attack=6, amp_decay=127, amp_sustain=127, amp_release=16, a_level=72, drive=50,
                            filter_freq=84, volume=64, reverb_send=70)
HIT_NOTES = (("G2", 48), ("D3", 56), ("G3", 92), ("D4", 84))
HIT_END = 29               # bar 4 step 5: the chord is let go, and the bass with it
CLEANED = dict(drive=0, a_level=68, filter_freq=110, reverb_send=30)      # where the ringing chord has got to by bar 4
# Track 2: the bass line's own sound (LINE) an octave under where it walked,
# and turned down from LINE's 60: G1 is all weight, and at 58 to 70 the row
# measured 2 to 3 dB over its level with nothing gained in the speech band.
# The Ab2 of bars 5-6 is played at the same setting.
HIT_BASS = c.LINE | dict(volume=48)
IMPACT_VELOCITY = 50

# ---------------------------------------------------------------- the figure (bars 5-6)
FIGURE_GUITAR = c.CLEAN | dict(volume=76)     # as `credits` played it
AB_SHAPE = (0, 7, 12)      # Ab3 Eb4 Ab4: the lean, as in credits bars 5-6 and 17-18

# ---------------------------------------------------------------- the groove (bars 7-33)
# The audition's bars 19-22, which measured -23.1 with the speech band at
# -29.5: GROOVE, the muted bass at 0.55 of its velocities, the kit soft.
KIT_SOFT = c.KIT | dict(volume=100, drive=20)
KICK = "G1"
LUB, DUB = 72, 56
BASS_SCALE = 0.55
FILTER_START = 68          # the chug's filter at bar 7 ...
FILTER_OPEN = 72           # ... and at bar 19, where it stays (GROOVE has 70)

# One line per measure: (root of its first bar, root of its second bar,
# pickup, hole, accent velocity, plain velocity). Guitar pitches; the bass
# is an octave below.
G, AB, DB = "G2", "Ab2", "Db3"
ROUND = [
    (G, G, True, False, 100, 78),       # bars 7-8
    (G, G, True, False, 100, 78),       # 9-10
    (AB, AB, True, False, 100, 78),     # 11-12  the lean
    (G, G, False, False, 100, 78),      # 13-14  no pickup: the first half ends on a breath
    (G, G, True, False, 100, 78),       # 15-16
    (G, G, True, False, 106, 80),       # 17-18  harder, into the Db
    (DB, DB, True, True, 100, 78),      # 19-20  VERDICT's Db, a fifth higher; the hole
    (G, G, False, False, 100, 78),      # 21-22  VERDICT's G; no pickup
]
WALLS = [(G, AB, True, False, 100, 78)] * 4   # 23-30  the walls close: a root a bar
STUCK = [(AB, AB, True, False, 100, 78)] * 2  # 31-32 and the half measure of bar 33
GROOVE = ROUND + WALLS + STUCK
HOLE = range(10, 14)       # the steps left empty in the Db measure (credits left out the hit at 10)


def guitar_measure(first, second, pickup, hole, accent, plain):
    """One measure of the groove for track 3: muted 16ths with accents in
    fifths on CELL, the first bar on one root and the second on another."""
    def half(root, lo, hi):
        m = c.muted(root, sixteenths=True, fifths=True, accent_velocity=accent, velocity=plain, length=2)
        return [n for n in m if lo <= n[0] < hi]
    out = half(first, 0, 8) + half(second, 8, 16)
    if hole:
        out = [n for n in out if n[0] not in HOLE]
    if not pickup:                       # step 14 stays, as a plain chug on the root alone
        root = c.midi(second)
        out = [n for n in out if n[0] != 14] + [(14, root, 0.7, plain)]
    # the chug on the snare's bar line gives way to it
    return sorted((st, p, ln, v - 10 if st == 8 else v) for st, p, ln, v in out)


def bass_measure(first, second, pickup, hole):
    """The bass under the accents: CELL an octave below the guitar."""
    lo, hi = c.midi(first) - 12, c.midi(second) - 12
    m = c.scale(c.cell([lo, lo, hi, hi]), velocity=BASS_SCALE)
    if hole:
        m = [n for n in m if n[0] != 10]
    if not pickup:
        m = [n for n in m if n[0] != 14]
    return m


def compose(sec, s):
    bar = sec.bar
    END = sec.steps                      # 264: 0:58, where `flood` cuts in
    G0 = bar(GROOVE_BAR)                 # 48: 0:31

    # ================================================================ before the hit
    # `credits` left track 1 in IMPACT, tracks 2 and 3 in LINE and CLEAN,
    # all silent since 0:21. A state needs time to be in place (LEAD,
    # above), and there is plenty here: a bar before the hit, the two
    # tracks a quarter of a bar apart so their messages do not pile up.
    # (`credits` set its last values at step -16 and -12.)
    c.state(sec, 3, HIT_CHORD, at=-8)
    c.state(sec, 2, HIT_BASS, at=-6)

    # ================================================================ bars 1-4 (0:25): the hit
    # Cue, on the step. Three things at once, all on G: the impact, the
    # bass an octave under where it walked, the Queen's fifth with an
    # octave on top. The reverb is as `credits` left it for its last chord
    # (high-pass 0, decay 110): the hit is in the same hall.
    sec.note(1, 0, c.IMPACT_NOTE, 4, IMPACT_VELOCITY)
    sec.note(2, 0, "G1", HIT_END, 96)
    for pitch, vel in HIT_NOTES:
        sec.note(3, 0, pitch, HIT_END, vel)
    # The drive is taken out of the ringing chord (process D, shown once):
    # by bar 4 it is the clean guitar holding G, and the filter has opened
    # as the drive left so that what remains is still heard.
    for name, value in CLEANED.items():
        sec.ramp(3, name, to=value, start=4, end=bar(4))

    # Track 1 becomes the kit, played soft, while the impact's tail is in
    # the reverb (the note is let go at step 4 and its release is over by
    # about step 9): half a bar before the first heartbeat.
    c.state(sec, 1, KIT_SOFT, at=bar(3) - 4)
    hits = [(bar(3), "k", LUB), (bar(3) + 3, "k", DUB),          # the heartbeat, twice, a measure apart:
            (bar(5), "k", LUB), (bar(5) + 3, "k", DUB)]          # the pulse the groove will have

    # ================================================================ bars 5-6: the figure, once
    # The band's own figure, picked clean on the lean (Ab3 Eb4 Ab4 over
    # the bass's Ab2), as it was twice under the credits. No pickup, and
    # the last note short: the track has to be silent to become the chug.
    # The chord's release (16) is over about a step after HIT_END; the
    # clean state goes in half a step after that, LEAD before the figure.
    c.state(sec, 3, FIGURE_GUITAR, at=bar(5) - LEAD)
    fig = c.figure("Ab3", AB_SHAPE, pickup=False, velocity=0.96)
    fig = [(st, p, 3 if st == 10 else ln, v) for st, p, ln, v in fig]      # the last note ends at bar 6 step 5
    sec.notes(3, fig, at=bar(5))
    sec.note(2, bar(5), "Ab2", 12, 92)                           # ends at bar 6 step 4; falls to G with the groove

    # ================================================================ bar 7 (0:31): the groove
    # States in the gap the figure leaves (its last note and the bass's Ab
    # are over, releases included, by bar 6 step 6), one after another.
    # The room goes dry and close: no sends in GROOVE, BASS_MUTED or the
    # kit, and the reverb is put back as it started (the figure's last note
    # is the only thing in it, at send 30).
    filt = c.GROOVE | dict(filter_freq=FILTER_START)
    c.state(sec, 3, filt, at=G0 - 2)
    c.state(sec, 2, c.BASS_MUTED, at=G0 - LEAD)
    sec.set("fx", "reverb_highpass", c.FX_START["reverb_highpass"], at=G0 - 1)
    sec.set("fx", "reverb_decay", c.FX_START["reverb_decay"], at=G0 - 1)

    for m, (first, second, pickup, hole, accent, plain) in enumerate(GROOVE):
        at = G0 + m * c.MEASURE
        # The last measure is bar 33 alone, and it chokes: guitar and bass
        # stop after step 5 (the accent due on step 6 is not played) and the
        # kick's dub on step 3 is the last drum. Steps 6 and 7, a quarter
        # of a second, are empty on every track. This anticipates the cut
        # at 0:58 by a quarter of a beat, on purpose: `flood` needs its
        # three states in place for its first step, and a state takes more
        # than half a step to be in place (LEAD). By design it is the band
        # catching its breath on "Don't give up!", not a fade.
        last = at + c.MEASURE > END
        guitar = guitar_measure(first, second, pickup, hole, accent, plain)
        bass = bass_measure(first, second, pickup, hole)
        if last:
            guitar = [n for n in guitar if n[0] <= CHOKE]
            bass = [n for n in bass if n[0] <= CHOKE]
        sec.notes(3, guitar, at=at)
        sec.notes(2, bass, at=at)

        # Track 1. The round: lub-dub on the measure and the snare on its
        # second bar line, coming up a little through the round (62 to 70).
        # From bar 23 a pulse in every bar: the second bar's lub is the
        # snare, and a dub follows it.
        closing = m >= len(ROUND)
        snare = 70 if closing else 62 + m
        hits += [(at, "k", LUB), (at + 3, "k", DUB)]
        if not last:
            hits.append((at + 8, "s", snare))
            if closing:
                hits.append((at + 11, "k", DUB))
    c.drums(sec, hits, kick=KICK)

    # ================================================================ the slow change
    # The chug's filter opens a little from the cue to the Db (bar 19) and
    # then does not move again: from there on nothing in the section swells.
    sec.ramp(3, "filter_freq", to=FILTER_OPEN, start=G0, end=bar(19))
