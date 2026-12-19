"""Track 2 as a crossfade between a noisy Y output and a clean X output
(algorithm value 1), and the pad's b_level range."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "experiments"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lab

M4 = [(0, "G4", 2, 100), (3, "Bb4", 2, 100), (6, "A4", 2, 100), (8, "D5", 2, 100)]
N = dict(algorithm=1, feedback=127, b_level=127, a_level=0)


def compose(sec, s):
    conds = [
        N | dict(mix=127, amp_decay=14, filter_base=90),   # 2
        dict(filter_base=0),                               # 3
        dict(filter_base=60),                              # 4
        dict(amp_decay=24),                                # 5
        dict(mix=0, amp_decay=40, filter_base=0),          # 6  tone, sine
        dict(filter_base=40),                              # 7
        dict(filter_base=60),                              # 8
        dict(filter_base=0, a_level=40),                   # 9  is X noisy once A is up?
        dict(b_level=0, feedback=0),                       # 10 clean mallet, ratio_a 40
        dict(ratio_a=5),                                   # 11 mallet, another ratio
        dict(a_level=0, mix=127),                          # 12 Y bare with ratio_a 5: is Y operator A?
        N | dict(mix=64, amp_decay=30, filter_base=30, ratio_a=40),   # 13 halfway
    ]
    lab.rows(sec, 2, 2, conds, M4)
    # pad: one chord, b_level stepped per bar
    sec.note(3, sec.bar(14), ["D4", "G4", "A4"], 46)
    sec.curve(3, "b_level", [(sec.bar(14), 10), (sec.bar(15), 10), (sec.bar(15) + 4, 60),
                             (sec.bar(16), 60), (sec.bar(16) + 4, 110)])
