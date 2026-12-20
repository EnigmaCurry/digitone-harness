"""whisper: 40 bars, 2:33 to 3:13. A held-breath chug on one note; the Queen's lean, close, in the bass.

Two things at once, one in time and one not.

In time, the band, frozen: track 3 is the muted guitar with no drive
(`MUTED`), 8th notes on one string, G3, with CELL's accents, every measure,
and it never changes pitch. Track 1 is a soft kick on each measure's first
bar line and the rim (the kit's snare, soft) on its second. In bars 9-12
kick and rim stop and the chug is alone, its notes between the accents
played softer: she holds her breath.

Not in time, the Queen: track 2 is a driven bass at whisper level with no
reverb (`GROWL`, from `VERDICT_BASS`), playing THRONE's lean, G2 Ab2 G2,
three times. Every entry is on a half step, the spacings are 11, 13 and 17
steps in a different order each time, and each note swells in and out
(level and FM depth together, by automation). The last G of a statement
does not end: it sinks to a quiet hold under the chug until just before the
next statement.

At 3:00 (bar 28) TEARS comes exactly as at 2:28: Bb5, Ab5, G5 on track 4.
Nothing has changed for her. The third statement of the lean is laid across
it.

A bar is one second and 8 steps; a measure is 2 bars. The grid starts at
bar 1 (the second bar of `floor`'s last measure: the cue wins, and the kick
comes one bar after the last heartbeat). By design:

  bars    chug (track 3)                 kick / rim       the Queen (track 2)                tears
  1       G3, 8ths, CELL                 kick, rim        -                                  (floor's G5 dies)
  2-8     the same                       every measure    LEAN 1: G2 at bar 2 step 2.5,
                                                          11 steps, Ab2 13, G2 swells 17
  9-12    alone, the notes between       none             ... and is held, quiet
          the accents softer
  13-20   as before, a shade firmer;     back, firmer     LEAN 2 ("Have you no fight,
          bar 20: one note left out                       child?", placed): G2 at bar 13
                                                          step 1.5, 13 steps, Ab2 17 (the
                                                          longest and closest), G2 swells 11
  21-27   the same                       every measure    held, quiet
  28-33   the same (it is below the      every measure    held; LEAN 3 from bar 31 step     Bb5 bar 28 (3:00)
          tears and does not thin)                        3.5: G2 17 steps, Ab2 11,          Ab5 bar 30
  34-39   the same, the filter closing   every measure    G2, sinking                        G5 bar 32
          a little; bar 36: a note out
  40      three notes, falling, to       rim              let go at step 4
          step 4

Three timescales:
  - between repetitions: the second accent's velocity goes round a cycle of
    three measures against everything else's two and four; two measures
    (10 and 18) leave out the note before the pickup; the kick's velocity
    goes round its own three;
  - the phrase: the three statements of the lean and the holds between
    them, none the same length; the four bars without kick and rim;
  - the section: the chug's filter opens a little toward the question
    (85 to 91 by bar 20) and closes a little as she leaves (to 87 by bar
    40). The lean is nearest the second time and furthest the third.

Voices: chug 1 to 2, kick or rim 1, bass 1 to 2 (its release), tears 1 to 2: 6.

Departures from arrangement.md, chosen:
  - the bass does not sound in bar 1: the first second is the chug, the
    kick and the last tear dying; the Queen's first note is the lean;
  - the chug runs to bar 40 step 4 (three falling notes), not to step 0:
    a bar with one muted note and a rim under the voice would be a hole.
    Track 3 is silent from about step 5 for `dragged` to set `clean`;
  - the states for `dragged` (track 3 `clean`, track 4 `swish`) are not set
    here; both tracks are left silent and `dragged` sets them at its -2.
"""
import common as c

