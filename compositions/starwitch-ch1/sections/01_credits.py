"""credits: 25 bars, 0:00 to 0:25. The Queen's floor, and her two-note fall.

Under the title, the author and the disclaimer: a drone on G that fades in,
one dark pad note over it, and VERDICT once, slow, in the bass (Db2 falling
to G1). Nobody can read it yet. At 0:21 the narrator stops and so does the
music, dead; bars 22 to 25 hold no notes.

A bar is one second and 8 steps. By design:

  bars 1-8    drone G1 alone, rising from nothing over six bars; from bar 5
              a single pad note, G2, comes up under it (no fifth yet)
  bars 9-12   VERDICT, first note: the floor moves to Db2. The pad's G2 is
              now a tritone over the bass: the Queen's interval, stated once
  bars 13-21  VERDICT, second note: G1 again. The pad gains its fifth (D3) on
              the arrival, the only "resolution" in the section, and its
              filter, which has been opening since bar 5, closes again
  bar 22      (0:21, step 168) everything stops, with a short release
  bars 22-25  nothing (measured: no reverb tail either; see the send below)

Three timescales: the fade (6 bars), the fall (4 + 9 bars), and the pad's
filter, one slow arch across the whole section with its top at the arrival.

Tracks 1 and 4 are silent. Voices: 3, and 4 for the half second in which
one drone note's release crosses the next one's attack.
"""
import common as c

STOP = 168            # 0:21, bar 22 step 0: the cue

# Levels. The ladder's 2 is -35 dBFS for the row 0:00 to 0:21; the row
# includes the fade-in, so the held level sits a little above it.
DRONE_VELOCITY = 38
PAD_VELOCITY = 46


def compose(sec, s):
    bar = sec.bar

    # ---------------------------------------------------------------- track 2: the floor
    # DRONE is the starting state (attack 1 s, release half a second).
    #
    # The fade over bars 1 to 6: `volume` from 22 to the state's 64. Level
    # goes roughly with the square of `volume`, so this is about 18 dB.
    sec.curve(2, "volume", [(0, 22), (bar(7), c.DRONE["volume"])])

    # G1, bars 1 to 8. It ends 2 steps after the Db starts, so its release
    # crosses the Db's one-second attack and the floor moves without a gap.
    sec.note(2, 0, "G1", bar(9) + 2, DRONE_VELOCITY)

    # VERDICT: Db2 at bar 9, G1 at bar 13. Its two notes are a measure each
    # in common.py; here they are slowed to a phrase each (stretch by 2), and
    # the second is held as the drone until the stop.
    verdict = c.stretch(c.VERDICT, 2)                    # Db2 at 0, G1 at 32
    db2, g1 = verdict
    sec.note(2, bar(9) + db2[0], db2[1], 32 + 2, DRONE_VELOCITY)          # bars 9-12, overlapping the G by 2 steps
    sec.note(2, bar(9) + g1[0], g1[1], STOP - bar(13), DRONE_VELOCITY)    # bars 13-21: the drone note restruck

    # A little more of the second and third harmonic on the Db, so that the
    # one moving note is the one with an edge; back to the drone's value
    # while the G sounds.
    sec.curve(2, "a_level", [(bar(8), c.DRONE["a_level"]), (bar(10), 64), (bar(12), 64), (bar(14), c.DRONE["a_level"])])

    # ---------------------------------------------------------------- track 3: the pad
    # PAD is the starting state (attack 1 s, no drive, reverb send 50).
    #
    # G2 alone from bar 5; D3 joins on the arrival at bar 13. Both end at
    # the stop.
    sec.note(3, bar(5), "G2", STOP - bar(5), PAD_VELOCITY)
    sec.note(3, bar(13), "D3", STOP - bar(13), PAD_VELOCITY - 6)

    # The filter: one arch over the section. Very dark at the entry (at 40
    # a note is close to a sine), the state's 50 at the arrival, down a
    # little under the last of the disclaimer.
    sec.curve(3, "filter_freq", [(0, 40), (bar(5), 40), (bar(13), c.PAD["filter_freq"]), (bar(15), c.PAD["filter_freq"]),
                                 (bar(21), 47)])

    # The reverb send: from the state's 50 up to 112 by the stop, so that
    # the room grows while the filter closes (process E: at its widest, but
    # quiet). It was meant to leave a tail after the stop and, measured, it
    # does not: with the send at 50 and with this ramp alike, bar 23 is
    # below -90 dBFS and bars 24 and 25 are digital silence. A pad this dark
    # is two near-sines at 98 and 147 Hz, and by that measurement the reverb
    # (`reverb_highpass` 24) returns almost nothing of them. The ramp stays
    # as the by-design widening; the silence after 0:21 is real silence.
    sec.curve(3, "reverb_send", [(bar(5), c.PAD["reverb_send"]), (bar(21), 112)])

    # ---------------------------------------------------------------- 0:21: the stop
    # Cue, on the step. Both tracks get a short release one bar before, so
    # the notes end in about 0.1 s and not in half a second (measured: bar 22
    # as a whole is 15 dB under bar 21, bar 23 is below -90 dBFS).
    sec.set(2, "amp_release", 12, at=bar(21))
    sec.set(3, "amp_release", 12, at=bar(21))

    # ---------------------------------------------------------------- bars 23-25: handing over
    # In the silence, everything is put back to its state so that `kneeling`
    # starts from known values: releases, the pad's filter.
    sec.set(2, "amp_release", c.DRONE["amp_release"], at=bar(23))
    sec.set(3, "amp_release", c.PAD["amp_release"], at=bar(23))
    sec.set(3, "filter_freq", c.PAD["filter_freq"], at=bar(23))
    sec.set(3, "reverb_send", c.PAD["reverb_send"], at=bar(25))        # late: the send feeds nothing by then
    # Track 1 has not sounded. It is set to IMPACT here, a bar and a half
    # before `kneeling` strikes its first note at 0:25, so that the next
    # section does not have to reach back across the boundary to do it.
    c.state(sec, 1, c.IMPACT, at=bar(24) + 4)
