"""Three tracks written to a tuned kick drum (the seed, track 1).

The seed is a kick on G1 whose off-beat hit (step 10 of the bar) sometimes
drops to F1, or rises to Bb1 or C2: the kick is also the piece's bass line.
So none of these tracks is a sub bass. Each one answers the kick from a
register and a rhythm of its own:

  track 2  "undertow"  a tenor bass an octave above the kick (F2-G3), on the
                       eighths the kick leaves free; it repeats the pitch the
                       kick has just played at step 10, and sings the kick's
                       pitches as long notes while the kick is silent.
  track 3  "silt"      short three-note chords (G3-Bb4) on the 16th after the
                       kick (steps 3 and 11), sent to the dotted-eighth delay;
                       held chords in the kick's silence.
  track 4  "spray"     a hat that ticks every 3 steps against the kick's 4,
                       the same 3 steps as one echo of the delay.

Harmony: G minor without a sixth (G A Bb C D F). See notes.md.

The seed's form, in bars (what every track here follows):

   1-12   two soft hits a bar (steps 0 and 10); step 10 is F in 7-8, 11-12
  13-16   a third hit (step 8); the sound hardens from here to bar 21
  17-28   four on the floor plus step 10; step 10 is F in bars 20, 24, 28
  29-44   4-bar cycle at step 10: G, Bb, F, F
  45-48   thins out: bar 47 has three hits, bar 48 one
  49-58   silent
  59-66   back at full strength, G only
  67-74   loudest; step 10 and 14 are C in bars 67-68, 71-72
  75-82   the same, its off-beats getting quieter
  83-90   hits at 0, 8, 10 only (C in 83-84, 87-88)
  91-104  two hits a bar again (C in 91-92, 95-98), fading
  105     one last hit; 106-110 silent
"""
from score import accent, scale, shift, thin, transpose

BASS, CHORD, HAT = 2, 3, 4
BAR = 16


# ------------------------------------------------------------ the seed's map

def kick_colour(bar):
    """The pitch class the kick plays at step 10 of this bar ("G" if it stays
    on its root or does not play there). Copied from seed.toml by hand."""
    if bar in (7, 8, 11, 12, 16, 20, 24, 28, 45, 46, 47):
        return "F"
    if 29 <= bar <= 44:
        return ("G", "Bb", "F", "F")[(bar - 29) % 4]
    if bar in (67, 68, 71, 72, 75, 76, 79, 80, 83, 84, 87, 88, 91, 92, 95, 96, 97, 98):
        return "C"
    return "G"


# ------------------------------------------------------------------ sounds

def setup(s):
    # undertow: a sine with a little FM that dies away inside each note, behind
    # a lowpass. No sends: it stays dry and short, out of the kick's reverb.
    s.sound(BASS,
            phase_reset=1,
            a_level=46, a_decay=45, a_end=20,
            filter_freq=58, filter_reso=10,
            amp_attack=0, amp_decay=50, amp_sustain=80, amp_release=14,
            volume=112)

    # silt: a plucked FM chord. The modulator falls quickly, so each stab starts
    # bright and ends as near-sines; no filter envelope and no drive (those
    # have made ticks on chords). The delay does the rest.
    s.sound(CHORD,
            phase_reset=1,
            a_level=58, a_decay=38, a_end=10,
            filter_freq=62, filter_reso=20,
            amp_attack=0, amp_decay=42, amp_sustain=0, amp_release=20,
            volume=84,
            delay_send=80, reverb_send=45, chorus_send=40)

    # spray: the measured hat from patches.py, louder (at volume 84 it
    # measured a peak of -26 dBFS) and a little longer.
    import patches
    s.sound(HAT, patches.HAT, volume=120, amp_decay=CLOSED, reverb_send=12)


# ------------------------------------------------------------------- bass

# Bar-long cells. The kick owns steps 0, 4, 8, 10, 12 when it is in full
# flow; these cells use 2, 6, 14 and the odd 16ths next to them.
def b_breath(answer=None):
    """Intro and outro: one long G in the gap between the kick's two hits,
    and optionally an answer after the kick's second hit."""
    cell = [(4, "G2", 4, 96)]
    if answer:
        cell.append((14, answer, 2, 84))
    return cell


