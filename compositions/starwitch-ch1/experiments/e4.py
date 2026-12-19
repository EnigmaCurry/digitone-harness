"""Experiment 4 (second palette): the quiet band. Clean track 3, a bass line heard as pitch, the chug in the band, the pad in the middle, knocks."""
import common as c

SQUEEZED = [(0, "G3", 5, 96), (6, "D4", 5, 84), (10, "Ab4", 5, 90), (14, "D4", 2, 70)]
OPEN = [(0, "C#4", 5, 96), (6, "G#4", 5, 84), (10, "D#5", 5, 90), (14, "G#4", 2, 70)]
CLEAN = dict(amp_attack=0, amp_decay=70, amp_sustain=0, amp_release=16, a_level=50, a_decay=50, a_end=20,
             drive=0, filter_freq=127, volume=80, reverb_send=30)
LINE = dict(amp_attack=0, amp_decay=100, amp_sustain=60, amp_release=20, a_level=70, drive=20,
            filter_freq=127, volume=90, reverb_send=0, delay_send=0)


def compose(sec, s):
    bar = sec.bar
    # ---- track 3 clean: bars 1-4 v1 squeezed, 5-8 brighter, 9-12 open
    c.state(sec, 3, CLEAN, at=0)
    for b in (1, 3):
        sec.notes(3, SQUEEZED, at=bar(b))
    c.state(sec, 3, CLEAN | dict(a_level=72), at=bar(5) - 0.5)
    for b in (5, 7):
        sec.notes(3, SQUEEZED, at=bar(b))
    c.state(sec, 3, CLEAN, at=bar(9) - 0.5)
    for b in (9, 11):
        sec.notes(3, OPEN, at=bar(b))
    # ---- track 2 line: bars 13-16 v1 (G2, Db3), 17-20 brighter
    c.state(sec, 2, LINE, at=bar(13) - 0.5)
    sec.note(2, bar(13), "G2", 14, 96)
    sec.note(2, bar(15), "Db3", 14, 96)
    c.state(sec, 2, LINE | dict(a_level=80, drive=35), at=bar(17) - 0.5)
    sec.note(2, bar(17), "G2", 14, 96)
    sec.note(2, bar(19), "Db3", 14, 96)
    # ---- chug: bars 21-22 f62 d60 fifths; 23-24 f66 d30; 25-26 f66 d0 8ths on G3; 27-28 the same on D3
    reset = dict(a_decay=100, a_end=100)
    c.state(sec, 3, c.CHUG | reset | dict(filter_freq=62), at=bar(21) - 0.5)
    sec.notes(3, c.riff("G2", measures=(0,)), at=bar(21))
    c.state(sec, 3, c.CHUG | reset | dict(filter_freq=66, drive=30), at=bar(23) - 0.5)
    sec.notes(3, c.riff("G2", measures=(0,)), at=bar(23))
    c.state(sec, 3, c.CHUG | reset | dict(filter_freq=66, drive=0), at=bar(25) - 0.5)
    for b, p in ((25, "G3"), (27, "D3")):
        for st in range(0, 16, 2):
            sec.note(3, bar(b) + st, p, 1, 104 if st in c.CELL else 76)
    # ---- pad in the middle: bars 29-32 filter 70, 33-36 filter 85
    c.state(sec, 3, c.PAD | reset | dict(filter_freq=70), at=bar(29) - 0.5)
    sec.note(3, bar(29), ["C#3", "G#3", "D#4"], 26, 90)
    c.state(sec, 3, c.PAD | reset | dict(filter_freq=85), at=bar(33) - 0.1)
    sec.note(3, bar(33), ["C#3", "G#3", "D#4"], 26, 90)
    # ---- pulse: 37-38 soft kick D2; 39-40 knock G2; 41-42 heartbeat with the knock; 43-44 rim; 45 hammer; 46 clock
    c.state(sec, 1, c.SOFT_KICK, at=bar(37) - 0.5)
    for b in (37, 38):
        sec.note(1, bar(b), "D2", 1.5, 100)
    knock = c.SOFT_KICK | dict(a_level=80, lfo1_depth=70)
    c.state(sec, 1, knock, at=bar(39) - 0.5)
    for b in (39, 40):
        sec.note(1, bar(b), "G2", 1.5, 100)
    for b in (41, 42):
        sec.notes(1, c.heartbeat("G2"), at=bar(b))
    c.state(sec, 1, c.KIT, at=bar(43) - 0.5)
    c.drums(sec, [(0, "s", 40), (8, "s", 40)], at=bar(43))
    c.state(sec, 1, c.TICK, at=bar(45) - 0.5)
    sec.note(1, bar(45), c.HAMMER_NOTE, 1, 110)
    sec.note(1, bar(46), c.CLOCK_NOTE, 1, 100)
