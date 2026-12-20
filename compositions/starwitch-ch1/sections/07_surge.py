"""surge: 31 bars, 3:58 to 4:29. Iris: a riff stands up in time, opens, and is cut off by the wall.

One row of the outline (energy 7, "last flare of resistance"): Iris is sent
for interrogation and is defiant until "another grunt and magic surge" cuts
her off. The band plays for her. After a march that was not CELL and not
the band's, the riff's rhythm comes back on the step of 3:58, muted, with
no drums; a kit joins in half-time; the mute comes off; at bar 13 the riff
is open, in full time, and its second hit is Ab: G, Ab, G on CELL, which is
THRONE's lean (the Queen's own notes) played in time and thrown back. It is
open for eight bars. Half a step before bar 21 the Queen answers with the
last two notes of her riff, Db sliding into G, wet, on a step the band does
not have, and the riff and the kit do not come back. Under her dying chord
what is left is the bass, on CELL, on G, small and dry and in time.

A bar is one second and 8 steps; a measure is 2 bars. This section starts
its own measure grid at bar 1 (`dragged`'s grid was a bar out of step, and
nothing had struck it since its bar 43). By design:

  bars    guitar (track 3)                   bass (track 2)        kit (track 1)
  1-4     muted 16ths on G2, accents in      G1 on CELL, muted     -
          fifths on CELL (the `kneeling`
          groove, without its heartbeat)
  5-8     the same; the mute starts to       the same              half-time: kick on the
          come off (nearly half the way)                          measure, snare on its
  9-12    the same notes (4:06, a pause in   the mute comes off    second bar line
          the voice: nothing new); the       with the guitar's
          mute comes off the rest of the way
  13-20   OPEN: fifths held on CELL, G Ab G, open: G1 Ab1 G1       full time: kick on every
          chugs on G2 between; bar 17 has    and the pickup        bar line, snare on step 4
          the octave on its first hit
  20      stops after CELL's third hit       the same              the last snare, step 4
          (step 4.5 of the bar)
  21      THE CUT (placed, 4:18), half a step early: Db3+Ab3       one kick with the Db
          sliding down, then G2+D3 held, wet; the bass Db2
          sliding into G1
  21-24   the G dies: level and filter       G1 held to bar 22     -
          down, let go at bar 24 step 4      step 4
  23-24   (still dying)                      G2 on CELL, muted,    -
  25-30   -                                  bright; three more    soft kick on each measure;
                                             measures              a rim at bar 30
  31      -                                  half a measure        soft kick

The bass comes back at bar 23 and not at bar 25 as the plan had it: the band
surfaces UNDER the Queen's chord instead of waiting for it to finish, so
there is no bar in which only a tail sounds.

Three timescales:
  - between repetitions: the chug on the snare's bar line gives way to it;
    a pickup left out (bars 4 and 28); the measure before the opening is
    struck harder; the octave on the first hit of bar 17;
  - the phrase: 4 bars with no drums, 8 in half-time, 8 open in full time,
    then the cut, and 9 bars of the bass (4.5 measures);
  - the section: the mute coming off from bar 5 to bar 13 (decay, sustain,
    FM depth, drive and filter along two lines, the second steeper), the
    kit's velocities rising with it; after the cut the chord's level and
    filter falling for three bars; then nothing moves.

Voices: fifths 2 (3 with the octave, and one more where a hit's release
meets the next chug), bass 1, kit 1: at most 6. At the cut: 2 + 2 (the Db's
release under the G) + bass 2 + kick 1 = 7 for a moment.

Silence: none is marked in this stretch and there is none. The three steps
before the cut (bar 20 steps 5 to 7.5) are empty on tracks 2 and 3 because
their states and the Queen's entry need them; the snare's tail is in them.

Anticipation, chosen: the cut is at bar 21 step -0.5, a sixteenth of a
second before 4:18, where the outline gives no time for the surge inside
the row. It is early so that it lands where the band has no step: THRONE
has no metre (concept.md).
"""
import common as c

M = c.MEASURE

