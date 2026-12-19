"""Three tracks written to the seed on track 3, a slow pad.

The seed, bar by bar (see notes.md):

    1-2     silence
    3-15    G4+A4 held; under it D4, leaning to Eb4 in bars 7-8 and 11-12
    16-30   four-bar cycles: Eb for one bar (16, 20, 24, 28), D for three
    31-48   two bars Eb, two bars D; Eb held from 43 to 48
    49-57   only G4+A4 left;  58 silence
    59-97   two bars E4, two bars D4 (the Eb has become E); fading from 91
    98      silence
    99-105  G3 D4 A4 E5, a stack of fifths;  106-110 its tail

What is written here:

    track 1  "tide"    a pulsing bass below the seed: D, then A and G
    track 2  "ripple"  a plucked figure two octaves above it, into the delay
    track 4  "spray"   a hat that swells where the seed's tone swells

Each follows the seed's form by itself, reading `harm(bar)`, so each makes
sense alone with the seed.
"""
import patches
from score import accent, retrograde, scale, shift, thin, transpose

BAR = 16


# ------------------------------------------------------------ the seed's form

def harm(bar):
    """What the seed holds in this bar: 'D', 'Eb', 'E', 'dyad' (G+A only),
    'fifths' (the last chord) or None (silence)."""
    if bar <= 2 or bar in (58, 98) or bar >= 106:
        return None
    if bar >= 99:
        return "fifths"
    if bar <= 15:
        return "Eb" if bar in (7, 8, 11, 12) else "D"
    if bar <= 30:
        return "Eb" if bar % 4 == 0 else "D"
    if bar <= 42:
        return "Eb" if (bar - 31) % 4 < 2 else "D"
    if bar <= 48:
        return "Eb"
    if bar <= 57:
        return "dyad"
    if bar <= 94:
        return "E" if (bar - 59) % 4 < 2 else "D"
    return "E"  # 95-97


def swell_peak(bar):
    """True in the bar where the seed's tone (its a_level) swells most:
    the single Eb bars of 16-28, and the second bar of each Eb or E pair."""
    h = harm(bar)
    if h not in ("Eb", "E"):
        return False
    if 16 <= bar <= 30:
        return True
    return harm(bar - 1) == h and harm(bar - 2) != h


# The seed strikes its G+A again late in bars 30 and 82 (step 12), and that
# is where it needs most voices. All three tracks leave those four steps free,
# except one hat stroke that marks the restrike.
RESTRIKE = (30, 82)


def clear_restrike(bar, cell):
    return [n for n in cell if n[0] + n[2] <= 12] if bar in RESTRIKE else cell


# ------------------------------------------------------------ track 1: tide

# Bass cells, one bar each: (step, octave offset, length). A 3+3+2 pulse that
# never lands on beats 2 and 4, so it rocks against the seed's long notes
# rather than marching under them.
TIDE_HOLD = [(0, 0, 14)]                                   # one long note
TIDE_SLOW = [(0, 0, 5), (10, 0, 4)]                        # two of the three
TIDE = [(0, 0, 5), (6, 0, 3), (10, 0, 4)]                  # the pulse
TIDE_LIFT = [(0, 0, 5), (6, 0, 3), (10, 0, 3), (14, 12, 1)]   # octave pickup
TIDE_FULL = [(0, 0, 2.5), (3, 0, 2.5), (6, 0, 3), (10, 0, 3), (14, 12, 1)]

ROOT_A = {"D": "D2", "Eb": "D2"}     # bars 9-30: a D pedal; the Eb rubs on it
ROOT_B = {"D": "D2", "Eb": "Eb2"}    # bars 31-48: the bass gives way to the Eb
ROOT_C = {"D": "G1", "E": "A1"}      # bars 59-97: the fifths below the seed


