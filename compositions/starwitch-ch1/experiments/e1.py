"""Experiment 1: track 3 driven fifths against filter_freq; bass and drone notes; first look at track 1."""
import common as c


def compose(sec, s):
    bar = sec.bar

    def dry(st):
        return st | dict(reverb_send=0)

    # track 3: held driven fifth G2+D3 at four filter settings
    for i, f in enumerate((40, 55, 70, 90)):
        b = 1 + 2 * i
        c.state(sec, 3, dry(c.RIFF) | dict(filter_freq=f), at=max(0, bar(b) - 0.5))
        sec.note(3, bar(b), c.fifth("G2"), 12, 110)
    # the head of the riff in B at the same four
    for i, f in enumerate((40, 55, 70, 90)):
        b = 9 + 2 * i
        sec.set(3, "filter_freq", f, at=bar(b) - 0.5)
        sec.notes(3, c.riff("B2", measures=(0,)), at=bar(b))
    c.state(sec, 3, c.CHUG, at=bar(17) - 0.5)
    sec.notes(3, c.riff("B2", measures=(0,)), at=bar(17))
    c.state(sec, 3, dry(c.WALL), at=bar(19) - 0.5)
    sec.note(3, bar(19), c.fifth("G2"), 12, 110)
    c.state(sec, 3, dry(c.PAD), at=bar(21) - 0.5)
    sec.note(3, bar(21), c.fifth("G2"), 28, 100)
    sec.set(3, "filter_freq", 70, at=bar(25) - 0.5)
    sec.note(3, bar(25), c.fifth("G2"), 28, 100)
    # track 2
    for b, p in ((31, "G1"), (34, "C#1"), (37, ["C#1", "C#2"]), (40, "B0")):
        sec.note(2, bar(b), p, 20, 100)
    c.state(sec, 2, c.BASS_OPEN, at=bar(43) - 0.5)
    sec.note(2, bar(43), "B1", 12, 108)
    sec.note(2, bar(45), "B0", 12, 108)
    c.state(sec, 2, c.BASS_MUTED, at=bar(47) - 0.5)
    sec.notes(2, c.cell("D1"), at=bar(47))
    sec.notes(2, c.cell("G1"), at=bar(49))
    c.state(sec, 2, c.VERDICT_BASS, at=bar(51) - 0.5)
    sec.notes(2, c.scale(c.VERDICT, length=0.9), at=bar(51))
    # track 1
    sec.notes(1, c.heartbeat(), at=bar(55))
    sec.notes(1, c.heartbeat(), at=bar(56))
    c.state(sec, 1, c.KIT, at=bar(57) - 0.5)
    c.drums(sec, [(0, "k", 110), (4, "k", 110), (8, "s", 110), (12, "s", 110)], at=bar(57))
    c.state(sec, 1, c.TICK, at=bar(59) - 0.5)
    sec.note(1, bar(59), c.CLOCK_NOTE, 1, 100)
    sec.note(1, bar(59) + 4, c.TOCK_NOTE, 1, 100)
    c.state(sec, 1, c.CLANK, at=bar(60) - 0.5)
    sec.note(1, bar(60), c.CLANK_NOTE, 1, 100)
    sec.note(1, bar(60) + 4, c.CLANK_NOTE, 1, 100)
