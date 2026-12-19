"""Three tracks written to the seed on track 4 (a sparse bell-like melody).

What the seed is, in bars (see notes.md for the full reading):

    1-12    two calls on E6, at step 12 of bars 7 and 11
    13-28   silence
    29-48   a falling motif assembles: D / D C / D C A / D C A G
    49-58   one long D fades, a lone A, silence
    59-76   the motif turned upwards, on the offbeat: G A C D E
    77-82   Bb appears (G Bb A), then silence
    83-90   G Bb A D E every two bars: the loudest passage
    91-98   both motifs at half speed, quiet
    99-110  the E6 call once more (bar 103), then nothing

Harmony taken from it: G as the centre, the pitch classes G A C D E, and Bb
only from bar 77, where the seed first plays it. No F, no B.

Each track reads one thing in the seed:

    track 1  bass      its harmony: roots under the motif, in the low band
    track 2  hats      its rhythm: the three-step echo and the step-12 call
    track 3  pad       its melody: the two motifs at one note per four bars
"""
import patches

BAR = 16

# pitches as MIDI numbers, C4 = 60
G1, A1, C2, D2, E2, G2 = 31, 33, 36, 38, 40, 43
D3, E3, G3, A3, Bb3, C4, D4, E4 = 50, 52, 55, 57, 58, 60, 62, 64
HAT_PITCH = 84   # C6, where patches.HAT was measured
PAD_VOL = 60    # the pad's full volume; its level curve is written from this


# ------------------------------------------------------------------ sounds

def setup(s):
    # Track 1, bass. A sine with a little 1:1 FM for an edge; dry and centred.
    # `a_level` is the slow change (see bass_automation).
    s.sound(1, phase_reset=1, a_level=8, amp_attack=6, amp_decay=127,
            amp_sustain=127, amp_release=18, volume=98)

    # Track 2, hats, from the measured patch. Quieter than the patch: the
    # seed peaks at -18 dBFS. Echoes matter here, so the delay send is high.
    s.sound(2, patches.HAT, volume=78, pan=44, delay_send=100, reverb_send=40)

    # Track 3, pad: two voices, slow attack, lowpassed FM, left of the seed
    # (which moves right from bar 29), into chorus and reverb.
    s.sound(3, phase_reset=1, a_level=34, filter_freq=100, amp_attack=72,
            amp_decay=127, amp_sustain=127, amp_release=30, volume=PAD_VOL, pan=52,
            chorus_send=70, reverb_send=85)


# ------------------------------------------------------------------ track 1

def long_note(root, bars, pick=None, vel=92):
    """One held bass note; `pick` is a half-bar pickup to the next root."""
    steps = bars * BAR
    if pick is None:
        return [(0, root, steps - 2, vel)]
    return [(0, root, steps - 10, vel), (steps - 8, pick, 6, vel - 14)]


def pulse(root, fifth):
    """The bass's own figure: the seed's 0-6-12 spacing (its G Bb A), on a
    root and its fifth."""
    return [(0, root, 5, 104), (6, root, 4, 84), (12, fifth, 3, 90)]


def pulse_turn(root, lead):
    """Last bar of a pulse phrase: two short notes lead to the next root."""
    return [(0, root, 5, 104), (6, root, 4, 84), (12, root, 2, 86), (14, lead, 2, 78)]


def pulse_dense(root, fifth):
    """The pulse with one more note, for the loudest passage (bars 83-90)."""
    return [(0, root, 5, 108), (6, root, 4, 88), (10, root, 2, 72), (12, fifth, 3, 94)]