def tide_bar(bar):
    """(cell, root, velocity) for the bass in this bar, or None."""
    h = harm(bar)
    if h in (None, "dyad") or bar < 9:
        return None                       # out for the seed's hold, 49-58
    if h == "fifths":
        return None                       # written as one note in compose()
    if bar <= 15:                         # intro: one long note a bar
        return TIDE_HOLD, ROOT_A[h], 78
    if bar <= 30:                         # pedal; hold still under each Eb
        if h == "Eb":
            return TIDE_HOLD, ROOT_A[h], 84
        return (TIDE_LIFT if bar % 4 == 3 else TIDE), ROOT_A[h], 92
    if bar <= 42:                         # two-bar pairs, lift into each change
        return (TIDE_LIFT if harm(bar + 1) != h else TIDE), ROOT_B[h], 96
    if bar <= 48:                         # the long Eb: thin out and stop
        return {43: TIDE, 44: TIDE_SLOW, 45: TIDE_SLOW, 46: TIDE_HOLD}.get(bar), ROOT_B[h], 86
    if bar <= 90:                         # the second half, at its fullest
        return (TIDE_FULL if harm(bar + 1) != h else TIDE_LIFT), ROOT_C[h], 100
    if bar <= 94:                         # the seed is fading: so does the pulse
        return TIDE, ROOT_C[h], 90
    return {95: TIDE_SLOW, 96: TIDE_HOLD}.get(bar), ROOT_C[h], 80


def tide(sec):
    for bar in range(1, 111):
        got = tide_bar(bar)
        if not got or not got[0]:
            continue
        cell, root, vel = got
        phrase = [(st, root, ln, vel if i == 0 else vel - 12) for i, (st, _, ln) in enumerate(cell)]
        phrase = [(st, transpose([(0, p, ln, v)], cell[i][1])[0][1], ln, v)
                  for i, (st, p, ln, v) in enumerate(phrase)]
        sec.notes(1, clear_restrike(bar, phrase), at=sec.bar(bar))
    # the last chord: its lowest note two octaves down, for as long as it holds
    sec.note(1, sec.bar(99), "G1", 6 * BAR + 8, 72)

    # slow changes: the bass opens from a plain sine to something with an edge
    sec.ramp(1, "a_level", to=34, start=sec.bar(17), end=sec.bar(43))    # brighter through the first half
    sec.ramp(1, "a_level", to=20, start=sec.bar(43), end=sec.bar(48))    # and back as it thins
    sec.ramp(1, "a_level", to=42, start=sec.bar(59), end=sec.bar(75))    # the second half's peak
    sec.ramp(1, "a_level", to=14, start=sec.bar(87), end=sec.bar(99))    # closing with the seed's filter
    sec.ramp(1, "volume", to=94, start=sec.bar(87), end=sec.bar(97))     # under the seed as its own volume falls
    sec.ramp(1, "volume", to=58, start=sec.bar(99), end=sec.bar(106))    # the last note fades with the seed


# ------------------------------------------------------------ track 2: ripple

# Pitches the pluck may take in each harmony, low to high. Index 1 is the
# seed's moving note two octaves up; the rest are its held G and A, and D.
POOL = {
    "D": ["A5", "D6", "G6", "A6", "D7"],
    "Eb": ["A5", "Eb6", "G6", "A6", "Eb7"],
    "E": ["A5", "E6", "G6", "A6", "E7"],
    "dyad": ["G5", "A5", "G6", "A6", "D7"],
}

# Cells of (step, pool index), in pairs: bar a states, bar b answers. Notes
# are 3 or more steps apart and avoid the steps where the echo of the note
# before falls (one echo is 3 steps), so the delay fills the gaps.
RIPPLE = {
    1: ([(0, 1)], [(4, 2)]),
    2: ([(0, 1), (10, 2)], [(4, 0), (10, 3)]),
    3: ([(0, 1), (4, 0), (10, 2), (14, 3)], [(2, 2), (6, 1), (10, 0)]),
    4: ([(0, 1), (4, 0), (7, 2), (10, 3), (14, 4)], [(2, 3), (6, 2), (10, 1), (13, 0)]),
}


