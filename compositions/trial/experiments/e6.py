"""Pad filter staircase and chorus, kick drive and pattern volume, far voice
in the reverb, the tuned tick an octave up. 16 bars, with the real common.py."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "experiments"))
import lab
import common


def compose(sec, s):
    chord = [(0, common.P3, 13)]
    lab.rows(sec, 3, 2, [dict(a_level=70, filter_freq=50, reverb_send=0)] +
             [dict(filter_freq=f) for f in (60, 70, 80, 100, 127)], chord)
    lab.rows(sec, 3, 8, [dict(a_level=45), dict(chorus_send=90)], chord)
    lab.rows(sec, 1, 10, [common.KICK_ON, dict(drive=100), dict(drive=60)], common.kick("C2"))
    sec.set("fx", "pattern_volume", 100, at=sec.bar(12) - 3)
    sec.set("fx", "pattern_volume", 127, at=sec.bar(13) - 3)
    sec.notes(4, common.LONE_E, at=sec.bar(13) - 12)       # E6 at bar 13 step 0
    lab.rows(sec, 2, 15, [common.tick_at(1)], common.transpose(common.TIDE5, 12))
    lab.rows(sec, 2, 16, [dict(a_level=108)], common.TIDE5)