def bass(sec):
    t = 1
    # 13-28, the seed's silence: the bass enters here and names the centre.
    # Four-bar notes, each with a pickup to the next.
    for bar, root, pick in [(13, G2, D2), (17, G2, E2), (21, D2, A1), (25, C2, D2)]:
        sec.notes(t, long_note(root, 4, pick, vel=84), at=sec.bar(bar))

    # 29-48, the falling motif assembles. G G C, then D for the two full
    # statements (41-44), arriving on G with the seed's long G in bar 45.
    for bar, root, pick in [(29, G2, D2), (33, G2, A1), (37, C2, E2)]:
        sec.notes(t, long_note(root, 4, pick), at=sec.bar(bar))
    sec.notes(t, long_note(D2, 2), at=sec.bar(41))          # harmony moves faster
    sec.notes(t, long_note(D2, 2, E2), at=sec.bar(43))
    sec.notes(t, long_note(G2, 2), at=sec.bar(45))
    sec.notes(t, long_note(G2, 2), at=sec.bar(47))

    # 49-58, the seed's D fades: the bass leaves G and climbs A C D E, the
    # rising motif (bar 63 on) a fourth-and-more below and far slower.
    sec.notes(t, long_note(A1, 4, vel=80), at=sec.bar(49))
    sec.notes(t, long_note(C2, 4, vel=84), at=sec.bar(53))
    sec.notes(t, long_note(D2, 1, vel=90), at=sec.bar(57))
    sec.notes(t, long_note(E2, 1, vel=96), at=sec.bar(58))

    # 59-76, the rising motif: the bass turns into a pulse. Four-bar phrases,
    # three bars of the figure and one that turns towards the next root.
    for bar, root, fifth, lead in [(59, G2, D2, D2), (63, G2, D2, D2),
                                   (67, C2, G1, G1), (71, A1, E2, C2)]:
        for i in range(3):
            sec.notes(t, pulse(root, fifth), at=sec.bar(bar + i))
        sec.notes(t, pulse_turn(root, lead), at=sec.bar(bar + 3))
    sec.notes(t, pulse(D2, A1), at=sec.bar(75))
    sec.notes(t, pulse_turn(D2, E2), at=sec.bar(76))

    # 77-82, the Bb: the pulse stops on a held G under it, then comes back
    # under the seed's silence, C then D, crowding towards bar 83.
    sec.notes(t, long_note(G2, 2), at=sec.bar(77))
    sec.notes(t, pulse(C2, G1), at=sec.bar(79))
    sec.notes(t, pulse_turn(C2, C2), at=sec.bar(80))
    sec.notes(t, pulse(D2, A1), at=sec.bar(81))
    sec.notes(t, [(0, D2, 3, 100), (4, D2, 3, 90), (8, D2, 3, 96),
                  (12, D2, 2, 100), (14, E2, 2, 104)], at=sec.bar(82))

    # 83-90, G Bb A D E every two bars: G C G D, the denser pulse.
    for bar, root, fifth, lead in [(83, G2, D2, D2), (85, C2, G1, D2),
                                   (87, G2, D2, E2), (89, D2, A1, D2)]:
        sec.notes(t, pulse_dense(root, fifth), at=sec.bar(bar))
        sec.notes(t, pulse_turn(root, lead), at=sec.bar(bar + 1))

    # 91-110, the motifs at half speed, then the last call: long notes again.
    # G, C (left open under G Bb A D E), D, and G for the E6 call at bar 103.
    sec.notes(t, long_note(G2, 4, D2, vel=90), at=sec.bar(91))
    sec.notes(t, long_note(C2, 4, vel=86), at=sec.bar(95))
    sec.notes(t, long_note(D2, 4, vel=82), at=sec.bar(99))
    sec.notes(t, long_note(G2, 6, vel=80), at=sec.bar(103))


def bass_automation(sec):
    t = 1
    # The slow change: FM depth. Nearly a sine in the silence, most edge in
    # bars 83-90, a sine again by the end.
    sec.curve(t, "a_level", [(sec.bar(13), 8), (sec.bar(29), 12), (sec.bar(49), 18),
                             (sec.bar(53), 13), (sec.bar(59), 22), (sec.bar(77), 25),
                             (sec.bar(83), 32), (sec.bar(91), 32), (sec.bar(95), 17),
                             (sec.bar(109), 6)])
    # Level: back for the fade of the seed's D, up through the climb.
    sec.curve(t, "volume", [(sec.bar(49), 98), (sec.bar(50), 88), (sec.bar(55), 88),
                            (sec.bar(59), 98), (sec.bar(103), 98), (sec.bar(109), 66)])


# ------------------------------------------------------------------ track 2

# Velocity of a hat on each step of the bar. The pattern is the echo's own
# spacing, three steps, restarted every bar: 0 3 6 9 12, then 14. Steps 6 and
# 12 are the strong ones (the seed's G Bb A falls on 0 6 12, its calls on 12).
# Step 10, where the rising motif enters in bars 63-73, is left empty.
GROOVE = {0: 66, 3: 40, 6: 84, 9: 44, 12: 100, 14: 58}


def hat_bar(steps, level=1.0, rng=None):
    """One bar of hats on these steps of GROOVE; a dict adds or overrides."""
    vels = dict(GROOVE)
    if isinstance(steps, dict):
        vels.update(steps)
        steps = list(steps)
    out = []
    for st in steps:
        v = vels.get(st, 36) * level
        if rng is not None:
            v += rng.randint(-6, 6)
        out.append((st, HAT_PITCH, 1, max(8, min(127, round(v)))))
    return out


