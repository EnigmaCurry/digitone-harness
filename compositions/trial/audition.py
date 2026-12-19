"""Slack Water: the palette, for a listener. 20 bars at 120 bpm, 40 seconds.

  bars 1-2    track 1 as the sub thud ("heartbeat": G then G, G then F)
  bars 3-4    track 1 as the kick, the heartbeat still inside it; bass C in bar 4
  bars 5-8    track 2: the four-note motif as noise ticks, turning into the
              tuned mallet over bars 6-7 (process A, compressed from 36 bars
              to 2.25); bar 8 is the complete five-note motif
  bars 9-12   track 3: the pad, D then Eb then E under held G and A, a swell
              in bars 10-11, filter opening throughout; track 4's lone E6
              against the Eb in bar 10
  bars 13-14  track 4: one D5 answered by its own echoes at 3 and 6 steps,
              then "ebb" as the near voice
  bars 15-18  everything, as at the peak of `turn`
  bars 19-20  the ending: thud, the chord in fifths, the tuned ticks once,
              and the lone E6 again, in the long reverb
"""
import common as c


def ramp_all(sec, track, values, start, end):
    for k, v in values.items():
        sec.ramp(track, k, to=v, start=start, end=end)


def compose(sec, s):
    bar = sec.bar
    c.pin_levels(sec)

    # ---- bars 1-4: track 1
    sec.notes(1, c.heartbeat("G1"), at=bar(1))
    sec.notes(1, c.heartbeat("F1"), at=bar(2))
    ramp_all(sec, 1, c.KICK_ON, bar(2) + 15.4, bar(2) + 15.9)
    sec.notes(1, c.kick("G1"), at=bar(3))
    sec.notes(1, c.kick("C2", low_velocity=94) + [(14, "C2", 2, 84)], at=bar(4))

    # ---- bars 5-8: track 2, noise to tone
    c.tick_process(sec, 0, 1, bar(5) + 12, bar(8))
    for b in (5, 6, 7):
        sec.notes(2, c.TIDE4, at=bar(b))
    sec.notes(2, c.TIDE5, at=bar(8))

    # ---- bars 9-12: pad and the lone E
    sec.note(3, bar(9), c.HELD, 62, 92)
    c.breath(sec, [("P1", 1), ("P2", 2), ("P3", 1)], at=bar(9))
    c.swell(sec, bar(10), 32)
    sec.ramp(3, "filter_freq", to=95, start=bar(9), end=bar(13))
    sec.notes(4, c.LONE_E, at=bar(10))

    # ---- bars 13-14: track 4 comes near
    ramp_all(sec, 4, c.VOICE_MID, bar(12) + 8, bar(12) + 14)
    sec.note(4, bar(13), "D5", 2, 100)                    # echoes at steps 3 and 6
    ramp_all(sec, 4, c.VOICE_NEAR, bar(13) + 4, bar(13) + 8)
    sec.notes(4, c.EBB, at=bar(13) + 8)

    # ---- bars 15-18: everything
    sec.ramp(2, "pan", to=40, start=bar(14), end=bar(15))
    sec.ramp(2, "delay_send", to=50, start=bar(14), end=bar(15))
    sec.ramp(4, "pan", to=88, start=bar(14), end=bar(15))
    sec.ramp(3, "chorus_send", to=70, start=bar(13), end=bar(15))
    sec.ramp("fx", "delay_feedback", to=40, start=bar(14), end=bar(15))
    for b, low in ((15, "C2"), (16, "C2"), (17, "G1"), (18, "G1")):
        k = c.kick(low, low_velocity=94, low_length=3 if low == "C2" else 2)
        if low == "C2":
            k = k + [(14, "C2", 2, 84)]
        if b == 18:
            k = k[:-1] + [(12, "G1", 1.5, 104)]
        sec.notes(1, k, at=bar(b))
        sec.notes(2, c.TIDE5, at=bar(b))
    sec.note(3, bar(15), c.HELD, 56, 96)                  # released early: the ending needs the voices
    c.breath(sec, [("P3", 2)], at=bar(15), velocity=96)
    sec.note(3, bar(17), "D4", 24, 96)
    c.swell(sec, bar(15), 32)
    sec.notes(4, [(10, "G4", 4, 90), (26, "A4", 4, 88), (42, "C5", 3, 92), (46, "D5", 6, 98), (56, "E5", 4, 100)],
              at=bar(15))

    # ---- bars 19-20: the ending
    ramp_all(sec, 1, c.THUD_ON, bar(18) + 13.75, bar(18) + 15.75)
    ramp_all(sec, 4, c.VOICE_FAR, bar(18) + 14.5, bar(18) + 15.75)
    sec.ramp(4, "pan", to=64, start=bar(18) + 14.5, end=bar(18) + 15.75)
    sec.ramp(2, "pan", to=64, start=bar(18) + 14.5, end=bar(18) + 15.75)
    sec.ramp("fx", "reverb_decay", to=116, start=bar(17), end=bar(19))
    sec.ramp("fx", "reverb_lowpass", to=100, start=bar(17), end=bar(19))
    sec.ramp(3, "reverb_send", to=70, start=bar(17), end=bar(19))
    sec.ramp(3, "filter_freq", to=78, start=bar(19), end=bar(21))
    sec.notes(1, c.heartbeat("G1", 0.9), at=bar(19))
    sec.notes(1, c.heartbeat("G1", 0.75), at=bar(20))
    sec.note(3, bar(19), c.P4, 28, 88)
    sec.notes(2, c.scale(c.TIDE4, velocity=0.6), at=bar(19))
    sec.notes(4, c.LONE_E, at=bar(19))
