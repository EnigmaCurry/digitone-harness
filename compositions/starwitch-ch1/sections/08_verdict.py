"""verdict: 64 bars, 4:29 to 5:33. A pacing groove, VERDICT named, a collapse, one note left in the silence.

Two rows of the outline and a silence:

  4:29-5:10 (energy 4, contempt): the Queen paces behind Amelia; "throw her
            back, because she's too weak".
  5:10-5:30 (energy 5 to 2, cruelty then collapse): the tanks drained, the
            cackle, Amelia dragged away crying.
  5:30-5:33 the recording is silent. The music is the only thing left.

The band is the muted guitar of `whisper` (no drive, 8ths, CELL's accents),
but here IT WALKS: the single string follows the G round, a root a measure
(G G Ab G | G G Db G), and before each change of root the pickup already
plays the next one: a step taken. Pacing is the round going by. The Queen is
the dress (SWISH, arriving at 4:29, turning twice at 4:51) and the growl of
`whisper`: THRONE's lean, G2 Ab2 G2, out of time on the bass, twice, each
time with her Ab laid over the band's G.

The second time round, the round reaches its Db (bar 29) and is not allowed
to fall: five bars of the tritone, muted. Then a half bar of nothing, and
VERDICT, the two notes that have ended every round since 0:13: Db for two
bars, G for two, guitar and bass in octaves, driven, dry, alone. The G rings
and its drive is taken out; under it her heart starts again.

At 5:10 the `kneeling` groove comes back as it was when the walls closed (a
root a bar, G Ab G Ab) and is taken apart a layer at a time: snare and
accents, then the guitar, then the pulse. What is left is the squeezed
figure's outer notes, G3 and Ab4, and TEARS in a new key above them: E5, D5,
C#5. Under the C#5 the Ab4 is G#4, the fifth of C#: the squeezed ninth of
the Queen's hall is, for one second, a consonance of the ship's. Then the
C#5 alone.

A bar is one second and 8 steps; a measure is 2 bars. The grid starts at bar
1 (the second bar of `surge`'s last measure: the cue wins) and again at bar
34 (VERDICT, an even bar: the cue wins) and bar 42. By design:

  bars    guitar (track 3)               bass (track 2)                kick/rim (1)      signal (4)
  1-6     MUTED 8ths, G3 G3 Ab3,         one pluck a measure (G2,      kick on the       SWISH arriving,
          a root a measure               G2, Ab2), the state `surge`   measure, rim on   bars 1-3
  7-12    G3 G3 G3                       left it in                    its second bar
                                         LEAN 1: G2 at bar 7 step      line, every
                                         2.5, Ab2, G2 swelling in      measure to
                                         the voice's pause (4:39)      bar 32
  13-14   Db4 (the round's Db)           Db3, plucked
  15-20   G3 G3 G3                       LEAN 2: G2 at bar 15 step
                                         1.5 (VERDICT's fall, hers),
                                         Ab2, G2
  21-28   Ab3 G3 G3 G3                   plucks: Ab2 G2 G2 G2, now                       SWISH twice, bars
                                         on CELL's first and third                       23-26 (4:51)
  29-33   Db4, stuck; cut at bar 33      Db3; one pluck at bar 33      none in bar 33
          step 4
  34-37   VERDICT (5:02): Db3+Db4, then  Db2, then G1                  -
          G2+G3, two bars each, driven
  38-41   the G rings, the drive going   the G1 rings, fading          heartbeat, bars
          out; let go at bar 41 step 3                                 38 and 40
  42-49   (5:10) the `kneeling` groove,  CELL, an octave below         lub-dub, snare-
          16ths, fifths on CELL, a root                                dub, every bar
          a bar: G Ab G Ab
  50-53   8ths, no accents, no fifths:   G2 on CELL, bright (`LEFT`,   heartbeat once
          G Ab G G                       as at the end of `surge`)     a measure
  54-55   - (becomes the clean guitar)   the same, alone               one heartbeat
  56-61   clean: G3 at bars 56, 58, 60;  G2 held, bars 56 and 58;      -                 TEARS (5:25): E5 bar
          Ab4 at bars 57, 59, 61 step 2  shorter at bar 60                               57, D5 bar 59,
  62-64   - (5:30)                       -                             -                 C#5 bar 61, held
                                                                                         alone into `hull`

Three timescales:
  - between repetitions: the pickup that steps to the next root; the kick's
    and the rim's velocities each on a cycle of three measures; a note left
    out before the pickup where a half round ends (measures 4 and 12);
  - the phrase: the round (16 bars), the round again stopped at its Db; the
    two leans, of different lengths; two notes; four stages of the collapse
    of 8, 4, 2 and 6 bars;
  - the section: the chug's filter opening a little all the way to the Db
    and the notes between the accents pressing harder through the five
    stuck bars; after 5:02 everything is subtraction, and from bar 54 the
    reverb grows toward the size `hull` needs.

Voices: chug 1 to 2, bass 1 to 2, kick or rim 1, swish 1: 5. VERDICT: 2 + 2
(the Db's release under the G) + bass 2: 6. The groove 4 to 5. The end 4.

Silence. 5:30-5:33 is the recording's; the music does not stop with it: the
C#5 is what is left (energy 1). One silence is the music's own and is
chosen: bar 33 steps 5 to 7, three eighths of a second with nothing at all
before the Db of 5:02. The tracks need it to change state, and by design it
is the breath before a sentence is passed.

Departures from arrangement.md, chosen:
  - the leans are at bars 7-12 and 15-20 (the plan: 6-12, 15-21), so that
    the Queen's Ab is over the band's G both times and the bass can pluck
    the Db of bar 13 and the Ab of bar 21 itself;
  - the last picked note is the Ab4 of bar 61 step 2, UNDER the C#5, not in
    bar 60: the plan's point (the Ab is G#, the fifth of C#) is only heard
    if the two sound together;
  - under the ringing G of bars 38-41 there is a heartbeat (bars 38, 40);
  - bars 50-55: the bass goes up to G2 in the bright muted state of `surge`
    bars 23-31, so that "bass and heartbeat only" is a pitch in the middle
    register and not a thud.
"""
import common as c