def hats(sec, s):
    t = 2
    rng = s.rng("hats")

    def bars(first, last, steps, level=1.0, grow=0.0):
        for i, bar in enumerate(range(first, last + 1)):
            sec.notes(t, hat_bar(steps, level + grow * i, rng), at=sec.bar(bar))

    def open_hat(bar, step=14, vel=74):
        """A longer hat: the decay is opened for this one note."""
        at = sec.bar(bar) + step
        sec.curve(t, "amp_decay", [(at - 0.5, 45), (at + 1.5, 45), (at + 1.75, 14)])
        sec.note(t, at, HAT_PITCH, 2, vel)

    # 15-27: the seed called at step 12 of bars 7 and 11 and then stopped.
    # One hat keeps that four-bar clock through the silence (15 19 23 27);
    # the seed's D comes back in bar 28 on the same step.
    for i, bar in enumerate((15, 19, 23, 27)):
        sec.note(t, sec.bar(bar) + 12, HAT_PITCH, 1, 62 + 6 * i)

    # 29-48: the clock ticks every bar, and the pattern fills in around it as
    # the seed's motif gains its notes.
    bars(29, 32, [12], 0.8)
    bars(33, 36, [6, 12], 0.85)
    bars(37, 40, [6, 9, 12], 0.9)
    bars(41, 47, [0, 3, 6, 9, 12], 0.9)
    sec.notes(t, hat_bar([0, 3, 6, 9], 0.9, rng), at=sec.bar(48))   # 12 is the seed's D

    # 49-58: back to the clock alone while the D fades; two bars of gathering
    # before bar 59.
    bars(49, 56, [12], 0.75)
    sec.notes(t, hat_bar([6, 9, 12, 14], 0.8, rng), at=sec.bar(57))
    sec.notes(t, hat_bar({0: 50, 3: 50, 6: 62, 9: 62, 12: 76, 13: 70, 14: 84, 15: 94}, 1.0), at=sec.bar(58))

    # 59-76: the whole pattern. Every fourth bar ends differently, and every
    # eighth has an open hat on 14.
    for bar in range(59, 77):
        k = (bar - 59) % 8
        if k == 7:
            sec.notes(t, hat_bar([0, 3, 6, 9, 12], 1.0, rng), at=sec.bar(bar))
            open_hat(bar)
        elif k == 3:
            sec.notes(t, hat_bar({0: 66, 3: 40, 6: 84, 9: 44, 12: 100, 13: 38, 14: 58, 15: 46}, 1.0, rng), at=sec.bar(bar))
        else:
            sec.notes(t, hat_bar([0, 3, 6, 9, 12, 14], 1.0, rng), at=sec.bar(bar))

    # 77-82: under the Bb only the clock and its half; then the pattern
    # returns through the seed's silence, as in 57-58.
    bars(77, 78, [6, 12], 0.8)
    bars(79, 80, [3, 6, 9, 12], 0.85)
    sec.notes(t, hat_bar([0, 3, 6, 9, 12, 14], 0.9, rng), at=sec.bar(81))
    sec.notes(t, hat_bar({0: 56, 3: 56, 6: 68, 9: 68, 12: 80, 13: 74, 14: 88, 15: 98}, 1.0), at=sec.bar(82))

    # 83-90: the pattern plus the offbeats 2 and 10; an open hat every second
    # bar, on 14, after the seed's E.
    for bar in range(83, 91):
        if bar % 2 == 0:
            sec.notes(t, hat_bar({0: 70, 2: 48, 3: 40, 6: 88, 9: 46, 10: 52, 12: 104}, 1.0, rng), at=sec.bar(bar))
            open_hat(bar, vel=80)
        else:
            sec.notes(t, hat_bar({0: 70, 2: 48, 3: 40, 6: 88, 9: 46, 10: 52, 12: 104, 14: 60}, 1.0, rng), at=sec.bar(bar))

    # 91-98: thinning as it filled in, in reverse.
    bars(91, 92, [0, 3, 6, 9, 12], 0.85, grow=-0.05)
    bars(93, 94, [6, 9, 12], 0.75, grow=-0.05)
    bars(95, 96, [6, 12], 0.7)
    bars(97, 98, [12], 0.65)

    # 99-107: the four-bar clock again. 103 is left to the seed's last call;
    # the hat at 107 answers it and is the last note of the track.
    sec.note(t, sec.bar(99) + 12, HAT_PITCH, 1, 70)
    sec.note(t, sec.bar(107) + 12, HAT_PITCH, 1, 60)


def hat_automation(sec):
    t = 2
    # Echoes: long trails for the lone clock hats, less once the pattern is
    # dense, more again at the end.
    sec.curve(t, "delay_send", [(sec.bar(29), 100), (sec.bar(41), 60), (sec.bar(49), 100),
                                (sec.bar(57), 100), (sec.bar(59), 40), (sec.bar(77), 40),
                                (sec.bar(78), 80), (sec.bar(82), 80), (sec.bar(83), 35),
                                (sec.bar(91), 35), (sec.bar(97), 100)])
    # The slow change: `filter_base` lets more of the low end of the noise
    # through, fullest in bars 83-90.
    sec.curve(t, "filter_base", [(sec.bar(29), 90), (sec.bar(59), 82), (sec.bar(77), 78),
                                 (sec.bar(83), 68), (sec.bar(91), 68), (sec.bar(99), 92)])
    # Slowly across the field, away from the seed, which moves right.
    sec.curve(t, "pan", [(sec.bar(29), 44), (sec.bar(83), 34), (sec.bar(99), 44)])