# ---------------------------------------------------------------- track 3: from the mute to the open riff
# Starts as the groove of `kneeling` (GROOVE, filter 68 to 72 there) and
# ends as RIFF. Only the keys that differ are moved.
SHUT = c.GROOVE                             # filter 70. (Take 1 began at 67 and opened to 69: the row's speech
                                            # band measured -28.7, under the march's -28.0 before it.)
OPEN = c.RIFF                               # the whole state: the plan's "short of its full filter" cost the speech band
PART = 0.45                                 # how far the mute is off by bar 9 (take 1: 0.3)
ACCENT, PLAIN = 100, 78                     # the muted measures, as `kneeling` played them
HIT, CHUG_V = 108, 76                       # the open measures (common.riff has 112 and 78)
HIT_LENGTH = 2.9                            # take 1 had 2.5. Just short of 3: the chug on the next step is the same G2
OCTAVE_HIT = 98                             # the three-note hit of bar 17 (at 108 that bar peaked at -5.1)
LEAN = ("G2", "Ab2", "G2")                  # CELL's three hits when the riff is open: THRONE's lean, in time

# ---------------------------------------------------------------- track 2
BASS_SCALE = (0.7, 0.7, 0.72, 0.76, 0.8, 0.84)      # the muted bass, measure by measure (bars 1-12)
BASS_OPEN_VELOCITY = (100, 92, 96, 80)              # bars 13-20, on CELL
# What is left after the cut: the muted bass an octave up (G2) and with more
# FM depth, so that it is heard as pitch on small speakers.
LEFT = c.BASS_MUTED | dict(a_level=84, amp_decay=44, drive=35, volume=110)     # at 92, bars 25-31 measured -30 to -31
LEFT_FROM = 23                              # bar: under the dying chord
LEFT_VELOCITY = (0.8, 1.0, 0.96, 1.0, 0.94)  # per measure: it surfaces, then holds

# ---------------------------------------------------------------- track 1
KICK = "G1"                                 # as in `kneeling` and `flood`
HALF = [(94, 90), (96, 92), (98, 96), (102, 100)]   # (kick, snare) for the four half-time measures
FULL_KICK, FULL_KICK_2, FULL_SNARE, FULL_SNARE_2 = 106, 98, 104, 100
CUT_KICK = 112
KIT_SOFT = c.KIT | dict(volume=100, drive=20)       # `kneeling`'s soft kit
SOFT_KICK, RIM = 72, 58
RIM_BAR = 30                                # one rim, on the second bar line of the last whole measure: `verdict` has it every measure

# ---------------------------------------------------------------- the cut
CUT_BAR = 21                                # 4:18 (placed)
EARLY = 0.5                                 # steps before the bar line
DB_LENGTH, G_AFTER = 3.4, 3.5               # THRONE's own: Db 3.4 steps, the G 3.5 after its start
# WALL as `flood` played it (filter 66, release 36), with the reverb send
# up for this one chord and a little delay: her answer is the only wet thing
# in the section.
CUT = c.WALL | dict(amp_release=36, filter_freq=66, volume=94, reverb_send=100)
CUT_DELAY = 30
CHORD_END = (24, 4)                         # bar, step: the G is let go
DYING = dict(filter_freq=56, volume=72)     # where the held G has got to by then (at 50 and 62, bar 24 measured -32)
BASS_G_END = (22, 4)                        # the bass's G1 is let go here, and comes back muted at bar 23
STOP = 12                                   # step of the last riff measure after which tracks 2 and 3 are silent


def muted_measure(accent=ACCENT, plain=PLAIN, pickup=True):
    """One measure of the muted riff: 16ths on G2, accents in fifths on CELL.
    The chug on step 8 (the snare's bar line) gives way a little."""
    out = c.muted("G2", sixteenths=True, fifths=True, accent_velocity=accent, velocity=plain, length=2)
    if not pickup:                          # step 14 stays, as a plain chug on the root alone
        out = [n for n in out if n[0] != 14] + [(14, c.midi("G2"), 0.7, plain)]
    return sorted((st, p, ln, v - 10 if st == 8 else v) for st, p, ln, v in out)


