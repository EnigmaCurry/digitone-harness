"""What a Weak Witch Can Do: the palette, for a listener. 86 bars of one second each.

New in the second palette (0:00 to 0:26): the band when it is quiet.

  0:00  bars 1-10   THE QUIETEST BAND MUSIC (energy 2, then 3), as `credits`
                    will play it: track 3 clean, the picked figure squeezed
                    (G3 D4 Ab4, pickup D4) on CELL; track 2 as a bass line
                    walking the G round (G G Ab G G); a tick on each measure
                    from bar 5; in bars 9-10 the heartbeat as a knock
  0:10  bars 11-14  the figure running: clean 8th-note arpeggio on the open
                    shape (C#4 G#4 D#5), bass on C#2, a knock on the measure
                    (energy 3 to 4, `sails`)
  0:14  bars 15-18  a muted groove without drive (energy 4): muted 8ths on
                    one string (G3) with CELL's accents, soft kick, rim on
                    the second bar line, bass
  0:18  bars 19-22  the groove (energy 5, `kneeling`): muted 16ths on G2,
                    accents in fifths on CELL, a little drive; muted bass;
                    heartbeat for a kick, soft snare
  0:22  bars 23-25  held chord in the middle register (C#3 G#3 D#4) with a
                    plucked bass under it (`inventory`)

The approved palette, unchanged, 26 seconds later than it was:

  0:26  bars 27-29  track 1 as the heartbeat (lub-dub, once a bar)
  0:29  bars 30-32  track 1 as the brass clock: tick on the bar line, tock between
  0:32  bar 33      track 1 as the armoured feet (two clanks)
  0:33  bars 34-36  track 1 as an impact, in the reverb
  0:36  bars 37-39  track 2 as the drone (G1)
  0:39  bars 40-43  track 2 as the muted bass on CELL (D1), the mute coming
                    off through the second measure
  0:43  bars 44-47  track 3 as the dark pad (G2+D3), its filter opening
  0:47  bars 48-51  track 3, the same fifth as muted chugs on CELL, turning
                    into the driven riff sound: drive, FM depth, decay and
                    filter all rising over four bars (process D, compressed)
  0:51  bars 52-57  track 4 far back: TEARS (Bb5, Ab5, G5) over the drone
  0:57  bars 58-60  track 4 as SWISH: noise, centre to the left and away
  1:02  bars 63-69  the Queen: THRONE twice on its 27-step cycle (bass, wall
                    in fifths, impacts, the shriek bending upward), wet;
                    stops dead at bar 70
  1:11  bars 72-75  Amelia's grid: the clock tick and CELL on a muted bass B
  1:15  bars 76-83  MOUSE at full weight, twice: kick and snare, bass, driven
                    fifths with chugs; the second time with hats and the
                    lead doubling the theme
  1:23  bars 84-86  one last B; the drive is taken out of the ringing chord;
                    a single far B
"""
import common as c

NEW = 26      # bars of new material before the approved palette


def quiet_band(sec):
    bar = sec.bar
    # ---- 1-10: credits. Energy 2: figure and bass; a tick from bar 5. Energy 3 in bars 9-10: the knock.
    c.state(sec, 3, c.CLEAN, at=0)
    c.state(sec, 2, c.LINE, at=0)
    c.state(sec, 1, c.TICK, at=0)
    for i, root in enumerate(("G3", "G3", "Ab3", "G3", "G3")):
        # over Ab the top note stays Ab4 and the bottom moves: Ab3 Eb4 Ab4
        sec.notes(3, c.figure(root, (0, 7, 12) if root == "Ab3" else "squeezed"), at=bar(1 + 2 * i))
    sec.notes(2, c.bass_line(c.G_ROUND[:5]), at=bar(1))
    for b in (5, 7):
        sec.note(1, bar(b), c.TOCK_NOTE, 1, 70)
    c.state(sec, 1, c.KNOCK, at=bar(9) - 0.5)
    sec.notes(1, c.heartbeat("D2"), at=bar(9))
    # ---- 11-14: the arpeggio
    for b in (11, 13):
        sec.notes(3, c.arpeggio("C#4", "open"), at=bar(b))
        sec.note(2, bar(b), "C#2", 5, 90)
        sec.note(2, bar(b) + 10, "C#2", 4, 80)
        sec.note(1, bar(b), "D2", 1.5, 96)
    # ---- 15-18: muted, no drive
    c.state(sec, 3, c.MUTED, at=bar(15) - 0.5)
    c.state(sec, 1, c.KIT | dict(volume=100, drive=20), at=bar(15) - 0.5)
    for b in (15, 17):
        sec.notes(3, c.muted("G3"), at=bar(b))
        c.drums(sec, [(0, "k", 90), (8, "s", 64)], at=bar(b), kick="G1")
        sec.note(2, bar(b), "G2", 4, 90)
    # ---- 19-22: the groove
    c.state(sec, 3, c.GROOVE, at=bar(19) - 0.5)
    c.state(sec, 2, c.BASS_MUTED, at=bar(19) - 0.5)
    for b in (19, 21):
        sec.notes(3, c.muted("G2", sixteenths=True, fifths=True, accent_velocity=100, velocity=78, length=2), at=bar(b))
        sec.notes(2, c.scale(c.cell("G1"), velocity=0.55), at=bar(b))
        c.drums(sec, [(0, "k", 72), (3, "k", 56), (8, "s", 70)], at=bar(b), kick="G1")
    # ---- 23-25: held chord, plucked bass
    c.state(sec, 3, c.PAD_MID, at=bar(23) - 0.3)
    c.state(sec, 2, c.LINE, at=bar(23) - 0.3)
    sec.note(3, bar(23), c.stack("C#3"), 22, 90)
    sec.note(2, bar(24), "C#2", 4, 90)
    sec.note(2, bar(24) + 10, "C#2", 4, 80)
    # ---- back to the starting states for the approved palette
    for track, st in ((1, c.HEART), (2, c.DRONE), (3, c.PAD)):
        c.state(sec, track, st, at=bar(27) - 1.5)


def compose(sec, s):
    quiet_band(sec)

    def bar(n):
        return sec.bar(n + NEW)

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

    # ---- the riff is put down: one B, and the drive is taken out of the ringing chord
    c.drums(sec, [(0, "k", 112)], at=bar(58))
    sec.note(2, bar(58), "B1", 14, 108)
    sec.note(3, bar(58), c.fifth("B2"), 16, 112)
    sec.ramp(3, "drive", to=0, start=bar(58) + 1, end=bar(60))
    sec.ramp(3, "a_level", to=c.PAD["a_level"], start=bar(58) + 1, end=bar(60))
    c.state(sec, 4, c.FAR, at=bar(58))
    sec.note(4, bar(59), "B4", 6, 60)
