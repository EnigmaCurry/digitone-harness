import common

M4 = [(0, "G4", 2, 100), (3, "Bb4", 2, 100), (6, "A4", 2, 100), (8, "D5", 2, 100)]


def compose(sec, s):
    # bars 1-11: track 2 along the noise-to-tone path, t = 0, 0.1 ... 1
    for i in range(11):
        b = sec.bar(i + 1)
        if i:
            for k, v in common.tick_path(i / 10).items():
                sec.set(2, k, v, at=b - 4)
        sec.notes(2, M4, at=b)
    # bars 12-16: track 1
    hb = [(0, "G1", 3, 110), (10, "G1", 2, 95)]
    four = [(0, "G1", 2, 110), (4, "G1", 2, 105), (8, "G1", 2, 110), (10, "F1", 2, 90), (12, "G1", 2, 105)]
    sec.notes(1, hb, at=sec.bar(12))
    sec.notes(1, [(0, "G1", 3, 110), (10, "F1", 2, 95)], at=sec.bar(13))
    sec.set(1, "lfo1_depth", 70, at=sec.bar(14) - 2)
    sec.notes(1, four, at=sec.bar(14))
    sec.set(1, "lfo1_depth", 76, at=sec.bar(15) - 2)
    sec.notes(1, four, at=sec.bar(15))
    sec.set(1, "drive", 70, at=sec.bar(16) - 2)
    sec.notes(1, four, at=sec.bar(16))
