"""Mallet ratios on track 2, pad FM depth staircase, far-voice timbres. 24 bars."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "experiments"))
import lab

M4 = [(0, "G4", 2, 100), (3, "Bb4", 2, 100), (6, "A4", 2, 100), (8, "D5", 2, 100)]


def compose(sec, s):
    base = dict(algorithm=1, feedback=127, b_level=127, mix=0, amp_decay=45, filter_base=0,
                a_level=60, a_decay=40, a_end=0)
    lab.rows(sec, 2, 2, [base | dict(ratio_a=3)] + [dict(ratio_a=r) for r in (4, 5, 7, 9, 12, 20, 40)], M4)
    pad = dict(algorithm=1, mix=0, b_level=0, ratio_a=3, amp_attack=40, amp_release=20, filter_freq=127)
    chord = [(0, ["D4", "G4", "A4"], 13)]
    lab.rows(sec, 3, 10, [pad | dict(a_level=0)] + [dict(a_level=a) for a in (15, 30, 45, 60, 75, 90, 110)], chord)
    v = dict(algorithm=1, mix=0, ratio_a=3, amp_attack=20, amp_release=20, delay_send=0)
    lab.rows(sec, 4, 18, [v | dict(a_level=0), dict(a_level=30), dict(a_level=60), dict(a_level=30, ratio_a=5),
                          dict(a_level=60), dict(ratio_a=7, a_level=30), dict(a_level=60)],
             [(0, "E6", 6), (8, "D5", 6)])
