"""Experiment 3: the revised track 1; the riff at full weight in four stages; the flood; the quiet end of the ladder."""
import common as c


def compose(sec, s):
    bar = sec.bar

    def hit(b, st, note, vel=100, length=1.5, **over):
        c.state(sec, 1, st | over, at=max(0, bar(b) - 0.5))
        sec.note(1, bar(b), note, length, vel)

    hit(1, c.HEART, "G1", b_level=127, feedback=127, a_level=0)     # B on: is X dirty?
    hit(2, c.HEART, "G1", a_level=0)                                # B off
    hit(3, c.HEART, "G1")
    hit(4, c.KIT, "B1")
    c.state(sec, 1, c.KIT, at=bar(5) - 0.5)
    c.drums(sec, [(0, "s", 110)], at=bar(5))
    hit(6, c.TICK, c.CLOCK_NOTE)
    hit(7, c.CLANK, c.CLANK_NOTE)
    hit(8, c.IMPACT, "G1", length=4)                                # rings through bar 9

    # track 4: the shriek higher; a squeal for the riff's held note
    c.state(sec, 4, c.SHRIEK | dict(reverb_send=0, delay_send=0), at=bar(10) - 0.5)
    sec.note(4, bar(10), "C8", 14, 90)
    sec.bend(4, [(bar(10), 0), (bar(11) + 6, 0.5)])
    sec.bend(4, [(bar(12) + 2, 0)])
    sec.note(4, bar(13), "F#8", 14, 90)
    sec.bend(4, c.wobble(bar(13), 14, depth=0.05, rise=6))
    c.state(sec, 4, c.FAR, at=bar(17) - 0.5)
    sec.notes(4, c.tears("G5", every=16, length=12), at=bar(17))

    # ---- the riff, four phrases
    c.state(sec, 1, c.KIT, at=bar(25) - 0.5)
    c.state(sec, 2, c.BASS_OPEN, at=bar(25) - 0.5)
    c.state(sec, 3, c.CHUG, at=bar(25) - 0.5)
    c.state(sec, 4, c.LEAD, at=bar(25) - 0.5)
    for i in range(4):
        at = bar(25 + 4 * i)
        sec.notes(2, c.mouse("B1"), at=at)
        sec.notes(3, c.riff("B2"), at=at)
    c.state(sec, 3, c.RIFF, at=bar(29) - 0.4)
    k = 112
    for m in range(2):                                              # stage 1: half-time
        c.drums(sec, [(0, "k", k), (8, "s", k)], at=bar(25) + 16 * m)
    for b in range(29, 33):                                         # stage 2
        c.drums(sec, [(0, "k", k), (4, "s", k)], at=bar(b))
    for b in range(33, 37):                                         # stage 3: hats, lead
        c.drums(sec, [(0, "k", k), (2, "h", 60), (4, "s", k), (6, "h", 60)], at=bar(b))
    sec.notes(4, c.mouse("B4", length=1.5, pickups=False), at=bar(33))
    for b in range(37, 41):                                         # stage 4: double kick
        c.drums(sec, [(0, "k", k), (1, "k", 92), (2, "k", 100), (3, "k", 92), (4, "s", k),
                      (5, "k", 92), (6, "k", 100), (7, "k", 92)], at=bar(b))
    c.state(sec, 4, c.SHRIEK | dict(reverb_send=10, delay_send=0, volume=50), at=bar(37) - 0.4)
    sec.note(4, bar(37), "F#8", 30, 90)
    sec.bend(4, c.wobble(bar(37), 30, depth=0.05, rise=8, to=0.3))
    sec.bend(4, [(bar(41), 0)])

    # ---- the flood: THRONE, wet
    c.state(sec, 1, c.IMPACT, at=bar(42) - 0.5)
    c.state(sec, 2, c.VERDICT_BASS, at=bar(42) - 0.5)
    c.state(sec, 3, c.WALL, at=bar(42) - 0.5)
    c.state(sec, 4, c.SHRIEK, at=bar(42) - 0.5)
    for i in range(2):
        at = bar(42) + i * c.THRONE_CYCLE
        c.throne(sec, 2, at)
        c.throne(sec, 3, at, up=12, fifths=True)
        sec.note(1, at, "G1", 4, 110)
    sec.note(4, bar(43), "C8", 40, 80)
    sec.bend(4, [(bar(43), 0), (bar(48), 1)])
    sec.bend(4, [(bar(49) + 4, 0)])

    # ---- the quiet end: drone and a heartbeat
    c.state(sec, 1, c.HEART, at=bar(51) - 0.5)
    c.state(sec, 2, c.DRONE, at=bar(51) - 0.5)
    c.state(sec, 3, c.PAD, at=bar(51) - 0.5)
    sec.note(2, bar(51), "G1", 76, 60)
    for b in range(53, 57):
        sec.notes(1, c.heartbeat(), at=bar(b))
    sec.note(3, bar(57), c.fifth("G2"), 28, 70)