M = c.MEASURE

# ---------------------------------------------------------------- track 3: the walking chug (bars 1-33)
# One root a measure; the round twice, the second time stuck on its Db.
ROUND = ("G3", "G3", "Ab3", "G3", "G3", "G3", "Db4", "G3")
WALK = ROUND + ROUND[:6] + ("Db4", "Db4")       # 16 measures, bars 1-32; bar 33 is half a seventeenth
FILTER_START = 87           # where `whisper` ended (MUTED has 90)
FILTER_OPEN = 91            # by the Db of bar 29
ACCENT = 104
SECOND_ACCENT = (104, 94, 99)   # `whisper`'s cycle of three on CELL's second hit, taken up at its third value's successor
BETWEEN = 74
CHUG_VOLUME = 114           # MUTED has 120. (Take 1, at 120: bars 1-33 measured -26.6 with the speech band at -28.7)
# The stuck measures (bars 29-30, 31-32, 33): Db4 is further into the speech
# band than G3 (take 1: -27.5 there against -29), so the accents are played
# down and the notes between them up: the pattern loses its shape.
STUCK_ACCENT = (98, 95, 92)
PRESS = (72, 75, 78)
FLINCH = (4, 12)            # measures that leave out the note on step 12
LAST_CHUG_STEP = 4          # of bar 33

# ---------------------------------------------------------------- track 1
KICK = "G1"
KICK_VELOCITY = (72, 66, 70)
RIM_VELOCITY = (58, 54, 60)
KIT_SOFT = c.KIT | dict(volume=100, drive=20)     # as `surge` left it
LUB, DUB, SNARE = 72, 56, 68                      # the groove of 5:10: `kneeling`'s heart
HEART_UNDER_G = (60, 40)                          # bars 38 and 40
HEART_LAST = (62, 42)                             # bar 54