def b_off(last="G2", six="G2", pops=(), ghost=None):
    """The groove: off-beat eighths at 2, 6 and 14. `six` and `last` are the
    pitches at 6 and 14; `pops` adds an octave G3 on the 16th after 2 or 6;
    `ghost` adds a soft note at step 7."""
    cell = [(2, "G2", 1.5, 100), (6, six, 1.5, 94), (14, last, 1.5, 98)]
    for p in pops:
        cell.append((p, "G3", 1, 70))
    if ghost:
        cell.append((7, ghost, 1, 62))
    return sorted(cell)


def b_half(first, second, at=12):
    """Bars 83-90, where the kick has left steps 4 and 12: the bass takes them."""
    return [(4, first, 3, 96), (at, second, 2, 86)]


ANSWER = {"F": "F2", "Bb": "Bb2", "C": "C3"}


def bass(sec, s):
    rng = s.rng("undertow")

    def put(bar, cell, gain=1.0):
        # a few velocity units of unevenness, the same on every build
        cell = [(st, p, l, max(1, min(127, round(v * gain) + rng.randint(-4, 4)))) for st, p, l, v in cell]
        sec.notes(BASS, cell, at=sec.bar(bar))

    # 1-4: the kick alone.
    # 5-12: one G a bar between the kick's hits. Every second bar it adds an
    # answer at step 14: D where the kick stayed on G, F where the kick went
    # to F (bars 7-8, 11-12).
    for bar in range(5, 13):
        if kick_colour(bar) == "F":
            put(bar, b_breath("F2"), 0.9)
        else:
            put(bar, b_breath("D3" if bar % 2 == 0 else None), 0.9)

    # 13-16: the kick gains a hit; the bass moves to the off-beats.
    put(13, thin(b_off(), [0, 1]))
    put(14, b_off("D3"))
    put(15, thin(b_off(), [0, 1]))
    put(16, b_off("F2"))

    # 17-28: three 4-bar phrases. Bar 4 of each ends on the kick's F.
    for i, first in enumerate((17, 21, 25)):
        put(first, b_off())
        put(first + 1, b_off(("D3", "Bb2", "D3")[i]))
        put(first + 2, b_off(ghost="Bb2", pops=(15,) if i == 2 else ()))
        put(first + 3, b_off("F2"))

    # 29-44: the kick's 4-bar cycle G, Bb, F, F. The bass states each colour
    # at step 14, after the kick has played it; in bar 2 already at step 6.
    for i, first in enumerate((29, 33, 37, 41)):
        busy = i >= 2                       # 37-44: octave pops
        put(first, b_off("D3", pops=(3,) if busy else ()))
        put(first + 1, b_off("Bb2", six="Bb2"))
        put(first + 2, b_off("F2", pops=(7,) if busy else ()))
        put(first + 3, b_off("D3", six="F2", ghost="A2" if i % 2 else None))

    # 45-48: thins with the kick.
    put(45, b_off("F2"))
    put(46, thin(b_off("F2"), [0, 2]), 0.92)
    put(47, [(4, "G2", 3, 88)])
    put(48, [(4, "G2", 8, 78)])

    # 49-58, the kick's silence: the bass sings the kick's own pitches as long
    # notes, two bars each: G, F (heard), Bb (heard), C (to come), then D,
    # which the kick never plays, to lead back to G at bar 59.
    for first, pitch, vel in ((49, "G2", 76), (51, "F2", 80), (53, "Bb2", 84), (55, "C3", 90), (57, "D3", 96)):
        start = 8 if first == 49 else 0     # let the last kick ring first
        sec.note(BASS, sec.bar(first) + start, pitch, 2 * BAR - start - 2, vel)

    # 59-66: the kick is back on G alone; full groove with octave pops.
    for first in (59, 63):
        put(first, b_off(pops=(3,)))
        put(first + 1, b_off("D3", pops=(7,)))
        put(first + 2, b_off(pops=(3,)))
        if first == 59:
            put(first + 3, b_off("Bb2", ghost="D3"))
    # bar 66: the kick has a pickup at step 14, so the bass moves to 15 and
    # names the C that the kick is about to bring.
    put(66, [(2, "G2", 1.5, 100), (6, "G2", 1.5, 94), (7, "Bb2", 1, 66), (15, "C3", 1, 92)])

    # 67-74, the loudest passage, and 75-82, the same with the pops falling
    # away. In C bars the bass has C at step 6 and answers the kick's C pickup
    # (step 14) one 16th later.
    for first in (67, 71, 75, 79):
        late = first >= 75
        gain = 1.0 if not late else (0.95 if first == 75 else 0.9)
        c1 = [(2, "G2", 1.5, 100), (3, "G3", 1, 72), (6, "C3", 1.5, 96), (15, "C3", 1, 90)]
        c2 = [(2, "G2", 1.5, 100), (6, "C3", 1.5, 96), (7, "G3", 1, 70), (15, "D3", 1, 88)]
        g1 = b_off("Bb2", pops=(3,))
        g2 = b_off("D3", pops=(7,)) + [(15, "F3", 1, 74)]
        if late:                            # drop the octave pops
            keep = lambda i, n: n[1] != 43
            c1, c2, g1 = thin(c1, keep), thin(c2, keep), thin(g1, keep)
            g2 = thin(g2, lambda i, n: n[1] not in (43, 41))
        for k, cell in enumerate((c1, c2, g1, g2)):
            put(first + k, cell, gain)

    # 83-90: the kick has left steps 4 and 12, so the bass takes them, in
    # longer notes.
    for first in (83, 87):
        g = 0.9 if first == 83 else 0.84
        put(first, b_half("C3", "G2", at=14), g)
        put(first + 1, b_half("C3", "G2", at=14), g)
        put(first + 2, b_half("G2", "Bb2"), g)
        put(first + 3, b_half("G2", "D3"), g)

    # 91-104: as in the intro, one G between the kick's two hits, answering
    # the kick's C; then G alone, fading with the kick.
    put(91, b_breath("C3"), 0.84)
    put(92, b_breath("C3"), 0.84)
    put(93, b_breath("D3"), 0.82)
    put(94, [(4, "G2", 6, 80)])
    for bar in range(95, 99):
        put(bar, b_breath("C3" if bar < 98 else None), 0.8 - 0.03 * (bar - 95))
    for bar in range(99, 105):
        put(bar, b_breath(), 0.68 - 0.05 * (bar - 99))
    # 105: after the kick's last hit, one last long G.
    sec.note(BASS, sec.bar(105) + 4, "G2", 10, 40)

    # The tone over the whole length: dark at first, opening through the
    # first build, wide open in the silence (where it is alone down there),
    # brightest at 67-74, closing to the end.
    sec.curve(BASS, "filter_freq", [
        (0, 50), (sec.bar(17), 58), (sec.bar(45), 68),
        (sec.bar(49), 60), (sec.bar(58), 76), (sec.bar(59), 68),
        (sec.bar(67), 74), (sec.bar(75), 74), (sec.bar(91), 58), (sec.bar(105), 48)])
    sec.curve(BASS, "a_level", [
        (0, 40), (sec.bar(29), 46), (sec.bar(67), 54), (sec.bar(75), 54),
        (sec.bar(95), 42)])
    # in the silence a little reverb, since the notes are long and alone
    sec.curve(BASS, "reverb_send", [
        (sec.bar(48), 0), (sec.bar(50), 30), (sec.bar(57), 30), (sec.bar(59), 0)])