def open_measure(octave=False, stop=None):
    """One measure of the open riff: fifths held on CELL's three hits (G, Ab,
    G), muted 16ths on G2 in the gaps, the pickup leaning in. With `stop`,
    nothing starts at or after that step."""
    g = c.midi("G2")
    out, taken = [], set()
    for i, st in enumerate(c.CELL[:3]):
        r = c.midi(LEAN[i])
        chord = [r, r + 7, r + 12] if (octave and i == 0) else [r, r + 7]
        ln = HIT_LENGTH if stop is None else min(HIT_LENGTH, stop - st)
        out.append((st, chord, ln, OCTAVE_HIT if len(chord) == 3 else HIT if i != 1 else HIT - 4))
        taken |= {st, st + 1, st + 2}
    for st in range(16):
        if st not in taken:
            v = CHUG_V + (10 if st == 14 else 0) - (8 if st in (4, 8, 12) else 0)     # under kick and snare, softer
            out.append((st, g, 0.6, v))
    if stop is not None:
        out = [n for n in out if n[0] < stop]
    return sorted(out, key=lambda n: n[0])


def bass_muted(m):
    """Measure m (0 to 5) of the bass under the muted riff: G1 on CELL."""
    cell = c.scale(c.cell("G1"), velocity=BASS_SCALE[m])
    return [n for n in cell if not (m == 1 and n[0] == 14)]          # no pickup at the end of bar 4, with the guitar


def bass_open(stop=None):
    """The bass doubling the open riff: G1 Ab1 G1 and the pickup."""
    notes = [(st, p, 2.5 if i < 3 else 1.5, BASS_OPEN_VELOCITY[i])
             for i, (st, p) in enumerate(zip(c.CELL, ("G1", "Ab1", "G1", "G1")))]
    if stop is not None:
        notes = [(st, p, min(ln, stop - st), v) for st, p, ln, v in notes if st < stop]
    return notes


def move(sec, track, frm, to, start, end):
    """Ramp the keys in which state `to` differs from `frm`."""
    for k, v in to.items():
        if frm[k] != v:
            sec.ramp(track, k, to=v, start=start, end=end)