# ---------------------------------------------------------------- track 2
# The plucked bass: `surge`'s LEFT (the muted bass, brighter, for octave 2).
LEFT = c.BASS_MUTED | dict(a_level=84, amp_decay=44, drive=35, volume=110)
PLUCK = 88
PLUCK_THIRD = 74            # CELL's third hit, from measure 12
# The Queen's lean: `whisper`'s growl.
REST_VOLUME, REST_DEPTH = 30, 58
GROWL = c.VERDICT_BASS | dict(volume=REST_VOLUME, a_level=REST_DEPTH, drive=55, amp_release=24)
# (bar, step) of the first G, the gaps to the Ab and to the last G, where the
# last G is let go, and each note's peak as (volume, a_level).
LEANS = (
    dict(at=(7, 2.5), gaps=(11, 13), off=(12, 3), peaks=((56, 84), (62, 90), (58, 86))),
    dict(at=(15, 1.5), gaps=(13, 17), off=(20, 2), peaks=((58, 86), (64, 92), (50, 78))),
)
LEAN_VELOCITY = 96

# ---------------------------------------------------------------- VERDICT (bars 34-41)
VERDICT_BAR = 34            # 5:02
# Track 3: `dragged`'s MARCH without its reverb: sustained, driven, an
# attack slow enough not to tick. Dry.
NAMED = c.STEADY | dict(amp_attack=14, amp_decay=127, amp_sustain=127, amp_release=16, a_level=86, drive=90,
                        filter_freq=68, volume=86, reverb_send=0, delay_send=0)
# Where the ringing G has got to by bar 41: the drive out, the filter open so
# that what is left stays in the middle register (`kneeling`'s hit did this).
# (Take 1: drive 10, FM depth 70, filter 108, volume 90 -> 70, the bass at 70
# -> 40: the two bars of Db -21.6, of G -20.7, and the ringing G LOUDER,
# -19.6, with its speech band falling to -32: the drive had been holding the
# low G down.)
CLEANED = dict(drive=30, a_level=78, filter_freq=100, volume=58)
NAMED_BASS = c.VERDICT_BASS | dict(volume=56, amp_release=24)
NAMED_BASS_FAR = 30
G_LOW, G_HIGH = 84, 108     # velocities of G2 and G3: the upper octave is the one heard
G_END = (41, 3)             # bar, step: guitar and bass let go

# ---------------------------------------------------------------- the collapse (bars 42-61)
GROOVE_BAR = 42             # 5:10
GROOVE = c.GROOVE | dict(filter_freq=72, delay_send=0)     # as `kneeling` ended
BASS_SCALE = 0.55
THIN_FILTER = 77            # by bar 54: the filter opens as the accents go, so the 8ths stay in the band
THIN_VELOCITY = 84
LEFT_SCALE = 0.84
CLEAN = c.CLEAN | dict(volume=76, reverb_send=84, delay_send=0)
TEARS_BAR = 57              # 5:25
TEARS_VOLUME = 62           # as `floor` and `whisper`
LAST_NOTE_FADE = 40         # the C#5's `volume` by the boundary
RING_INTO_HULL = 6          # steps
LAST_NOTE_PAN = 50          # FAR has 64
REVERB_DECAY = 112          # REVERB_VAST, reached at bar 60


def chug_measure(m):
    """Measure m (1 to 16) of the walking chug: 8ths on the measure's root,
    accents on CELL, and the pickup on the NEXT measure's root."""
    root = WALK[m - 1]
    nxt = WALK[m] if m < len(WALK) else root
    stuck = m >= 15
    between = PRESS[m - 15] if stuck else BETWEEN
    phrase = c.muted(root, accent_velocity=STUCK_ACCENT[m - 15] if stuck else ACCENT, velocity=between)
    second = STUCK_ACCENT[m - 15] if stuck else SECOND_ACCENT[m % len(SECOND_ACCENT)]
    out = []
    for st, p, ln, v in phrase:
        if st == 12 and m in FLINCH:
            continue
        if st == 6:
            v = second
        if st == 14:
            p = c.midi(nxt)             # the step taken
        out.append((st, p, ln, v))
    return out


