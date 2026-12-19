"""Mallet at higher FM depth, the crossfade path, kick/thud, far voice. 24 bars."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "experiments"))
import lab

M4 = [(0, "G4", 2, 100), (3, "Bb4", 2, 100), (6, "A4", 2, 100), (8, "D5", 2, 100)]


def compose(sec, s):
    base = dict(algorithm=1, feedback=127, b_level=127, mix=0, amp_decay=45, filter_base=0, a_decay=40, a_end=0)
    lab.rows(sec, 2, 2, [base | dict(ratio_a=3, a_level=90), dict(a_level=105), dict(ratio_a=7, a_level=90),
                         dict(a_level=105), dict(ratio_a=12, a_level=90), dict(a_level=105)], M4)
    path = []
    for i in range(7):
        t = i / 6
        path.append(dict(ratio_a=7, a_level=95, mix=127 * (1 - t), amp_decay=24 + 24 * t, filter_base=60 * (1 - t)))
    lab.rows(sec, 2, 8, path, M4)

    sec.notes(1, [(0, "G1", 3, 110), (10, "F1", 3, 95)], at=sec.bar(15))
    four = [(0, "G1", 2, 110), (4, "G1", 2, 105), (8, "G1", 2, 110), (10, "Bb1", 2, 90), (12, "G1", 2, 105)]
    lab.rows(sec, 1, 16, [dict(lfo1_depth=76), dict(drive=60)], four)
    lab.rows(sec, 1, 18, [dict(lfo1_depth=64, drive=20, amp_decay=90, a_level=40)], [(0, "G1", 3, 110), (10, "F1", 3, 95)])
    lab.rows(sec, 1, 19, [dict(lfo1_depth=76)], [(0, "G1", 3, 110), (10, "C2", 3, 95)])

    v = dict(algorithm=1, mix=0, ratio_a=3, a_level=30, amp_attack=20, amp_release=40)
    lab.rows(sec, 4, 20, [v | dict(reverb_send=127, delay_send=0, volume=70)], [(0, "E6", 10)])
    lab.rows(sec, 4, 22, [dict(reverb_send=0, delay_send=90, volume=90, amp_release=10)], [(0, "D5", 2)])
    lab.rows(sec, 4, 23, [dict(delay_send=0, a_level=90), dict(a_level=105)], [(0, "D5", 6), (8, "E6", 6)])