def compose(sec, s):
    bar = sec.bar
    X = bar(CUT_BAR) - EARLY                 # 159.5: the Queen's entry
    hits = []                                # the whole section's kit, given to c.drums once

    # ================================================================ states
    # `dragged` let tracks 2 and 3 go at its bar 45 step 4 (silent from
    # about local step -2.5). Track 3 is in MARCH with reverb send 104 and
    # `volume` 70: every key is set. Track 1 is already KIT on the kick's
    # parameters; track 4 stays SWISH_STATE, silent, for `verdict`.
    c.state(sec, 3, SHUT | dict(delay_send=0), at=-2)
    c.state(sec, 2, c.BASS_MUTED, at=-1.75)

    # ================================================================ bars 1-4 (3:58): the riff, muted, no drums
    # Cue, on the step. The band takes the grid back: CELL, dry, close.
    sec.notes(3, muted_measure(), at=0)
    sec.notes(3, muted_measure(pickup=False), at=M)                  # a breath before the kit
    # ================================================================ bars 5-12: half-time, the mute coming off
    sec.notes(3, muted_measure(), at=2 * M)
    sec.notes(3, muted_measure(), at=3 * M)
    sec.notes(3, muted_measure(), at=4 * M)                          # bars 9-10 (4:06, a pause in the voice): nothing new
    sec.notes(3, muted_measure(accent=108, plain=82), at=5 * M)      # harder, into the opening
    for m in range(6):
        sec.notes(2, bass_muted(m), at=m * M)
    for i, (k, sn) in enumerate(HALF):
        hits += [((2 + i) * M, "k", k), ((2 + i) * M + 8, "s", sn)]

    # The mute comes off: nearly half the way by bar 9, all of it by bar 13.
    part = c.between(SHUT, OPEN, PART)
    move(sec, 3, SHUT, part, bar(5), bar(9))
    move(sec, 3, part, OPEN, bar(9), bar(13))
    move(sec, 2, c.BASS_MUTED, c.BASS_OPEN, bar(9), bar(13))

    # ================================================================ bars 13-20: open, full time, G Ab G
    # Iris throws the Queen's notes back in time. Four measures; the third
    # starts with the octave on top; the fourth stops after CELL's third
    # hit (bar 20 step 4), its pickup never played.
    for i in range(4):
        at = (6 + i) * M
        last = i == 3
        sec.notes(3, open_measure(octave=(i == 2), stop=STOP if last else None), at=at)
        sec.notes(2, bass_open(stop=STOP if last else None), at=at)
        hits += [(at, "k", FULL_KICK), (at + 4, "s", FULL_SNARE), (at + 8, "k", FULL_KICK_2), (at + 12, "s", FULL_SNARE_2)]

    # ================================================================ bar 21 (4:18, placed): the cut
    # THRONE's last two notes, Db sliding into G, half a step before the
    # downbeat the riff was about to reach, with one kick. The wall's state
    # goes in 1.75 steps before it, in the gap the riff leaves (its last
    # hit ends at bar 20 step 4, release under a step).
    c.state(sec, 3, CUT | dict(delay_send=CUT_DELAY), at=X - 1.75)
    db = c.midi("Db3")
    g = c.midi("G2")
    sec.note(3, X, [db, db + 7], DB_LENGTH, 118)
    chord_end = bar(CHORD_END[0]) + CHORD_END[1]
    sec.note(3, X + G_AFTER, [g, g + 7], chord_end - (X + G_AFTER), 110)
    sec.note(2, X, "Db2", DB_LENGTH, 112)
    bass_g_end = bar(BASS_G_END[0]) + BASS_G_END[1]
    sec.note(2, X + G_AFTER, "G1", bass_g_end - (X + G_AFTER), 108)
    for track in (2, 3):                     # the slide: a tone down through the Db's second half, let go as the G starts
        sec.bend(track, [(X + 1.5, 0), (X + DB_LENGTH, -1), (X + G_AFTER, 0)])
    hits.append((X, "k", CUT_KICK))

    # Bars 21-24: the G dies. Level and filter fall under the held chord;
    # its reverb and its echoes (one every bar and a half) are what is left
    # of her in the room.
    for name, value in DYING.items():
        sec.ramp(3, name, to=value, start=bar(21) + 4, end=chord_end)
    # Track 3 is silent from about bar 24 step 7: the muted guitar's state
    # for `verdict`, two bars later (the tail is in the effects by then).
    c.state(sec, 3, c.MUTED | dict(delay_send=0), at=bar(27))

    # ================================================================ bars 23-31: what is left is hers
    # The bass alone, on CELL, G2, muted and bright, dry: it comes back
    # under the dying chord. Its state goes in two steps after the G1 is let
    # go (release 14: about a step) and two before its first note.
    c.state(sec, 2, LEFT, at=bass_g_end + 2)
    measures = 5                             # bars 23-24, 25-26, 27-28, 29-30, and bar 31 alone
    for i in range(measures):
        at = bar(LEFT_FROM) + i * M
        cell = c.scale(c.cell("G2"), velocity=LEFT_VELOCITY[i])
        if i == 2:
            cell = [n for n in cell if n[0] != 14]                   # bars 27-28: no pickup
        if i == measures - 1:
            cell = [n for n in cell if n[0] < 8]                     # bar 31: half a measure; `verdict` starts its own grid
        sec.notes(2, cell, at=at)
        if i >= 1:                           # a soft kick on each measure from bar 25
            hits.append((at, "k", SOFT_KICK))
    hits.append((bar(RIM_BAR), "s", RIM))
    # The kit goes soft once the cut's kick has rung out.
    sec.set(1, "volume", KIT_SOFT["volume"], at=bar(22) + 4)
    sec.set(1, "drive", KIT_SOFT["drive"], at=bar(22) + 4)

    c.drums(sec, hits, kick=KICK)
