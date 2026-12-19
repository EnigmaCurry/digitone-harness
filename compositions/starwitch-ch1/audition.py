"""What a Weak Witch Can Do: the palette, for a listener. 60 bars of one second each.

  0:00  bars 1-3    track 1 as the heartbeat (lub-dub, once a bar)
  0:03  bars 4-6    track 1 as the brass clock: tick on the bar line, tock between
  0:06  bar 7       track 1 as the armoured feet (two clanks)
  0:07  bars 8-10   track 1 as an impact, in the reverb
  0:10  bars 11-13  track 2 as the drone (G1)
  0:13  bars 14-17  track 2 as the muted bass on CELL (D1), the mute coming
                    off through the second measure
  0:17  bars 18-21  track 3 as the dark pad (G2+D3), its filter opening
  0:21  bars 22-25  track 3, the same fifth as muted chugs on CELL, turning
                    into the driven riff sound: drive, FM depth, decay and
                    filter all rising over four bars (process D, compressed)
  0:25  bars 26-31  track 4 far back: TEARS (Bb5, Ab5, G5) over the drone
  0:31  bars 32-34  track 4 as SWISH: noise, centre to the left and away
  0:36  bars 37-43  the Queen: THRONE twice on its 27-step cycle (bass, wall
                    in fifths, impacts, the shriek bending upward), wet;
                    stops dead at bar 44
  0:45  bars 46-49  Amelia's grid: the clock tick and CELL on a muted bass B
  0:49  bars 50-57  MOUSE at full weight, twice: kick and snare, bass, driven
                    fifths with chugs; the second time with hats and the
                    lead doubling the theme
  0:57  bars 58-60  one last B; the drive is taken out of the ringing chord;
                    a single far B
"""
import common as c


def compose(sec, s):
    bar = sec.bar

    # ---- track 1: heartbeat, clock, clank, impact
    for b in (1, 2, 3):
        sec.notes(1, c.heartbeat(), at=bar(b))
    c.state(sec, 1, c.TICK, at=bar(4) - 0.5)
    for b in (4, 5, 6):
        sec.note(1, bar(b), c.CLOCK_NOTE, 1, 100)
        sec.note(1, bar(b) + 4, c.TOCK_NOTE, 1, 70)
    c.state(sec, 1, c.CLANK, at=bar(7) - 0.5)
    sec.note(1, bar(7), c.CLANK_NOTE, 1, 104)
    sec.note(1, bar(7) + 4, c.CLANK_NOTE, 1, 84)
    c.state(sec, "fx", c.REVERB_VAST, at=bar(7))
    c.state(sec, 1, c.IMPACT, at=bar(8) - 0.5)
    sec.note(1, bar(8), c.IMPACT_NOTE, 4, 110)

    # ---- track 2: drone, then the muted bass opening
    sec.note(2, bar(11), "G1", 22, 90)
    c.state(sec, 2, c.BASS_MUTED, at=bar(14) - 0.5)
    sec.notes(2, c.cell("D1"), at=bar(14))
    sec.notes(2, c.cell("D1", length=3), at=bar(16))
    c.morph(sec, 2, c.BASS_OPEN, bar(16), bar(18) - 1)

    # ---- track 3: pad, then chug to riff on the same fifth
    sec.note(3, bar(18), c.fifth("G2"), 30, 96)
    sec.ramp(3, "filter_freq", to=70, start=bar(18), end=bar(21) + 4)
    c.state(sec, 3, c.CHUG, at=bar(22) - 0.4)
    for b in (22, 24):
        sec.notes(3, c.riff("G2", measures=(0,)), at=bar(b))
    c.morph(sec, 3, c.RIFF, bar(22), bar(25) + 4)

    # ---- track 4: TEARS over the drone, then SWISH
    c.state(sec, 2, c.DRONE, at=bar(26) - 0.5)
    c.state(sec, 3, c.PAD, at=bar(26) + 2)
    sec.note(2, bar(26), "G1", 60, 60)
    sec.notes(4, c.tears("G5", every=13, length=11), at=bar(26))     # a little faster than in the piece
    c.state(sec, 4, c.SWISH_STATE, at=bar(32) - 0.5)
    c.swish(sec, bar(32))

    # ---- the Queen: THRONE, wet, out of time
    for track, st in ((1, c.IMPACT), (2, c.VERDICT_BASS), (3, c.WALL), (4, c.SHRIEK)):
        c.state(sec, track, st, at=bar(36) + (1 if track == 4 else 0))
    for i in range(2):
        at = bar(37) + i * c.THRONE_CYCLE
        c.throne(sec, 2, at)
        c.throne(sec, 3, at, up=12, fifths=True)
        sec.note(1, at, c.IMPACT_NOTE, 4, 112 - 12 * i)
    sec.note(4, bar(38), c.SHRIEK_NOTES[0], 42, 84)
    sec.bend(4, [(bar(38), 0), (bar(43), 1)])
    sec.bend(4, [(bar(45), 0)])
    for track in (2, 3, 4):                               # the stop at bar 44 is a stop
        sec.set(track, "reverb_send", 0, at=bar(44))
    c.state(sec, "fx", c.REVERB_ROOM, at=bar(45))

    # ---- Amelia's grid: tick and CELL
    c.state(sec, 1, c.TICK, at=bar(45))
    c.state(sec, 2, c.BASS_MUTED, at=bar(45))
    c.state(sec, 3, c.CHUG, at=bar(45))
    c.state(sec, 4, c.LEAD, at=bar(45) + 4)
    for b in (46, 47, 48, 49):
        sec.note(1, bar(b), c.CLOCK_NOTE, 1, 96)
    sec.notes(2, c.cell("B1"), at=bar(46))
    sec.notes(2, c.cell("B1"), at=bar(48))

    # ---- MOUSE at full weight
    c.state(sec, 1, c.KIT, at=bar(50) - 0.5)
    c.state(sec, 2, c.BASS_OPEN, at=bar(50) - 0.5)
    c.state(sec, 3, c.RIFF, at=bar(50) - 0.5)
    for b in (50, 54):
        sec.notes(2, c.mouse("B1"), at=bar(b))
        sec.notes(3, c.riff("B2"), at=bar(b))
    for b in range(50, 54):
        c.drums(sec, [(0, "k", 112), (4, "s", 112)], at=bar(b))
    for b in range(54, 58):
        c.drums(sec, [(0, "k", 112), (2, "h", 60), (4, "s", 112), (6, "h", 60)], at=bar(b))
    sec.notes(4, c.mouse("B4", length=1.5, pickups=False), at=bar(54))

    # ---- the riff is put down: one B, and the drive is taken out of it
    c.drums(sec, [(0, "k", 112)], at=bar(58))
    sec.note(2, bar(58), "B1", 14, 108)
    sec.note(3, bar(58), c.fifth("B2"), 16, 112)
    sec.ramp(3, "drive", to=0, start=bar(58) + 1, end=bar(60))
    sec.ramp(3, "a_level", to=c.PAD["a_level"], start=bar(58) + 1, end=bar(60))
    c.state(sec, 4, c.FAR, at=bar(58))
    sec.note(4, bar(59), "B4", 6, 60)