# ------------------------------------------------------------------ track 3

# The pad's two voices as (first bar, bar after the last, pitch).
#
# The upper voice is the seed's melody, one note per four bars: its call
# answered (D to E, bars 1-16), the falling motif D C A G under the bars
# where the seed assembles it (29-48), the rising motif G A C D E under the
# bars where the seed plays that (59-76).
PAD_UPPER = [
    (1, 9, D4), (9, 17, E4),                     # the centre; then E, after the calls
    (17, 21, E4), (21, 29, D4),                  # the silence: back down to D
    (29, 33, D4), (33, 37, C4), (37, 41, A3), (41, 45, G3), (45, 49, G3),   # D C A G
    (49, 57, E4), (57, 59, D4),                  # the fade: up, held open
    (59, 63, G3), (63, 67, A3), (67, 71, C4), (71, 75, D4), (75, 77, E4),   # G A C D E
    (77, 79, D4), (79, 81, E4), (81, 83, D4),    # the Bb: see the lower voice
    (83, 85, D4), (85, 87, E4), (87, 91, D4),    # loudest passage
    (91, 95, D4), (95, 99, E4),
    (99, 105, D4), (105, 109, E4),               # D to E once more, after the last call
]

# The lower voice: fifths, fourths and sevenths under it, no thirds of G
# until the seed has played Bb in bar 77. In 79-80 it takes the Bb under the
# upper voice's E (a tritone, over the bass's C) and resolves inwards to A
# and D; in 87-88 it is the third of G.
PAD_LOWER = [
    (1, 13, G3), (13, 17, G3),
    (17, 25, A3), (25, 29, G3),
    (29, 37, G3), (37, 41, E3), (41, 49, D3),
    (49, 53, A3), (53, 57, G3), (57, 59, A3),
    (59, 67, D3), (67, 75, E3), (75, 77, A3),
    (77, 79, G3), (79, 81, Bb3), (81, 83, A3),
    (83, 87, G3), (87, 89, Bb3), (89, 91, A3),
    (91, 99, G3),
    (99, 103, A3), (103, 109, G3),
]

LOWER_LAG = 6   # the lower voice moves six steps after the upper (the seed's 0-6-12)
PAD_GAP = 3     # a voice stops this long before its next note, so each needs one voice


def pad_velocity(pitch, trim=0):
    """Measured: this sound is louder the lower it is played (G3 about 7 dB
    above D4 at one velocity). Velocity takes that back, about 1 dB per
    semitone, so that the upper voice is not covered by the lower."""
    return max(24, min(118, round(100 - 5.7 * (D4 - pitch) + trim)))


def pad_line(sec, line, lag, trim):
    for i, (first, after, pitch) in enumerate(line):
        start = sec.bar(first) + (lag if first > 1 else 0)
        last = i == len(line) - 1
        end = sec.bar(after) + (0 if last else lag) - PAD_GAP
        sec.note(3, start, pitch, end - start, pad_velocity(pitch, trim))


def pad(sec):
    pad_line(sec, PAD_UPPER, 0, 0)
    pad_line(sec, PAD_LOWER, LOWER_LAG, -16)   # the lower voice about 3 dB under


def pad_automation(sec):
    t, v = 3, PAD_VOL
    # The slow change: the filter opens from the first bar to bar 90 and
    # closes to the end, with a dip for the seed's fade in 49-58.
    sec.curve(t, "filter_freq", [(0, 100), (sec.bar(13), 102), (sec.bar(29), 106),
                                 (sec.bar(45), 112), (sec.bar(51), 104), (sec.bar(59), 114),
                                 (sec.bar(83), 124), (sec.bar(91), 124), (sec.bar(99), 108),
                                 (sec.bar(109), 98)])
    # FM depth with it, less far.
    sec.curve(t, "a_level", [(sec.bar(59), 34), (sec.bar(83), 46), (sec.bar(91), 46),
                             (sec.bar(103), 30)])
    # Level: in from nothing, back for the seed's loudest bars so that the
    # pad does not cover it, out at the end.
    sec.curve(t, "volume", [(0, v - 30), (sec.bar(5), v), (sec.bar(81), v), (sec.bar(83), v - 8),
                            (sec.bar(91), v - 8), (sec.bar(95), v), (sec.bar(103), v),
                            (sec.bar(109), v - 26)])


# ------------------------------------------------------------------ all of it

def compose(sec, s):
    bass(sec)
    bass_automation(sec)
    hats(sec, s)
    hat_automation(sec)
    pad(sec)
    pad_automation(sec)