def ripple_level(bar):
    """How busy the pluck is in this bar, 0 (silent) to 4."""
    h = harm(bar)
    if h in (None, "fifths") or bar < 7 or bar == 57:
        return 0
    if bar <= 15:
        return 1          # intro: enters with the seed's first Eb
    if bar <= 30:
        return 2
    if bar <= 42:
        return 3
    if bar <= 44:
        return 2          # the long Eb: thinning
    if bar <= 56:
        return 1          # through the seed's hold, on its G and A
    if bar <= 81:
        return 4          # the second half
    if bar <= 90:
        return 3
    if bar <= 94:
        return 2
    return 1


def ripple(sec, s):
    rng = s.rng("ripple")
    for bar in range(1, 111):
        level = ripple_level(bar)
        if not level:
            continue
        pool = POOL[harm(bar)]
        cell = RIPPLE[level][bar % 2]            # odd bars state, even bars answer
        phrase = [(st, pool[i], 2, 84) for st, i in cell]
        if level >= 3 and bar % 8 == 0:          # every eighth bar, backwards
            phrase = retrograde(phrase, BAR)
        if level >= 2:                           # leave a note out now and then, never the first
            phrase = thin(phrase, lambda i, n: i == 0 or rng.random() > 0.15)
        phrase = accent(phrase, [88, 70, 80, 66, 76])
        phrase = scale(phrase, velocity=0.9 + 0.2 * rng.random())
        sec.notes(2, clear_restrike(bar, phrase), at=sec.bar(bar))

    # the last chord, climbed once: its four notes an octave up, a bar apart,
    # each two steps after the seed's top note has spoken
    for i, p in enumerate(["G5", "D6", "A6", "E7"]):
        sec.note(2, sec.bar(99 + i, step=4), p, 2, 80 - 8 * i)

    # slow changes
    sec.ramp(2, "a_level", to=52, start=sec.bar(16), end=sec.bar(43))     # more bite as it gets busier
    sec.ramp(2, "a_level", to=30, start=sec.bar(43), end=sec.bar(57))     # soft through the hold
    sec.set(2, "a_level", 56, at=sec.bar(58))
    sec.ramp(2, "a_level", to=66, start=sec.bar(59), end=sec.bar(75))     # brightest at the peak
    sec.ramp(2, "a_level", to=30, start=sec.bar(87), end=sec.bar(99))     # dulling as the seed's filter closes
    sec.ramp(2, "delay_send", to=90, start=sec.bar(43), end=sec.bar(53))  # fewer notes, more echo
    sec.set(2, "delay_send", 60, at=sec.bar(58))
    sec.ramp(2, "delay_send", to=100, start=sec.bar(83), end=sec.bar(99))
    sec.ramp(2, "reverb_send", to=70, start=sec.bar(87), end=sec.bar(102))
    sec.ramp(2, "volume", to=70, start=sec.bar(49), end=sec.bar(57))      # receding in the hold
    sec.set(2, "volume", 104, at=sec.bar(58))


# ------------------------------------------------------------ track 4: spray

HAT_NOTE = "C6"
OFFBEATS = [(2, 62), (6, 54), (10, 62), (14, 54)]            # the anchor: offbeat eighths
GHOSTS = [(11, 30), (15, 36)]                                # sixteenths that lean into the beat
GHOSTS_2 = [(3, 28), (7, 34), (11, 30), (15, 38)]


def swell(steps, lo, hi, every=1):
    """Strokes whose velocity rises to the middle and falls again: the shape
    of the seed's a_level swell."""
    mid = (steps - 1) / 2
    return [(st, round(lo + (hi - lo) * (1 - abs(st - mid) / mid))) for st in range(0, steps, every)]


