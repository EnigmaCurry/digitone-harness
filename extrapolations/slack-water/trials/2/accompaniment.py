"""Three tracks written to the seed on track 2 (trial 2 of slack-water).

What the seed is (see notes.md): a four-note figure, G Bb A D, struck at steps
0, 3, 6, 8. In bars 7-12 it takes a bar (16 steps); from bar 13 to bar 48 it
takes 12 steps, so it crosses the bar line and meets it again every 3 bars,
while its sound turns from a noise tick into a pitched pluck. Bars 49-58 are
the figure at half speed; bars 60-74 are the peak, back on the bar with a
fifth note, E; from bar 75 it loses Bb, climbs an octave and thins out;
silent from bar 96 except one last statement in bar 103.

The three readings, each meant to work alone with the seed:

  track 1  bass   reads the harmony. States the 4/4 bar the seed crosses,
                  in 4-bar phrases, with roots under the open figure.
  track 3  pad    reads the figure itself: G Bb A D sixteen times slower, so
                  one statement lasts 12 bars, breathing with the seed's
                  3-bar cycle. Low register, under the seed.
  track 4  hat    reads the timbre. The seed starts as the noise in the top
                  band and leaves it; the hat arrives as it goes (bar 29) and
                  holds the bar's offbeats.

Harmony: G dorian, tonal centre G. The seed gives G A Bb D and, from bar 59,
E. The pad uses only those. The bass adds C as a root (never F, never Eb),
and holds E back until the seed has played it.
"""
import score
from score import transpose, shift, stretch, scale, accent, thin

BASS, PAD, HAT = 1, 3, 4
BAR = 16


# ---------------------------------------------------------------- sounds

def setup(s):
    # Bass: a sine with a little 1x FM for definition, lowpassed. Almost all
    # of it below 150 Hz, where the seed has nothing.
    s.sound(BASS, phase_reset=1, level=127, volume=104,
            ratio_a=3, a_level=36, a_decay=70, a_end=30,
            filter_freq=52, filter_reso=0,
            amp_attack=4, amp_decay=110, amp_sustain=105, amp_release=20,
            reverb_send=4)

    # Pad: a soft sine with a trace of FM, slow attack and release, through
    # the (static) chorus and a lot of reverb. Sits a fifth to an octave
    # under the seed's G4-D5.
    s.sound(PAD, phase_reset=1, level=127, volume=52,
            ratio_a=3, a_level=22, a_decay=110, a_end=80,
            filter_freq=70,
            amp_attack=96, amp_decay=127, amp_sustain=127, amp_release=72,
            chorus_send=70, reverb_send=70, delay_send=0)

    # Hat: the measured FM hat from patches.py, a little quieter, with a
    # short echo three steps later (the seed's own step of 3).
    s.sound(HAT, phase_reset=1, level=127, volume=127,
            a_level=127, b_level=127, ratio_a=40, ratio_b=60,
            feedback=127, mix=64, filter_base=88,
            amp_attack=0, amp_decay=16, amp_sustain=0, amp_release=8,
            delay_send=30, reverb_send=12, pan=74)


# ---------------------------------------------------------------- bass phrases
# One-bar and two-bar cells on a root `r`.

def long2(r, v=100, pickup=False):
    """One note held for two bars; optionally struck again just before the end."""
    if pickup:
        return [(0, r, 26, v), (28, r, 3, max(1, v - 25))]
    return [(0, r, 29, v)]


def hold(r, v=100):
    """One note for a bar."""
    return [(0, r, 14, v)]


def push(r, v=104):
    """3 + 3 + 2: the bar divided the way the seed's figure divides its 12 steps."""
    return [(0, r, 5, v), (6, r, 5, v - 16), (12, r, 3, v - 24)]