def swish(sec, at, steps, pan, volume, reverb, velocity=90):
    """One SWISH: a note `steps` - 4 long, pan, level and reverb send each
    moving from the first value to the second. The start values go in two
    steps before the note."""
    sec.note(4, at, c.SWISH_NOTE, steps - 4, velocity)
    for name, (a, b) in (("pan", pan), ("volume", volume), ("reverb_send", reverb)):
        sec.curve(4, name, [(at - 2, a), (at, a), (at + steps, b)])


def compose(sec, s):
    bar = sec.bar
    hits = []                               # the whole section's kit, for c.drums

    # ================================================================ states
    # Track 3 is MUTED and silent since `surge` bar 24: only its filter.
    sec.set(3, "filter_freq", FILTER_START, at=-4)
    sec.set(3, "volume", CHUG_VOLUME, at=-4)
    # Track 2 played until step -0.5 in LEFT and plays on in it. Track 1 is
    # the soft kit on the kick's parameters. Track 4 is SWISH_STATE.

    # ================================================================ bar 1 (4:29): SWISH, arriving
    # Cue, on the step. `dragged`'s went from the centre away to the left
    # into the reverb; this one comes back the same way: from the left and
    # far to the centre, close and dry. It stops behind her.
    swish(sec, 0, 24, pan=(20, 64), volume=(50, 90), reverb=(110, 14))

    # ================================================================ bars 1-33: the round, walking
    for m in range(1, 17):
        sec.notes(3, chug_measure(m), at=(m - 1) * M)
    # Bar 33: half a seventeenth measure, and a cut after step 4.
    for st in range(0, LAST_CHUG_STEP + 1, 2):
        sec.note(3, bar(33) + st, "Db4", 0.7, STUCK_ACCENT[2] if st == 0 else PRESS[2])
    # The slow change: the filter opens a little all the way to the Db.
    sec.ramp(3, "filter_freq", to=FILTER_OPEN, start=0, end=bar(29))

    # Kick on each measure's first bar line, rim on its second. The pattern
    # does not change at the voice's pause (bar 11). None in bar 33.
    for m in range(1, 17):
        hits.append(((m - 1) * M, "k", KICK_VELOCITY[m % 3]))
        hits.append(((m - 1) * M + 8, "s", RIM_VELOCITY[m % 3]))

    # ---- the bass: plucks where the Queen is not leaning
    plucks = {1: "G2", 2: "G2", 3: "Ab2", 7: "Db3", 11: "Ab2", 12: "G2", 13: "G2", 14: "G2", 15: "Db3", 16: "Db3"}
    for m, p in plucks.items():
        sec.note(2, (m - 1) * M, p, 1.5, PLUCK)
        if m >= 12:
            sec.note(2, (m - 1) * M + 10, p, 1.5, PLUCK_THIRD)
    sec.note(2, bar(33), "Db3", 1.5, PLUCK)

    # ---- the Queen's lean, twice (track 2 as GROWL)
    for lean in LEANS:
        b, st = lean["at"]
        t0 = bar(b) + st
        t1 = t0 + lean["gaps"][0]
        t2 = t1 + lean["gaps"][1]
        off = bar(lean["off"][0]) + lean["off"][1]
        # The state goes in in the gap after the last pluck (at least 4
        # steps after it, 9 or more before the lean); LEFT comes back 2.5
        # steps after the last G is let go (release 24: about 1.5 steps).
        c.state(sec, 2, GROWL, at=t0 - 9.5)
        c.state(sec, 2, LEFT, at=off + 2.5)
        sec.note(2, t0, "G2", t1 - t0 - 1.5, LEAN_VELOCITY)
        sec.note(2, t1, "Ab2", t2 - t1 - 1.5, LEAN_VELOCITY)
        sec.note(2, t2, "G2", off - t2, LEAN_VELOCITY)
        for name, rest, k in (("volume", REST_VOLUME, 0), ("a_level", REST_DEPTH, 1)):
            p0, p1, p2 = (pk[k] for pk in lean["peaks"])
            sec.curve(2, name, [
                (t0, rest), (t0 + 0.45 * (t1 - t0), p0), (t1 - 1.5, rest),
                (t1, rest), (t1 + 0.45 * (t2 - t1), p1), (t2 - 1.5, rest),
                (t2, rest), (t2 + 0.4 * (off - t2), p2), (off, rest)])

    # ================================================================ bar 23 (4:51): SWISH, twice
    # Short and close, dry, side to side: she turns behind Amelia and turns
    # back. The second starts 15 steps after the first (its values go in
    # a step after the first's lines end).
    swish(sec, bar(23), 12, pan=(24, 104), volume=(84, 70), reverb=(10, 10), velocity=84)
    swish(sec, bar(24) + 7, 12, pan=(104, 24), volume=(80, 64), reverb=(10, 10), velocity=80)
    # Track 4 is silent by about bar 27: FAR, for TEARS at bar 57.
    c.state(sec, 4, c.FAR | dict(volume=TEARS_VOLUME), at=bar(30))

    # ================================================================ bar 34 (5:02): VERDICT
    # Three steps of nothing (bar 33 steps 5-7), in which both tracks
    # change state. Then Db, two bars; G, two bars; guitar and bass in
    # octaves, driven, dry. Nothing else sounds.
    V = bar(VERDICT_BAR)
    g_end = bar(G_END[0]) + G_END[1]
    c.state(sec, 3, NAMED, at=bar(33) + 6)
    c.state(sec, 2, NAMED_BASS, at=bar(33) + 4)
    sec.note(3, V, ["Db3", "Db4"], 15, 106)
    sec.note(3, V + 16, "G2", g_end - (V + 16), G_LOW)
    sec.note(3, V + 16, "G3", g_end - (V + 16), G_HIGH)
    sec.note(2, V, "Db2", 15, 108)
    sec.note(2, V + 16, "G1", g_end - (V + 16), 108)
    # Bars 38-41: the G rings and its drive goes out.
    for name, value in CLEANED.items():
        sec.ramp(3, name, to=value, start=bar(38), end=bar(41))
    sec.ramp(2, "volume", to=NAMED_BASS_FAR, start=bar(38), end=bar(41))
    # Under it her heart, twice: the pulse the groove of 5:10 will have.
    for b in (38, 40):
        hits += [(bar(b), "k", HEART_UNDER_G[0]), (bar(b) + 3, "k", HEART_UNDER_G[1])]

    # ================================================================ bar 42 (5:10): the groove, and its collapse
    G0 = bar(GROOVE_BAR)
    c.state(sec, 3, GROOVE, at=G0 - 2)
    c.state(sec, 2, c.BASS_MUTED, at=G0 - 1.75)

    # ---- bars 42-49: the `kneeling` groove with the walls closed: a root a bar
    for m in range(4):
        at = G0 + m * M
        last = m == 3
        guitar = []
        for root, lo in (("G2", 0), ("Ab2", 8)):
            one = c.muted(root, sixteenths=True, fifths=True, accent_velocity=100, velocity=78, length=2)
            guitar += [n for n in one if lo <= n[0] < lo + 8]
        if last:                             # no pickup: step 14 is a plain chug
            guitar = [n for n in guitar if n[0] != 14] + [(14, c.midi("Ab2"), 0.7, 78)]
        guitar = [(st, p, ln, v - 10 if st == 8 else v) for st, p, ln, v in guitar]
        sec.notes(3, sorted(guitar), at=at)
        bass = c.scale(c.cell(["G1", "G1", "Ab1", "Ab1"]), velocity=BASS_SCALE)
        if last:                             # the bass stops after CELL's third hit: it changes state
            bass = [n for n in bass if n[0] != 14]
        sec.notes(2, bass, at=at)
        hits += [(at, "k", LUB), (at + 3, "k", DUB), (at + 8, "s", SNARE), (at + 11, "k", DUB)]

    # ---- bars 50-53: snare and accents gone; 8ths; the heart once a measure
    T0 = bar(50)
    for b, root in enumerate(("G2", "Ab2", "G2", "G2")):
        for st in range(0, 8, 2):
            if b == 3 and st > 4:
                continue                     # the guitar's last chug: bar 53 step 4
            sec.note(3, T0 + b * 8 + st, root, 0.7, THIN_VELOCITY - (6 if st else 0))
    sec.ramp(3, "filter_freq", to=THIN_FILTER, start=bar(49), end=bar(53))
    c.state(sec, 2, LEFT, at=T0 - 3.5)
    sec.notes(2, c.scale(c.cell(["G2", "G2", "Ab2", "Ab2"]), velocity=LEFT_SCALE), at=T0)
    sec.notes(2, c.scale(c.cell("G2"), velocity=LEFT_SCALE), at=T0 + M)
    for b in (50, 52):
        hits += [(bar(b), "k", LUB - 4), (bar(b) + 3, "k", DUB - 6)]

    # ---- bars 54-55: the bass and one heartbeat
    # Bar 54: CELL's first two hits, with the last lub-dub. Bar 55: the
    # kick is gone and the bass plays the heart's own rhythm (steps 0 and
    # 3) on G2: the pulse handed to a pitch before it stops. (Take 1 had
    # one pluck in bar 55: -32.4, speech band -35.6.)
    for st, v in ((0, 100), (6, 88)):
        sec.note(2, bar(54) + st, "G2", 1.5, v)
    for st, v in ((0, 96), (3, 76)):
        sec.note(2, bar(55) + st, "G2", 1.5, v)
    hits += [(bar(54), "k", HEART_LAST[0]), (bar(54) + 3, "k", HEART_LAST[1])]
    c.state(sec, 3, CLEAN, at=bar(54))
    c.state(sec, 2, c.LINE, at=bar(55) + 6)

    # ---- bars 56-61: the figure's outer notes, and TEARS in C#
    for b in (56, 58, 60):
        sec.note(3, bar(b), "G3", 5, 90 if b < 60 else 80)
        sec.note(3, bar(b + 1) + 2, "Ab4", 5, 84 if b < 60 else 78)      # the last is G#4 under the C#5
        sec.note(2, bar(b), "G2", 14 if b < 60 else 6, 90 if b < 60 else 80)
    # TEARS (5:25): E5 at bar 57, D5 at bar 59, C#5 at bar 61. The C#5 is
    # held through the recording's silence and a little way into `hull`.
    e5, d5, cs5 = c.tears("C#5")
    sec.note(4, bar(TEARS_BAR) + e5[0], e5[1], e5[2], e5[3])
    sec.note(4, bar(TEARS_BAR) + d5[0], d5[1], d5[2], d5[3])
    sec.note(4, bar(TEARS_BAR) + cs5[0], cs5[1], sec.steps - bar(61) + RING_INTO_HULL, cs5[3])

    # ================================================================ bars 62-64 (5:30): the C#5 alone
    # Everything else is gone on the step of 5:30 (the Ab4 ends at bar 61
    # step 7). The note fades a little; the room has been growing since bar
    # 54 toward `hull`'s. Both lines end before or on the boundary.
    sec.ramp(4, "volume", to=LAST_NOTE_FADE, start=bar(62), end=sec.steps)
    # Take 1: the C#5 alone measured 5 dB heavier on the right (the reverb's
    # own pattern at that pitch; E5 and D5 were within 1.3 dB of centre).
    sec.set(4, "pan", LAST_NOTE_PAN, at=bar(60) + 7)
    sec.ramp("fx", "reverb_decay", to=REVERB_DECAY, start=bar(54), end=bar(60))

    c.drums(sec, hits, kick=KICK)