# ------------------------------------------------------------------ chords

VOICING = {
    "Gm":   ["G3", "Bb3", "D4"],    # home
    "Gm7":  ["Bb3", "D4", "F4"],    # home, top voice on F
    "Gsus": ["G3", "C4", "D4"],     # home under the kick's C
    "F":    ["A3", "C4", "F4"],     # the kick's F
    "Bb":   ["D4", "F4", "Bb4"],    # the kick's Bb: the highest chord
    "C":    ["C4", "F4", "G4"],     # the kick's C
    "Dm":   ["D4", "F4", "A4"],     # only in the silence, leading back
}


def chords(sec, s):
    rng = s.rng("silt")

    def stab(bar, step, name, vel=92, length=1.5):
        sec.note(CHORD, sec.bar(bar) + step, VOICING[name], length,
                 max(1, min(127, vel + rng.randint(-5, 5))))

    def at11(bar):
        """The chord for the 16th after the kick's step-10 hit: its colour."""
        return {"G": "Gm", "F": "F", "Bb": "Bb", "C": "C"}[kick_colour(bar)]

    # 1-2: the kick alone.
    # 3-12: one stab every two bars, right after the kick's second hit; the
    # delay repeats it. F where the kick has just played F (bars 7, 11).
    for bar in (3, 5, 7, 9, 11):
        stab(bar, 11, at11(bar), 78)
    # 13-16: every bar.
    for bar in range(13, 17):
        stab(bar, 11, "Gm7" if bar == 14 else at11(bar), 84)

    # 17-28: a 2-bar figure: a stab after the downbeat (step 3), and in the
    # second bar another after step 10. The top voice alternates D and F.
    for bar in range(17, 29):
        second = (bar - 17) % 2 == 1
        stab(bar, 3, "Gm7" if second else "Gm", 90)
        if second:
            stab(bar, 11, at11(bar), 86)

    # 29-44: the kick's cycle G, Bb, F, F is answered at step 11 in bars 2,
    # 3 and 4; bar 1 has the downbeat stab only. 37-44 add a stab at step 7.
    for bar in range(29, 45):
        k = (bar - 29) % 4
        stab(bar, 3, ("Gm", "Gm7", "Gm", "Gm7")[k], 92)
        if k:
            stab(bar, 11, at11(bar), 90 if k == 1 else 86)
        if bar >= 37 and k in (0, 2):
            stab(bar, 7, "Gm7", 74)

    # 45-48: thins with the kick; nothing in bar 48.
    stab(45, 3, "Gm", 88)
    stab(45, 11, "F", 84)
    stab(46, 11, "F", 80)
    stab(47, 11, "F", 74)

    # 49-58, the kick's silence: the same sound held. During bar 48 the amp
    # envelope is changed from a pluck to a slow swell (no note is sounding),
    # and changed back at the end of bar 58. Two bars a chord: G, F, Bb, C,
    # Dm, the kick's pitches in the order it used them, then the chord that
    # leads back.
    sec.curve(CHORD, "amp_sustain", [(sec.bar(48) + 4, 0), (sec.bar(48) + 12, 100),
                                     (sec.bar(59) - 1.5, 100), (sec.bar(59) - 0.5, 0)])
    sec.curve(CHORD, "amp_attack", [(sec.bar(48) + 4, 0), (sec.bar(48) + 12, 60),
                                    (sec.bar(59) - 1.5, 60), (sec.bar(59) - 0.5, 0)])
    sec.curve(CHORD, "amp_release", [(sec.bar(48) + 4, 20), (sec.bar(48) + 12, 40),
                                     (sec.bar(59) - 1.5, 40), (sec.bar(59) - 0.5, 20)])
    for first, name, vel in ((49, "Gm", 70), (51, "F", 74), (53, "Bb", 78), (55, "C", 84), (57, "Dm", 90)):
        sec.note(CHORD, sec.bar(first), VOICING[name], 2 * BAR - 3, vel)

    # 59-66: both stabs in every bar, G only as the kick is.
    for bar in range(59, 67):
        second = (bar - 59) % 2 == 1
        stab(bar, 3, "Gm7" if second else "Gm", 96)
        stab(bar, 11, "Gm" if second else "Gm7", 88)
    # 67-74: the kick's C. In C bars: sus4 after the downbeat, the C chord
    # after step 10. In G bars 69 and 73 a third stab at step 7.
    for bar in range(67, 75):
        c = kick_colour(bar) == "C"
        stab(bar, 3, "Gsus" if c else "Gm7", 98)
        stab(bar, 11, "C" if c else "Gm", 92)
        if bar in (69, 73):
            stab(bar, 7, "Gm7", 78)
    # 75-82: one stab a bar: the answer in C bars, the downbeat stab in G bars.
    for bar in range(75, 83):
        if kick_colour(bar) == "C":
            stab(bar, 11, "C", 88 - (bar - 75))
        else:
            stab(bar, 3, "Gm7" if bar % 2 else "Gm", 88 - (bar - 75))
    # 83-90: one stab a bar after the downbeat, left to the delay.
    for bar in range(83, 91):
        stab(bar, 3, "Gsus" if kick_colour(bar) == "C" else "Gm", 80 - (bar - 83))
    # 91-104: as in the intro, every two bars after the kick's second hit.
    for bar, vel in ((91, 76), (93, 74), (95, 72), (97, 70), (99, 66), (101, 60), (103, 54)):
        stab(bar, 11, at11(bar), vel)
    # 105: the kick's last hit is answered once more; the echoes end the track.
    # (louder than the stabs before it: measured at velocity 56, bar 106 was
    # already at -54 dBFS.)
    stab(105, 11, "Gm7", 84)

    # Over the whole length: the filter opens to bar 45, opens fully over the
    # silence, is brightest at 67-74 and closes again; the delay send rises as
    # the stabs get rarer towards the end.
    sec.curve(CHORD, "filter_freq", [
        (0, 52), (sec.bar(13), 56), (sec.bar(29), 64), (sec.bar(45), 72),
        (sec.bar(49), 56), (sec.bar(58), 84), (sec.bar(59) - 1, 84), (sec.bar(59), 72),
        (sec.bar(67), 80), (sec.bar(75), 80), (sec.bar(91), 64), (sec.bar(105), 54)])
    sec.curve(CHORD, "delay_send", [
        (0, 90), (sec.bar(17), 70), (sec.bar(47), 70), (sec.bar(49), 40),
        (sec.bar(58), 40), (sec.bar(59), 70), (sec.bar(75), 70), (sec.bar(83), 100),
        (sec.bar(105), 110)])
    sec.curve(CHORD, "reverb_send", [
        (0, 45), (sec.bar(47), 45), (sec.bar(49), 70), (sec.bar(58), 70),
        (sec.bar(59), 40), (sec.bar(83), 40), (sec.bar(105), 70)])