def spray_bar(bar, rng):
    """(step, velocity) strokes for the hat in this bar."""
    h = harm(bar)
    if h in (None, "fifths") or bar < 17:
        return []
    if bar == 57:                          # one rising bar into the seed's silence
        return [(st, 26 + 4 * st) for st in range(16)]
    if h == "dyad" or bar >= 97:
        return []
    if bar <= 30:                          # offbeats; a swell in each single Eb bar
        if h == "Eb":
            return swell(16, 34, 84)
        return OFFBEATS + (GHOSTS if bar % 2 == 0 else [])
    if bar <= 42:                          # swell in the second bar of each Eb pair
        if swell_peak(bar):
            return swell(16, 36, 90)
        return OFFBEATS + (GHOSTS_2 if h == "D" else GHOSTS)
    if bar <= 48:                          # the long Eb: thin to nothing by 47
        return {43: OFFBEATS + GHOSTS, 44: swell(16, 30, 80), 45: OFFBEATS, 46: OFFBEATS[::2]}.get(bar, [])
    if bar <= 90:                          # second half: sixteenths throughout
        if swell_peak(bar):
            return swell(16, 44, 98) if (bar - 60) % 8 == 0 else swell(16, 40, 86, every=2) + [(15, 60)]
        cell = OFFBEATS + GHOSTS_2
        return cell + ([(0, 40), (8, 34)] if h == "D" else [])
    if bar <= 94:
        return OFFBEATS + GHOSTS
    return OFFBEATS[::2] if bar == 96 else OFFBEATS    # 95-96


def spray(sec, s):
    rng = s.rng("spray")
    for bar in range(1, 111):
        strokes = spray_bar(bar, rng)
        if not strokes:
            continue
        phrase = [(st, HAT_NOTE, 1, max(1, min(127, v + rng.randint(-4, 4)))) for st, v in sorted(strokes)]
        phrase = clear_restrike(bar, phrase)
        if bar in RESTRIKE:
            phrase.append((12, HAT_NOTE, 1, 96))      # with the seed's G+A coming back
        sec.notes(4, phrase, at=sec.bar(bar))

    # slow changes: the hat gets longer and fuller towards the second half
    sec.ramp(4, "amp_decay", to=20, start=sec.bar(17), end=sec.bar(43))
    sec.ramp(4, "amp_decay", to=26, start=sec.bar(59), end=sec.bar(75))
    sec.ramp(4, "amp_decay", to=12, start=sec.bar(83), end=sec.bar(97))
    sec.ramp(4, "filter_base", to=78, start=sec.bar(31), end=sec.bar(43))    # more body
    sec.ramp(4, "filter_base", to=100, start=sec.bar(83), end=sec.bar(97))   # thinner as it leaves
    sec.ramp(4, "reverb_send", to=40, start=sec.bar(83), end=sec.bar(97))
    sec.ramp(4, "volume", to=60, start=sec.bar(87), end=sec.bar(97))


# ------------------------------------------------------------ sounds

def setup(s):
    # tide: a sine with a little FM for an edge, short release so it never
    # holds a second voice
    s.sound(1, phase_reset=1, algorithm=1, ratio_a=3, a_level=22, a_decay=60, a_end=40,
            amp_attack=2, amp_decay=80, amp_sustain=90, amp_release=14,
            filter_freq=70, level=127, volume=108)
    # ripple: a short pluck; the modulator decays fast so each note starts
    # bright and ends as a sine. It dies by itself (no sustain): one voice.
    s.sound(2, phase_reset=1, algorithm=1, ratio_a=3, a_level=44, a_decay=30, a_end=0,
            amp_attack=0, amp_decay=38, amp_sustain=0, amp_release=20,
            volume=104, delay_send=60, reverb_send=30)
    # spray: the measured hat, quieter, with a little delay so the offbeats shuffle
    s.sound(4, patches.HAT, volume=98, delay_send=25, reverb_send=12)


def compose(sec, s):
    tide(sec)
    ripple(sec, s)
    spray(sec, s)
