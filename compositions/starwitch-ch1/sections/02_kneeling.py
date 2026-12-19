"""kneeling: 33 bars, 0:25 to 0:58. One hit, then the heartbeat.

Out of four seconds of real silence: one impact under the chapter title,
with the floor (G1) and the Queen's fifth (G2+D3) struck with a little
drive, the only drive in the section, which is taken out of the ringing
chord over the next five bars (process D shown once, briefly). Then, at
0:31, the bar line is heard for the first time, as a heartbeat (process A):
once a measure, and from bar 19 once a bar. Nothing here is a tune and
nothing is above 300 Hz on purpose: the row's weight is the drone and the
heart.

A bar is one second and 8 steps; a measure is 2 bars. By design:

  bar 1        (0:25) impact G1, drone G1, chord G2+D3 half-driven
  bars 2-6     nothing new: the chord's drive, FM depth and level go out,
               its filter closes; track 1 becomes the heart in the silence
  bars 7-14    (0:31) heartbeat once a measure (bars 7, 9, 11, 13); the
               drone comes up to its level and starts to tremble
  bars 15-18   the pad adds Ab2 against its G2: the flattened second, the
               first Ab of the piece (THRONE's second note, a minute early);
               heartbeat still once a measure, and one stray beat in bar 18
  bars 19-26   heartbeat every bar. The pad's fifth (D3) is taken away:
               only G2 and Ab2 are left, a semitone apart
  bars 27-33   the Ab is let go and the fifth comes back; the heartbeat
               goes on unchanged. No swell: every slow line has stopped
               moving by bar 30. The last heartbeat is bar 33, and `flood`
               cuts it off

Cycles, and where they stand at the end:
  heartbeat   16 steps from bar 7, then 8 steps from bar 19: always on the
              bar line, lub on step 0 and dub on step 3
  tremor      the drone's level dips once every 3 bars (24 steps) from bar
              9; eight dips, the last one over at bar 33 step 0
  the pad     one event every 4 to 8 bars (bars 15, 19, 27)

Voices: drone 1, pad 2 or 3, heart 1 (impact 1 in bars 1 to 3): 5 at most,
counting the long releases the build does not.
"""
import math

import common as c

# ---- levels (the ladder: row 0:25-0:31 is energy 3, -32; row 0:31-0:58 is 5, -26)
# (First take, with 72 / 64 and the drone at 76 to 82: rows -29.1 and -24.8.)
IMPACT_VELOCITY = 60
DRONE_VELOCITY = 80
CHORD_VELOCITY = 58
AB_VELOCITY = 52

DRONE_QUIET = 50       # track 2 `volume` under the title: the hit is the event, the floor is under it
DRONE_FULL = 68        # reached at bar 9
DRONE_TOP = 73         # reached at bar 27, and held

# The chord at bar 1: track 3 part of the way from PAD to WALL. A fast
# attack so that it is struck with the impact, some drive and FM depth, the
# filter a little open, more reverb. Every key of a track 3 state is here.
HIT_CHORD = dict(amp_attack=10, amp_decay=127, amp_sustain=127, amp_release=56, a_level=60, drive=45,
                 filter_freq=56, volume=72, reverb_send=80)
PAD_VOLUME = 52        # the pad's level once the hit has gone out of it: well under the drone
PAD_DARK = 44          # its filter at bar 7

TREMOR_PERIOD = 24     # steps: 3 bars, against the heartbeat's 2 and 1