# ---------------------------------------------------------------- track 3: the frozen chug
PITCH = "G3"                # the single string; the note the guitar ended `floor` on
FILTER_START = 85           # MUTED has 90: measured there with kick, rim and bass at -28.9 in the speech band
FILTER_OPEN = 91            # by bar 20, the end of the question
FILTER_END = 87             # by bar 40, as she leaves
CHUG = c.MUTED | dict(filter_freq=FILTER_START, delay_send=0)
ACCENT = 104
SECOND_ACCENT = (104, 94, 99)      # a cycle of three measures on CELL's second hit (step 6)
BETWEEN = 74                # the notes between the accents ...
BETWEEN_HELD = 60           # ... in bars 9-12, the held breath
BETWEEN_FIRM = 78           # ... under the second statement
FLINCH = (10, 18)           # measures that leave out the note on step 12, before the pickup

# ---------------------------------------------------------------- track 1: kick and rim
# Track 1 is already the kit played soft, with `floor`'s `a_level` 70 (a
# knock at the front of the kick). Kept.
KICK = "G1"
KICK_VELOCITY = (84, 78, 82)
RIM_VELOCITY = (58, 54, 60)     # `kneeling`'s snare was 62 to 70: this is its rim
BREATH = (5, 6)             # measures (bars 9-12) with no kick and no rim

# ---------------------------------------------------------------- track 2: the Queen's lean
# VERDICT_BASS at whisper level: quiet, no reverb, a shorter release so the
# hold can stop before an entry. `volume` and `a_level` are automated per
# note (the swell); these are the values at rest.
REST_VOLUME = 30            # where a note begins and ends
HOLD_VOLUME = 36            # the quiet G2 between statements
REST_DEPTH = 58             # FM depth at rest (VERDICT_BASS has 62)
GROWL = c.VERDICT_BASS | dict(volume=REST_VOLUME, a_level=REST_DEPTH, drive=55, amp_release=24,
                              reverb_send=0, delay_send=0)
# (bar, step) of the first G, the spacings to the Ab and to the last G, how
# long the last G swells before it sinks to the hold, and the peak of each
# note's swell as (volume, a_level).
LEANS = (
    dict(at=(2, 2.5), gaps=(11, 13), last=17, peaks=((56, 84), (60, 88), (54, 82))),
    dict(at=(13, 1.5), gaps=(13, 17), last=11, peaks=((60, 88), (66, 94), (58, 84))),
    dict(at=(31, 3.5), gaps=(17, 11), last=13, peaks=((54, 82), (56, 86), (46, 72))),
)
LEAN_VELOCITY = 96
GAP_BEFORE_ENTRY = 2.5      # the hold stops this many steps before the next statement

# ---------------------------------------------------------------- track 4: TEARS, as at 2:28
TEARS_BAR = 28              # 3:00


def chug_measure(m):
    """Measure m (1 to 19) of the chug: 8ths on G3, accents on CELL."""
    between = BETWEEN_HELD if m in BREATH else BETWEEN_FIRM if 7 <= m <= 10 else BETWEEN
    phrase = c.muted(PITCH, accent_velocity=ACCENT, velocity=between)
    second = SECOND_ACCENT[(m - 1) % len(SECOND_ACCENT)]
    phrase = [(st, p, ln, second if st == 6 else v) for st, p, ln, v in phrase]
    if m in FLINCH:
        phrase = [n for n in phrase if n[0] != 12]
    return phrase