# -------------------------------------------------------------------- hats

CLOSED, OPEN = 17, 42     # amp_decay of a closed and an open hat
PITCH = "C6"


def hat_velocity(step_in_bar):
    """The anchor of the 3-against-4 pattern: a hit is loudest when it lands
    on an off-beat eighth (2, 6, 10, 14), softest on the kick's beats."""
    if step_in_bar % 4 == 2:
        return 104
    if step_in_bar % 4 == 0:
        return 58
    return 78


def hats(sec, s):
    rng = s.rng("spray")
    opens = []
    taken = set()          # steps that already have a hit

    def run(first_bar, last_bar, every, phase=2, gain=1.0, gain_end=None, drop=0.0, skip=()):
        """Hits every `every` steps from `phase` steps into first_bar to the
        end of last_bar. `gain` to `gain_end` is a crescendo or a fade;
        `drop` is the share of on-beat hits left out; `skip` is step ranges
        (absolute) kept clear for an open hat."""
        start, end = sec.bar(first_bar) + phase, sec.bar(last_bar + 1)
        t = start
        while t < end:
            g = gain if gain_end is None else gain + (gain_end - gain) * (t - start) / (end - start)
            v = hat_velocity(t % BAR)
            clear = any(a <= t < b for a, b in skip)
            dropped = v < 60 and rng.random() < drop
            if not clear and not dropped:
                taken.add(t)
                sec.note(HAT, t, PITCH, 0.5, max(1, min(127, round(v * g) + rng.randint(-5, 5))))
            t += every

    def open_hat(bar, vel=96):
        """An open hat at step 14 of a bar: the decay is lengthened for that
        one hit. The pattern is kept clear around it."""
        t = sec.bar(bar) + 14
        opens.append((t - 1, t + 3))
        sec.curve(HAT, "amp_decay", [(t - 0.75, CLOSED), (t - 0.25, OPEN), (t + 2.25, OPEN), (t + 2.75, CLOSED)])
        sec.note(HAT, t, PITCH, 2, vel)

    # the open hats first, so that the runs can leave room for them
    for bar in (32, 36, 40, 44):            # end of each kick cycle G, Bb, F, F
        open_hat(bar, 90)
    for bar in (62, 66, 68, 70, 72, 74, 78, 82):   # 67-74: every second bar
        open_hat(bar, 98 if 67 <= bar <= 74 else 92)

    # 1-12: nothing. The kick's soft two-hit intro is left alone.
    # 13-16: enters with the kick's third hit, every 6 steps, quietly.
    run(13, 16, every=6, gain=0.6, gain_end=0.8)
    # 17-28: every 3 steps, restarted every 4 bars so that each of the kick's
    # phrases begins the same way; a third of the on-beat hits left out.
    for first in (17, 21, 25):
        run(first, first + 3, every=3, gain=0.85, drop=0.33)
    # 29-44: the same against the kick's 4-bar cycle, a little louder, each
    # cycle ending in an open hat.
    for first in (29, 33, 37, 41):
        run(first, first + 3, every=3, gain=0.92, drop=0.2, skip=opens)
    # 45-48: thins with the kick.
    run(45, 46, every=6, gain=0.8, gain_end=0.6)
    run(47, 48, every=12, gain=0.6, gain_end=0.4)
    # 49-52: silent with the kick.
    # 53-58: comes back alone and builds to the kick's return: every 6 steps,
    # then every 3, then every step in bar 58.
    run(53, 56, every=6, gain=0.4, gain_end=0.7)
    run(57, 57, every=3, phase=0, gain=0.7, gain_end=0.8)
    run(58, 58, every=1, phase=0, gain=0.5, gain_end=1.0)
    # 59-66: full pattern, restarted every 4 bars, open hat at each phrase end.
    for first in (59, 63):
        run(first, first + 3, every=3, gain=0.96, drop=0.15, skip=opens)
    # 67-74: the loudest passage: nothing left out, and soft extra 16ths in
    # the second half of every second bar.
    for first in (67, 71):
        run(first, first + 3, every=3, gain=1.0, skip=opens)
        for bar in (first + 1, first + 3):
            for st in (7, 9, 11):
                if sec.bar(bar) + st not in taken:
                    sec.note(HAT, sec.bar(bar) + st, PITCH, 0.5, 52 + rng.randint(-4, 4))
    # 75-82: as 59-66, fading a little.
    for first, g in ((75, 0.92), (79, 0.84)):
        run(first, first + 3, every=3, gain=g, drop=0.25, skip=opens)
    # 83-90: every 6 steps, as the kick halves.
    run(83, 90, every=6, gain=0.8, gain_end=0.6)
    # 91-98: every 12 steps; 99-104 every 24; gone before the kick's last hit.
    run(91, 98, every=12, phase=6, gain=0.6, gain_end=0.45)
    run(99, 104, every=24, phase=6, gain=0.45, gain_end=0.25)

    # Over the whole length: the highpass inside the hat comes down towards
    # 67-74 (a fuller, more metallic hat by the patch's own description) and
    # goes back up; more reverb where the hat is sparse or alone.
    sec.curve(HAT, "filter_base", [
        (0, 100), (sec.bar(29), 94), (sec.bar(49), 96), (sec.bar(59), 90),
        (sec.bar(67), 82), (sec.bar(75), 82), (sec.bar(91), 98)])
    sec.curve(HAT, "reverb_send", [
        (0, 25), (sec.bar(17), 10), (sec.bar(45), 10), (sec.bar(53), 40),
        (sec.bar(58), 20), (sec.bar(59), 10), (sec.bar(83), 10), (sec.bar(99), 45)])


def compose(sec, s):
    bass(sec, s)
    chords(sec, s)
    hats(sec, s)
