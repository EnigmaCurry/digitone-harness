"""Experiment 2: track 1 one hit per bar in 16 variants; track 4's four states; bass fixes; the drone's glide."""
import common as c


def compose(sec, s):
    bar = sec.bar

    def hit(b, st, note, vel=100, length=1.5, **over):
        c.state(sec, 1, st | over, at=max(0, bar(b) - 0.5))
        sec.note(1, bar(b), note, length, vel)

    pure = dict(a_level=0)
    hit(1, c.HEART, "G3", **pure)                       # where is the carrier?
    hit(2, c.HEART, "G3", a_level=35)                   # ratio_a 0
    hit(3, c.HEART, "G1", **pure)                       # the same pitch two octaves down
    hit(4, c.KIT, "B3", **pure)
    hit(5, c.KIT, "B1", **pure)
    hit(6, c.KIT, "B3", a_level=40)
    hit(7, c.KIT, "C5", a_level=0, mix=64)              # snare
    hit(8, c.KIT, "C5", a_level=0, mix=80)
    hit(9, c.KIT, "C4", a_level=0, mix=64)
    hit(10, c.TICK, "C4", feedback=0)
    hit(11, c.TICK, "C4", feedback=15)
    hit(12, c.TICK, "B4", feedback=0)
    hit(13, c.CLANK, "D4", a_level=0)
    hit(14, c.IMPACT, "G3", length=4, a_level=0)        # rings through bars 15-16

    # track 4
    sec.notes(4, c.tears("G5", every=16, length=12), at=bar(17))
    c.state(sec, 4, c.SWISH_STATE, at=bar(25) - 0.5)
    c.swish(sec, bar(25))
    c.state(sec, 4, c.SHRIEK, at=bar(29) - 0.5)
    sec.note(4, bar(29), "A7", 20, 90)
    sec.bend(4, [(bar(29), 0), (bar(31) + 4, 1)])
    sec.bend(4, [(bar(32) + 6, 0)])
    c.state(sec, 4, c.LEAD, at=bar(33) - 0.5)
    sec.notes(4, c.mouse("B4", length=1.5, pickups=False), at=bar(33))
    sec.note(4, bar(37), "F#5", 20, 100)
    sec.bend(4, c.wobble(bar(37), 20, depth=0.07, rise=6, to=0.25))
    sec.bend(4, [(bar(39) + 6, 0)])
    c.state(sec, 4, c.CREAK, at=bar(40) - 0.5)
    sec.note(4, bar(40), "D3", 3, 90)
    sec.bend(4, [(bar(40), 0.5), (bar(40) + 3, -0.6)])

    # track 2
    c.state(sec, 2, c.BASS_OPEN | dict(a_level=58, drive=40), at=bar(41) - 0.5)
    sec.note(2, bar(41), "B1", 12, 108)
    c.state(sec, 2, c.VERDICT_BASS | dict(a_level=62, drive=45), at=bar(43) - 0.5)
    sec.notes(2, c.scale(c.VERDICT, length=0.8), at=bar(43))
    # track 3 chug, louder
    c.state(sec, 3, c.CHUG | dict(filter_freq=56, amp_decay=40), at=bar(47) - 0.5)
    sec.notes(3, c.riff("B2", measures=(0,)), at=bar(47))
    # drone with detune: does it beat?
    c.state(sec, 2, c.DRONE | dict(amp_attack=40), at=bar(49) - 0.5)
    sec.set(2, "detune", 20, at=bar(49) - 0.5)
    sec.note(2, bar(49), "C#1", 52, 100)
    sec.set(2, "detune", 0, at=bar(56))
    # the glide C# to D and the handover to a plain D1
    sec.note(2, bar(56) + 4, "C#1", 20, 100)            # to bar 59
    sec.bend(2, [(bar(57), 0), (bar(59) - 0.5, 0.5)])
    sec.set(2, "amp_release", 6, at=bar(58))
    sec.bend(2, [(bar(59) + 0.2, 0)])
    sec.note(2, bar(59) + 0.25, "D1", 12, 100)
