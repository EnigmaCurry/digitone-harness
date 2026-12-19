"""Experiment 5 (second palette): the quiet band together, at energies 2, 3, 4 and 5; the pad in the middle; the knock."""
import common as c


def compose(sec, s):
    bar = sec.bar
    # ---- 1-8: energy 2. Squeezed figure, the G round's first half, a tick on the measure from bar 5.
    c.state(sec, 3, c.CLEAN, at=0)
    c.state(sec, 2, c.LINE, at=0)
    c.state(sec, 1, c.TICK, at=0)
    for i, root in enumerate(("G3", "G3", "Ab3", "G3")):
        shape = (0, 7, 12) if root == "Ab3" else "squeezed"
        sec.notes(3, c.figure(root, shape), at=bar(1 + 2 * i))
    sec.notes(2, c.bass_line(c.G_ROUND[:4]), at=bar(1))
    for b in (5, 7):
        sec.note(1, bar(b), c.TOCK_NOTE, 1, 70)
    # ---- 9-12: energy 3. Figure, bass, heartbeat knock once a measure.
    c.state(sec, 1, c.KNOCK, at=bar(9) - 0.5)
    for b in (9, 11):
        sec.notes(3, c.figure(), at=bar(b))
        sec.notes(1, c.heartbeat("D2"), at=bar(b))
    sec.notes(2, c.bass_line(("G2", "Ab2")), at=bar(9))
    # ---- 13-16: the arpeggio (open, C#), soft line on C#2 at CELL's first and third hits.
    for b in (13, 15):
        sec.notes(3, c.arpeggio(), at=bar(b))
        sec.note(2, bar(b), "C#2", 5, 90)
        sec.note(2, bar(b) + 10, "C#2", 4, 80)
    # ---- 17-18 knock alone on D2. 19-20 clean chord G3+D4 struck once and left (the 0:21 stop).
    for b in (17, 18):
        sec.note(1, bar(b), "D2", 1.5, 100)
    sec.note(3, bar(19), ["G3", "D4"], 6, 96)
    # ---- 21-24: energy 4. MUTED 8ths on G3, kick on the measure, rim on step 8, bass on CELL's first hit.
    c.state(sec, 3, c.MUTED, at=bar(21) - 0.5)
    c.state(sec, 1, c.KIT | dict(volume=100, drive=20), at=bar(21) - 0.5)
    for b in (21, 23):
        sec.notes(3, c.muted("G3"), at=bar(b))
        c.drums(sec, [(0, "k", 84), (8, "s", 64)], at=bar(b), kick="G1")
        sec.note(2, bar(b), "G2", 4, 90)
    # ---- 25-26 MUTED alone at filter 72 on D3.
    c.state(sec, 3, c.MUTED | dict(filter_freq=72), at=bar(25) - 0.5)
    sec.notes(3, c.muted("D3"), at=bar(25))
    # ---- 27-30: energy 5. GROOVE 16ths on G2 with fifths, muted bass on CELL, heartbeat kick, soft snare.
    c.state(sec, 3, c.GROOVE, at=bar(27) - 0.5)
    c.state(sec, 2, c.BASS_MUTED, at=bar(27) - 0.5)
    for b in (27, 29):
        sec.notes(3, c.muted("G2", sixteenths=True, fifths=True, accent_velocity=108, velocity=78, length=2), at=bar(b))
        sec.notes(2, c.cell("G1"), at=bar(b))
        c.drums(sec, [(0, "k", 100), (3, "k", 78), (8, "s", 80)], at=bar(b), kick="G1")
    # ---- 31-36: PAD_MID on C#3 G#3 D#4, with the line plucked under it.
    c.state(sec, 3, c.PAD_MID, at=bar(31) - 0.3)
    c.state(sec, 2, c.LINE, at=bar(31) - 0.3)
    sec.note(3, bar(31), ["C#3", "G#3", "D#4"], 40, 90)
    sec.note(2, bar(33), "C#2", 4, 90)
    sec.note(2, bar(33) + 10, "C#2", 4, 80)