def compose(sec, s):
    bar = sec.bar
    rng = s.rng("kneeling")
    END = sec.steps                                   # 264: 0:58, where `flood` cuts in

    # ================================================================ before the hit
    # `credits` left tracks 2 and 3 in DRONE and PAD and silent since 0:21.
    # One step before the boundary, in that silence, the chord's sound and
    # the drone's level are put in place. (Track 1 is already in IMPACT.)
    c.state(sec, 3, HIT_CHORD, at=-1)
    sec.set(2, "volume", DRONE_QUIET, at=-1)

    # ================================================================ bar 1 (0:25): the hit
    # Cue, on the step. Three things at once, all on G.
    sec.note(1, 0, c.IMPACT_NOTE, 4, IMPACT_VELOCITY)

    # Track 2, the floor: one G1 for the whole section, ending on the
    # boundary so that its half-second release is under `flood`'s first hit.
    # It has the drone's one-second attack; the impact is its front.
    sec.note(2, 0, "G1", END, DRONE_VELOCITY)

    # Track 3: G2 for the whole section (it stops half a bar early, see the
    # end); D3 until bar 19.
    PAD_END = END - 4
    sec.note(3, 0, "G2", PAD_END, CHORD_VELOCITY)
    sec.note(3, 0, "D3", bar(19) + 2, CHORD_VELOCITY - 4)        # 2 steps into bar 19: it leaves under the heartbeat

    # ================================================================ bars 1-6: the hit goes out of the chord
    # The held chord becomes the pad while it sounds: drive and FM depth
    # out, level and reverb down, filter closed further than PAD's. This is
    # the row's shape: loudest on its first step, falling for six bars.
    sec.ramp(3, "drive", to=0, start=4, end=bar(6))
    sec.ramp(3, "a_level", to=c.PAD["a_level"], start=4, end=bar(6))
    sec.ramp(3, "volume", to=PAD_VOLUME, start=4, end=bar(7))
    sec.ramp(3, "reverb_send", to=c.PAD["reverb_send"], start=bar(2), end=bar(6))
    # The slow attack is put back while nothing is struck (bar 2); the
    # next note on this track is the Ab at bar 15.
    sec.set(3, "amp_attack", c.PAD["amp_attack"], at=bar(2))

    # The pad's filter, one line for the whole section: closing after the
    # hit, opening slowly to its widest while the semitone is alone
    # (bars 19-26), closed a little again by bar 30 and then still.
    sec.curve(3, "filter_freq", [(4, HIT_CHORD["filter_freq"]), (bar(7), PAD_DARK), (bar(15), 47),
                                 (bar(22), 52), (bar(26), 52), (bar(30), 47)])

    # Track 1 becomes the heart in the silence: 5.5 bars after the impact
    # (its decay and release are over in about 2), 4 steps before the first
    # beat. The impact's reverb tail is already in the reverb and is not
    # touched by the send changing.
    c.state(sec, 1, c.HEART, at=bar(6) + 4)

    # ================================================================ track 2: level and tremor
    # Under the title the floor is low (50). It comes up across the cue at
    # bar 7 (bars 6 to 8: the step from energy 3 to 5 is mostly this), and
    # from bar 9 it trembles: a dip every 3 bars, by automation, so every
    # take is the same. The dips deepen (3 units of `volume` to 8) until
    # bar 27 and the top of the line rises (68 to 73) until bar 27; after
    # that neither changes. The line is back on its top at bar 33 step 0 and
    # stays there: nothing is moving at the boundary.
    TREMOR_START, TREMOR_END = bar(9), bar(33)                  # 24 bars: 8 dips
    GROW_END = bar(27)
    points = [(bar(6), DRONE_QUIET)]
    n = (TREMOR_END - TREMOR_START) * 2                         # a point every half step
    for i in range(n + 1):
        x = TREMOR_START + i / 2
        grown = min(1.0, (x - TREMOR_START) / (GROW_END - TREMOR_START))
        top = DRONE_FULL + (DRONE_TOP - DRONE_FULL) * grown
        depth = 3 + 5 * grown
        dip = 0.5 - 0.5 * math.cos(2 * math.pi * (x - TREMOR_START) / TREMOR_PERIOD)
        points.append((x, round(top - depth * dip, 2)))
    sec.curve(2, "volume", points)

    # ================================================================ track 1: the heartbeat (process A begins)
    # Lub-dub on steps 0 and 3. Each beat's velocity is a little different
    # (a heart, not a machine), the dub always 22 under the lub; the lub
    # rises from 84 to 94 by bar 19 and then stays about there.
    def beat(base):
        v = base + rng.choice((-3, -1, 0, 0, 2, 3))
        return c.heartbeat(c.HEART_NOTE, v)

    # bars 7-18 (0:31): once a measure, on bars 7, 9, 11, 13, 15, 17.
    def slow(i, phrase):
        return beat(84 + 2 * i)                                  # 84 ... 94
    sec.repeat(1, c.heartbeat(), every=c.MEASURE, start=bar(7), end=bar(19), vary=slow)

    # bar 18: one beat out of turn, a lub with no dub, soft. The pulse is
    # about to double; this is the first time a bar line between two
    # heartbeats is filled.
    sec.note(1, bar(18), c.HEART_NOTE, 1.5, 70)

    # bars 19-33: every bar. Unchanged to the end; the dub is dropped once
    # (bar 24) and the lub leans once (bar 27, where the fifth returns) so
    # that fifteen bars are not fifteen copies.
    def fast(i, phrase):
        b = 19 + i
        p = beat(94)
        if b == 24:
            return c.thin(p, (0,))
        if b == 27:
            return c.accent(p, (100, 74))
        return p
    sec.repeat(1, c.heartbeat(), every=c.BAR, start=bar(19), end=END, vary=fast)
    # The last heartbeat is bar 33, steps 0 and 3: over by step 5 (HEART's
    # decay and release are short), so track 1 is silent for the last three
    # steps and `flood` can set IMPACT there.

    # ================================================================ track 3: the semitone
    # bars 15-26: Ab2 against the held G2, with the pad's one-second attack.
    # The first Ab of the piece. From bar 19 the D3 is gone and the two
    # notes a semitone apart are all the pad is (98 and 104 Hz: by design a
    # slow beating, about 6 a second, under the heartbeat).
    sec.note(3, bar(15), "Ab2", bar(27) - bar(15), AB_VELOCITY)
    # bar 27: the Ab is let go and the fifth comes back, soft. `flood`'s
    # wall starts on this G2+D3.
    sec.note(3, bar(27), "D3", PAD_END - bar(27), CHORD_VELOCITY - 10)

    # ================================================================ bar 33: handing over
    # No swell. The pad stops half a bar before the cut (PAD_END, bar 33
    # step 4) with a shorter release, so that track 3 is nearly silent when
    # `flood` sets WALL on it: a choice, half a bar early, and by level a
    # small one (the pad is the quietest thing sounding). The drone and the
    # last heartbeat run to the boundary.
    sec.set(3, "amp_release", 30, at=bar(32))