def compose(sec, s):
    bar = sec.bar
    M = c.MEASURE
    END = sec.steps

    # ================================================================ states
    # Track 3 is silent from local step -3.5: the muted guitar at -2.
    c.state(sec, 3, CHUG, at=-2)
    # Track 2 is silent from -2.5: the growl at -1.75. Its first note is at
    # bar 2 step 2.5.
    c.state(sec, 2, GROWL, at=-1.75)
    # Track 1: nothing to set for the kick. Track 4: `floor`'s G5 rings to
    # about bar 2 step 3; the state (FAR at `volume` 62) is what TEARS needs.

    # ================================================================ track 3: the chug
    for m in range(1, 20):
        sec.notes(3, chug_measure(m), at=(m - 1) * M)
    # Measure 20: its first bar whole, then three more notes as written
    # and a cut after bar 40 step 4. Silent from about step 5 for `dragged`.
    last = [n for n in chug_measure(20) if n[0] < 8]
    sec.notes(3, last, at=19 * M)
    for st, v in ((0, BETWEEN), (2, 98), (4, BETWEEN)):      # step 2 is CELL's third hit: the accent, then cut
        sec.note(3, bar(40) + st, PITCH, 0.7, v)

    # The slow change: the mute's filter opens a little toward the question
    # and closes a little as she leaves.
    sec.ramp(3, "filter_freq", to=FILTER_OPEN, start=0, end=bar(21))
    sec.ramp(3, "filter_freq", to=FILTER_END, start=bar(33), end=bar(40))

    # ================================================================ track 1: kick and rim
    # Kick on each measure's first bar line, rim on its second (step 8, the
    # bar line CELL leaves empty). None in measures 5 and 6.
    hits = []
    n = 0
    for m in range(1, 21):
        if m in BREATH:
            continue
        firm = 4 if 7 <= m <= 10 else 0
        hits.append(((m - 1) * M, "k", KICK_VELOCITY[n % 3] + firm))
        hits.append(((m - 1) * M + 8, "s", RIM_VELOCITY[n % 3] + (0 if m < 20 else -6)))
        n += 1
    # The first kick needs no switch (the track is on the kick's
    # parameters), and `drums` would set them on the note's own step.
    sec.note(1, 0, KICK, 1.0, hits[0][2])
    c.drums(sec, hits[1:], kick=KICK)

    # ================================================================ track 2: the lean, three times
    volume, depth = [], []
    for i, lean in enumerate(LEANS):
        b, st = lean["at"]
        t0 = bar(b) + st
        t1 = t0 + lean["gaps"][0]
        t2 = t1 + lean["gaps"][1]
        nxt = LEANS[i + 1]["at"] if i + 1 < len(LEANS) else None
        t3 = (bar(nxt[0]) + nxt[1] - GAP_BEFORE_ENTRY) if nxt else bar(40) + 4
        # G2 and Ab2: each ends 1.5 steps before the next entry.
        sec.note(2, t0, "G2", t1 - t0 - 1.5, LEAN_VELOCITY)
        sec.note(2, t1, "Ab2", t2 - t1 - 1.5, LEAN_VELOCITY)
        # The last G2 swells, sinks to the hold and stays.
        sec.note(2, t2, "G2", t3 - t2, LEAN_VELOCITY)
        (v0, d0), (v1, d1), (v2, d2) = lean["peaks"]
        sink = t2 + lean["last"]
        for pts, rest, hold, peaks in ((volume, REST_VOLUME, HOLD_VOLUME, (v0, v1, v2)),
                                       (depth, REST_DEPTH, REST_DEPTH, (d0, d1, d2))):
            pts += [(t0, rest), (t0 + 0.45 * (t1 - t0), peaks[0]), (t1 - 1.5, rest),
                    (t1, rest), (t1 + 0.45 * (t2 - t1), peaks[1]), (t2 - 1.5, rest),
                    (t2, rest), (t2 + 0.4 * lean["last"], peaks[2])]
            if nxt:
                pts += [(sink, hold), (t3, hold), (t3 + 1.5, rest)]
            else:
                # The third statement: the Queen straightens up. The G sinks
                # past the hold to nothing by bar 40 step 4.
                pts += [(sink, hold), (bar(38), hold), (t3, 14 if rest == REST_VOLUME else rest)]
    sec.curve(2, "volume", volume)
    sec.curve(2, "a_level", depth)

    # ================================================================ track 4: TEARS (3:00)
    # Bb5 at bar 28, Ab5 at bar 30, G5 at bar 32, as in `floor`. The G5
    # ends at bar 33 step 6; with its release and reverb the track is
    # silent by about bar 36, for `dragged`'s SWISH.
    sec.notes(4, c.tears("G5"), at=bar(TEARS_BAR))