def drive(r, v=108):
    """The peak's cell: strikes on the seed's own steps 0, 6, 8, 12, plus 14."""
    return [(0, r, 5, v), (6, r, 1.5, v - 26), (8, r, 3.5, v - 10),
            (12, r, 1.5, v - 30), (14, r, 1.5, v - 18)]


def bass_bars(sec, first_bar, cells):
    """Lay cells end to end from `first_bar`; each is (cell, bars it takes)."""
    bar = first_bar
    for cell, bars in cells:
        if cell is not None:
            sec.notes(BASS, cell, at=sec.bar(bar))
        bar += bars
    return bar


def write_bass(sec, s):
    G, Bb, C, D, E, lowD = "G2", "Bb2", "C3", "D3", "E2", "D2"

    # Bars 1-12: out. The seed assembles its figure alone.

    # Bars 13-24, cycle 1. The seed starts crossing the bar; the bass states
    # the bar with two-bar notes. G for eight bars, D, home.
    bass_bars(sec, 13, [
        (long2(G, 96), 2), (long2(G, 92, pickup=True), 2),
        (long2(G, 98), 2), (long2(G, 94, pickup=True), 2),
        (long2(lowD, 100), 2), (long2(G, 98, pickup=True), 2)])

    # Bars 25-36, cycle 2. One note a bar, a 3+3+2 push at the end of each
    # four; the roots start to move: G G G Bb | Bb Bb C C | D D G D.
    bass_bars(sec, 25, [
        (hold(G), 1), (hold(G, 94), 1), (hold(G), 1), (push(Bb), 1),
        (hold(Bb), 1), (hold(Bb, 94), 1), (hold(C), 1), (push(C), 1),
        (hold(D), 1), (hold(D, 94), 1), (hold(G), 1), (push(lowD), 1)])

    # Bars 37-48, cycle 3. The push in every bar: G G Bb Bb | G G C C, then
    # four bars on the low D, getting louder, towards bar 49.
    bass_bars(sec, 37, [
        (push(G), 1), (push(G, 100), 1), (push(Bb), 1), (push(Bb, 100), 1),
        (push(G), 1), (push(G, 100), 1), (push(C), 1), (push(C, 100), 1),
        (push(lowD, 98), 1), (push(lowD, 102), 1), (push(lowD, 106), 1),
        (thin(push(lowD, 110), [0, 1]) + [(12, lowD, 1.5, 90), (14, lowD, 1.5, 100)], 1)])

    # Bars 49-54: the seed at half speed, so the bass at half speed too.
    bass_bars(sec, 49, [(long2(G, 100), 2), (long2(Bb, 94), 2), (long2(C, 90), 2)])
    # Bars 55-56: out. The seed plays its figure an octave down (G3) and then
    # late, off the grid; the low register is left to it.
    # Bars 57-59: low D, a pedal under the seed's pickup into bar 60 (its
    # first E is in bar 59).
    bass_bars(sec, 57, [(long2(lowD, 92), 2),
                        ([(0, lowD, 11, 100), (12, lowD, 1.5, 84), (14, lowD, 1.5, 96)], 1)])

    # Bars 60-74: the peak. The seed's figure is back on the bar, with E.
    # G G Bb C | G G E C | G G Bb C | G E D. E enters the bass only here.
    rng = s.rng("bass-peak")
    bar = 60
    for r in [G, G, Bb, C, G, G, E, C, G, G, Bb, C, G, E, lowD]:
        cell = drive(r)
        if bar % 2 == 1:                      # every other bar drops one of the short notes
            cell = thin(cell, lambda i, n, d=rng.choice([1, 3, 4]): i != d)
        sec.notes(BASS, cell, at=sec.bar(bar))
        bar += 1

    # Bars 75-82: the seed drops Bb and starts to climb; the bass goes back
    # to the push, quieter each two bars: G G C C | G G D D.
    for i, r in enumerate([G, G, C, C, G, G, lowD, lowD]):
        sec.notes(BASS, push(r, 102 - 4 * (i // 2) * 2), at=sec.bar(75 + i))

    # Bars 83-94: the seed is a few high notes. One low G every four bars.
    for bar, v in [(83, 72), (87, 58), (91, 46)]:
        sec.notes(BASS, long2(G, v), at=sec.bar(bar))

    # Bars 95-102: out, with the seed. Bar 103: one G under its last statement.
    sec.note(BASS, sec.bar(103), G, 24, 60)

    # Slow change: the FM that gives the bass its edge grows from cycle 2 to
    # the peak and is taken away again after it; the filter follows.
    sec.ramp(BASS, "a_level", to=54, start=sec.bar(25), end=sec.bar(60))
    sec.ramp(BASS, "a_level", to=32, start=sec.bar(75), end=sec.bar(91))
    sec.ramp(BASS, "filter_freq", to=62, start=sec.bar(37), end=sec.bar(60))
    sec.ramp(BASS, "filter_freq", to=48, start=sec.bar(75), end=sec.bar(91))
    # The four bars of low D before bar 49 swell and fall back.
    sec.curve(BASS, "volume", [(sec.bar(45), None), (sec.bar(49) - 1, 110), (sec.bar(49), 104)])


# ---------------------------------------------------------------- pad phrases

# The seed's figure, an octave down, as it is in bars 13-48: 12 steps.
FIGURE = [(0, "G3", 3), (3, "Bb3", 3), (6, "A3", 2), (8, "D4", 4)]
# Sixteen times slower it lasts 192 steps: 12 bars. G for 3 bars, Bb for 3,
# A for 2, D for 4.
SLOW = stretch(FIGURE, 16)
# The second voice of each of the four dyads. D4 above G, Bb and A; when the
# line reaches D it drops to D3 and A3 sits above it.
COMPANION = ["D4", "D4", "D4", "A3"]
LAST_LINE = "D3"

GAP = 7      # steps of rest at the end of every swell, for the release


def dyads(line_only_first=False, restrike=False, velocity=92):
    """One 12-bar statement of the slow figure as dyads.

    `line_only_first`: the first segment is the line alone.
    `restrike`: every segment is struck twice, so the swells come twice as often.
    """
    out = []
    for i, (step, pitch, length, _) in enumerate(map(score._note, SLOW)):
        low = score.songmod.parse_pitch(LAST_LINE) if i == 3 else pitch
        chord = [low] if (i == 0 and line_only_first) else [low, COMPANION[i]]
        if restrike:
            half = length / 2
            out.append((step, chord, half - GAP, velocity))
            out.append((step + half, chord, half - GAP, velocity - 8))
        else:
            out.append((step, chord, length - GAP, velocity))
    return out


def swell(sec, bar, chord, bars, v=92, gap=GAP):
    sec.note(PAD, sec.bar(bar), chord, bars * BAR - gap, v)


def write_pad(sec, s):
    # Bars 2-6: G3 alone, arriving with the seed's first G. Bars 7-12: the
    # fifth, when the seed's figure first reaches D.
    swell(sec, 2, "G3", 5, 80)
    swell(sec, 7, ["G3", "D4"], 6, 86)

    # Bars 13-48: three statements of the slow figure, one per 12 bars.
    sec.notes(PAD, dyads(line_only_first=True, velocity=88), at=sec.bar(13))   # 13-24
    sec.notes(PAD, dyads(velocity=92), at=sec.bar(25))                          # 25-36
    sec.notes(PAD, dyads(restrike=True, velocity=96), at=sec.bar(37))           # 37-48

    # Bars 49-58: the seed at half speed, in more reverb. Long swells.
    swell(sec, 49, ["G3", "D4"], 4, 96)
    swell(sec, 53, ["A3", "D4"], 2, 90)
    # Bars 55-58: the seed drops to G3, the pad's register; the pad moves
    # above it, to D4 and G4.
    swell(sec, 55, ["D4", "G4"], 4, 84)
    # Bar 59: the seed's pickup (D, then its first E). A3 and D4 under it.
    swell(sec, 59, ["A3", "D4"], 1, 90, gap=5)

    # Bars 60-74: the peak. The seed is on the bar again, so the swells are
    # two bars long. E joins the pad's notes, a sixth above G.
    two_bar = [["Bb3", "D4"], ["G3", "E4"], ["A3", "D4"], ["G3", "E4"],
               ["Bb3", "D4"], ["G3", "E4"], ["Bb3", "D4"]]
    for i, chord in enumerate(two_bar):
        swell(sec, 60 + 2 * i, chord, 2, 100 - 4 * (i % 2))
    swell(sec, 74, ["A3", "D4"], 1, 92, gap=5)

    # Bars 75-82: the seed drops Bb, and so does the pad: open fifths.
    for i, chord in enumerate([["G3", "D4"], ["A3", "E4"], ["G3", "D4"], ["D3", "A3"]]):
        swell(sec, 75 + 2 * i, chord, 2, 94 - 5 * i)

    # Bars 83-95: under the seed's last high notes, four-bar swells, fading.
    swell(sec, 83, ["A3", "D4"], 4, 80)
    swell(sec, 87, ["G3", "D4"], 4, 74)
    swell(sec, 91, ["G3", "D4"], 5, 66)
    # Bars 96-102, the seed's silence: a single G3, so the silence is not
    # empty and the last statement has something to land on.
    swell(sec, 96, "G3", 7, 56)
    # Bars 103-105: the fifth once more, under the seed's last statement.
    swell(sec, 103, ["G3", "D4"], 3, 70)

    # Slow change. Fade in over the intro; a little brighter towards the
    # peak; darker and further away to the end.
    sec.ramp(PAD, "volume", frm=34, to=52, start=sec.bar(2), end=sec.bar(13))
    sec.ramp(PAD, "filter_freq", to=84, start=sec.bar(37), end=sec.bar(60))
    sec.ramp(PAD, "a_level", to=34, start=sec.bar(37), end=sec.bar(60))
    sec.ramp(PAD, "filter_freq", to=62, start=sec.bar(75), end=sec.bar(96))
    sec.ramp(PAD, "a_level", to=16, start=sec.bar(75), end=sec.bar(96))
    sec.ramp(PAD, "reverb_send", to=100, start=sec.bar(83), end=sec.bar(96))
    # From bar 37 the seed's own energy moves into the pad's band; the pad
    # steps back a little as it does.
    sec.ramp(PAD, "volume", to=46, start=sec.bar(37), end=sec.bar(49))
    # From bar 83 the seed fades (its volume and velocities fall); the pad
    # fades under it, stays low through the silence, and comes up a little
    # for the last statement in bar 103.
    sec.ramp(PAD, "volume", to=28, start=sec.bar(83), end=sec.bar(96))
    sec.ramp(PAD, "volume", to=38, start=sec.bar(102), end=sec.bar(103))


# ---------------------------------------------------------------- hat phrases

TICK = "C6"
OFFBEATS = [(2, TICK, 1, 78), (6, TICK, 1, 96), (10, TICK, 1, 80), (14, TICK, 1, 100)]
SPARSE = thin(OFFBEATS, [1, 3])                      # steps 6 and 14
HALF = [(8, TICK, 1, 92)]                            # the half-time bar: beat 3 only
ROLL = [(12, TICK, 1, 50), (13, TICK, 1, 66), (14, TICK, 1, 84), (15, TICK, 1, 104)]


def ghosts(rng, steps, chance, lo=28, hi=52):
    """Quiet extra ticks on some of `steps`."""
    return [(st, TICK, 1, rng.randint(lo, hi)) for st in steps if rng.random() < chance]


def sixteenths(rng):
    """The peak's bar: offbeat eighths loud, the beats quiet, the odd steps as ghosts."""
    beats = [(st, TICK, 1, 44) for st in (0, 4, 8, 12)]
    return sorted(OFFBEATS + beats + ghosts(rng, range(1, 16, 2), 0.6, 26, 58))


def write_hat(sec, s):
    rng = s.rng("hat")
    # Bars 1-28: out. Here the seed is itself the tick in the top band.

    # Bars 29-36: two ticks a bar (steps 6, 14), coming up from nothing as
    # the seed's noise starts to go.
    for bar in range(29, 37):
        sec.notes(HAT, SPARSE, at=sec.bar(bar))
    # Bars 37-44: all four offbeats, now and then a ghost.
    for bar in range(37, 45):
        sec.notes(HAT, sorted(OFFBEATS + ghosts(rng, (5, 9, 13), 0.25)), at=sec.bar(bar))
    # Bars 45-48: the seed is all pitch now. More ghosts; a roll into bar 49.
    for bar in range(45, 49):
        cell = sorted(OFFBEATS + ghosts(rng, (1, 5, 9, 11, 13), 0.4))
        if bar == 48:
            cell = thin(cell, lambda i, n: n[0] < 12) + ROLL
        sec.notes(HAT, cell, at=sec.bar(bar))

    # Bars 49-54: half time with the seed: beat 3, and a ghost before the bar line.
    for bar in range(49, 55):
        sec.notes(HAT, HALF + ghosts(rng, (14,), 0.5), at=sec.bar(bar))
    # Bars 55-58: out. The seed plays late against the grid here (bar 56-57).
    # Bar 59: a roll into the peak.
    sec.notes(HAT, ROLL, at=sec.bar(59))

    # Bars 60-74: the peak, sixteenths. Every fourth bar ends in a roll.
    for bar in range(60, 75):
        cell = sixteenths(rng)
        if bar in (63, 67, 71, 74):
            cell = thin(cell, lambda i, n: n[0] < 12) + ROLL
        sec.notes(HAT, cell, at=sec.bar(bar))

    # Bars 75-82: back to the offbeats as the seed loses Bb, each bar quieter.
    for i, bar in enumerate(range(75, 83)):
        cell = sorted(OFFBEATS + ghosts(rng, (5, 9, 13), 0.3))
        sec.notes(HAT, scale(cell, velocity=1.0 - 0.05 * i), at=sec.bar(bar))
    # Bars 83-90: steps 6 and 14. Bars 91-94: step 14 of every other bar.
    for i, bar in enumerate(range(83, 91)):
        sec.notes(HAT, scale(SPARSE, velocity=0.62 - 0.04 * i), at=sec.bar(bar))
    for bar in (91, 93):
        sec.note(HAT, sec.bar(bar) + 14, TICK, 1, 30)
    # Bars 95-110: out.

    # Slow change. Level: up from nothing over bars 29-45. Length: a closed
    # tick that opens a little for the peak. Echo: more of it as the hat
    # thins at the end, as the seed's own delay send rises.
    sec.ramp(HAT, "volume", frm=80, to=127, start=sec.bar(29), end=sec.bar(45))
    sec.ramp(HAT, "amp_decay", to=20, start=sec.bar(45), end=sec.bar(60))
    sec.ramp(HAT, "amp_decay", to=13, start=sec.bar(75), end=sec.bar(83))
    sec.ramp(HAT, "filter_base", to=78, start=sec.bar(45), end=sec.bar(60))
    sec.ramp(HAT, "filter_base", to=94, start=sec.bar(75), end=sec.bar(91))
    sec.ramp(HAT, "delay_send", to=70, start=sec.bar(75), end=sec.bar(91))
    # The seed leans left from bar 59 (pan 46, then 40); the hat is a little right.
    sec.ramp(HAT, "pan", to=84, start=sec.bar(59), end=sec.bar(83))


def compose(sec, s):
    write_bass(sec, s)
    write_pad(sec, s)
    write_hat(sec, s)
