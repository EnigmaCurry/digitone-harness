"""dragged: 45 bars, 3:13 to 3:58. SWISH and one guitar; then a march of driven fifths that walks away.

Two rows of the outline, and two different things.

Bars 1-10 (3:13-3:23, energy 2): the Queen's dress swishes away, and the
band drops to ONE GUITAR. On the step of 3:13 track 4 plays SWISH (noise
above the speech band, from the centre away to the left and into the
reverb) and bass, kick and rim are gone: `whisper` stopped them 3/8 of a
second earlier. Track 3 is the clean guitar of `credits` and `floor`, the
squeezed figure (G3 D4 Ab4), but with more reverb than it has had: the room
is suddenly empty. It grows back a note at a time over five measures and is
cut short by the feet.

Bars 11-45 (3:23-3:58, energy 6, fading): Marta is judged and dragged off
"as armoured feet clank". A MARCH: the only time the grid is in the hands of
the Queen's servants, and so it is not CELL but plain quarters. Track 1 is
`CLANK` on every bar line (one foot), from bar 15 also on step 4 (two
feet). Track 3 is sustained driven fifths (`MARCH`, between `CHUG` and
`WALL`: the mute off, a slow enough attack not to tick), restruck every bar,
one chord a phrase: G, F, Eb, D, the floor sinking as she is taken. Track 2
(`BASS_OPEN`) has the same roots an octave down, walking in quarters once
the second foot is there. The descent is played twice: bars 11-26 at the
ladder's 6, bars 27-42 RECEDING (level down, reverb up, filter closing,
fewer and fewer strikes, by automation and by leaving notes out). Bars
43-45: G, held, far; the last clank is at bar 43.

A bar is one second and 8 steps; a measure is 2 bars; a phrase 4 bars. This
section's bar 1 continues `whisper`'s measure grid (forty bars were twenty
measures), so the figure's hits fall where the chug's accents fell. The
march starts on bar 11, the first bar of measure 6. By design:

  bars    guitar (track 3)                    feet (track 1)       bass (track 2)        track 4
  1-2     clean: G3 ... Ab4 (CELL 0 and 10)   -                    -                     SWISH (3:13),
  3-4     the same, and the pickup D4         -                    -                     3 bars, leaving
  5-8     the whole figure, twice (softer)    -                    -
  9-10    G3, D4, Ab4 cut short at bar 10
          step 5; MARCH set at step 6.25
  11-14   G2+D3, struck every bar; bar 14     every bar line       G1, once a bar
          struck twice (steps 0 and 4)
  15-18   F2+C3, the same                     + step 4, softer     F1, quarters
  19-22   Eb2+Bb2 (the filter at its          both                 Eb1, quarters
          widest by bar 24)
  23-26   D2+A2                               both                 D1, quarters
  27-30   G2+D3, every bar, no double strike  both, going away     G1, quarters
  31-34   F2+C3, every bar                    both                 F1, once a bar
  35-38   Eb2+Bb2, one chord every two bars   bar lines only       Eb1, every two bars
  39-42   D2+A2, one chord for four bars      bar lines only       D1, four bars
  43-45   G2+D3 held, far, to bar 45 step 4   bar 43: the last     G1 held to bar 45
                                                                   step 4

Three timescales:
  - between repetitions: the chord's velocity goes round the four bars of
    its phrase, the clank's round a cycle of three; the second foot is
    always softer; the last bar of each phrase of the first descent is
    struck twice (a turn of the column);
  - the phrase: one root for four bars, the second foot entering with the
    second phrase, the bass walking from the second phrase;
  - the section: one guitar growing a note at a time, then the march at
    once and at full weight (the cue), the filter opening a little to the
    end of the first descent, and from bar 27 everything going away at
    once along one line to bar 42.

Voices: guitar 2 (4 for a moment where a chord's release meets the next
chord), bass 1 to 2, clank 1 to 2: at most 7, usually 4. Bars 1-10: 2 to 3.

Silence: there is none marked here. The three steps `whisper` left empty
before 3:13 are its own; from step 0 the guitar plays and never stops.

Departures from arrangement.md, chosen:
  - the clean figure's last note is CELL's third hit of measure 5 (bar 10
    step 2, cut short), not a note on bar 10 step 0: the figure stays on
    CELL, and the SWISH's tail is long gone by then, so it is the guitar's
    own reverb that covers the 2.75 steps before the march;
  - bars 3-4 add the pickup to the two hits, so that the figure is heard
    to grow in every measure: 2 notes, 3, 4, 4, 3 (cut);
  - in the receding half the chords are also struck less often (every bar,
    every two bars, once for four): distance as fewer footfalls of sound,
    not only as a fader.
"""
import common as c

# ---------------------------------------------------------------- bars 1-10: one guitar
GUITAR_VOLUME = 74          # CLEAN has 72, `floor` 76. At 84 the row measured -26.0, louder than `whisper`
GUITAR_SEND = 84            # ... in an empty hall (`floor` ended dry)
LONE = c.CLEAN | dict(volume=GUITAR_VOLUME, reverb_send=GUITAR_SEND, delay_send=0)
WHOLE = 0.88                # the whole figure (bars 5-10) is played softer than the two notes before it

# The SWISH (3:13): common.swish's default is this cue. A little under the
# state's level, so that the row is the guitar's.
SWISH_VOLUME = (88, 52)

# ---------------------------------------------------------------- bars 11-45: the march
FIRST_MARCH_BAR = 11        # 3:23
ROOTS = ("G2", "F2", "Eb2", "D2")       # one a phrase; the bass an octave below
# Driven fifths between CHUG (drive 60, FM depth 75, muted) and WALL (110,
# 92, attack 22): sustained, the attack slow enough not to tick, the
# release short enough for the voice count.
MARCH = c.STEADY | dict(amp_attack=14, amp_decay=127, amp_sustain=127, amp_release=16, a_level=86, drive=90,
                        filter_freq=66, volume=92, reverb_send=20, delay_send=0)
# (Take 1, with the filter at 62, 66 and 56 and the far volume 64: the row's
# speech band was -30.3 for the ladder's -28, and the last four bars were 10
# dB under the march in the mid band.)
FILTER_WIDE = 70            # by bar 24
FILTER_FAR = 61             # by bar 42
MARCH_VOLUME_FAR = 70
MARCH_SEND_FAR = 104
CHORD_VELOCITY = (104, 92, 98, 94)      # round the four bars of a phrase
# The last chord has the octave on top: with the filter closed and the level
# down, G2+D3 alone measured 10 dB under the march in the mid band (take 1).
FAR_CHORD = ("G2", "D3", "G3")

BASS = c.BASS_OPEN | dict(volume=74)
BASS_VOLUME_FAR = 48
BASS_VELOCITY = 100

FEET = c.CLANK
FOOT = (108, 96, 102)       # a cycle of three against the phrase's four
SECOND_FOOT_BELOW = 30
SECOND_FOOT_FROM = 15       # bar
SECOND_FOOT_TO = 34         # its last bar
LAST_FOOT = 43
FEET_VOLUME_FAR = 66
FEET_SEND_FAR = 90

RECEDE_FROM, RECEDE_TO = 27, 43         # bars: one line for everything that goes away


def lone_measure(m):
    """Measure m (1 to 5) of the single guitar: the squeezed figure growing back."""
    if m == 1:
        return c.figure("G3", "squeezed", hits=(0, 2), pickup=False)
    if m == 2:
        return c.figure("G3", "squeezed", hits=(0, 2), pickup=True)
    if m in (3, 4):
        return c.figure("G3", "squeezed", velocity=WHOLE if m == 3 else WHOLE * 0.96)
    # Measure 5: root, fifth, and the squeezed note cut short at bar 10 step 5.
    return [(st, p, 3 if st == 10 else ln, v) for st, p, ln, v in
            c.figure("G3", "squeezed", pickup=False, velocity=WHOLE)]


def march_phrase(p):
    """Phrase p (0 to 7) of the march: (guitar, bass) for four bars, local to the phrase."""
    root = c.midi(ROOTS[p % 4])
    chord, low = [root, root + 7], root - 12
    guitar, bass = [], []
    if p <= 5:
        for b in range(4):
            v = CHORD_VELOCITY[b]
            if p <= 3 and b == 3:                       # the turn: struck twice
                guitar += [(b * 8, chord, 3.5, v), (b * 8 + 4, chord, 3.5, v - 8)]
            else:
                guitar.append((b * 8, chord, 7, v))
            if 1 <= p <= 4:                             # quarters, with the second foot
                bass += [(b * 8, low, 3.5, BASS_VELOCITY), (b * 8 + 4, low, 3, BASS_VELOCITY - 14)]
            else:
                bass.append((b * 8, low, 7, BASS_VELOCITY))
    elif p == 6:                                        # a chord every two bars
        guitar = [(0, chord, 15, 96), (16, chord, 15, 90)]
        bass = [(0, low, 15, BASS_VELOCITY), (16, low, 15, BASS_VELOCITY - 6)]
    else:                                               # one chord for the phrase
        guitar = [(0, chord, 31, 92)]
        bass = [(0, low, 31, BASS_VELOCITY - 6)]
    return guitar, bass


def compose(sec, s):
    bar = sec.bar
    M, P = c.MEASURE, c.PHRASE
    MARCH_AT = bar(FIRST_MARCH_BAR)

    # ================================================================ states
    # Track 3 has been silent since local step -3 (MUTED, `volume` 120):
    # the clean guitar two steps before its first note.
    c.state(sec, 3, LONE, at=-2)
    # Track 4 has been silent since `whisper` bar 34 (FAR): the dress.
    c.state(sec, 4, c.SWISH_STATE, at=-2.25)

    # ================================================================ bars 1-10: SWISH and one guitar
    # 3:13, step 0: the dress leaves, centre to left, into the reverb.
    c.swish(sec, 0, bars=3, volume=SWISH_VOLUME)
    # Its release (66) and tail are over by about bar 5: the track is put
    # back to the state's own pan, level and send for `verdict`'s SWISH.
    c.state(sec, 4, c.SWISH_STATE, at=bar(8))

    for m in range(1, 6):
        sec.notes(3, lone_measure(m), at=(m - 1) * M)

    # ================================================================ bar 10: the band changes hands
    # The guitar's last clean note ends at bar 10 step 5 (release about a
    # step). The march's states, a quarter step apart, all at least 1.75
    # steps before the downbeat of bar 11.
    c.state(sec, 1, FEET, at=bar(9))                    # silent since `whisper` bar 40 step 1
    c.state(sec, 2, BASS, at=bar(10) + 4)               # silent since `whisper` bar 40 step 6
    c.state(sec, 3, MARCH, at=bar(10) + 6.25)

    # ================================================================ bars 11-42: the descent, twice
    for p in range(8):
        guitar, bass = march_phrase(p)
        sec.notes(3, guitar, at=MARCH_AT + p * P)
        sec.notes(2, bass, at=MARCH_AT + p * P)

    # Bars 43-45: G, held, far, let go at bar 45 step 4 so that `surge` can
    # set its muted states two steps before its riff.
    sec.note(3, bar(43), list(FAR_CHORD), 20, 92)
    sec.note(2, bar(43), "G1", 20, BASS_VELOCITY - 10)

    # ================================================================ track 1: armoured feet
    # One foot on every bar line from 3:23; the second, softer, on step 4
    # from bar 15 to bar 34; the last footfall at bar 43.
    for i, b in enumerate(range(FIRST_MARCH_BAR, LAST_FOOT + 1)):
        v = FOOT[i % len(FOOT)]
        sec.note(1, bar(b), c.CLANK_NOTE, 1, v)
        if SECOND_FOOT_FROM <= b <= SECOND_FOOT_TO:
            sec.note(1, bar(b) + 4, c.CLANK_NOTE, 1, v - SECOND_FOOT_BELOW)
    # The kit for `surge`, once the last clank has rung out (decay 30,
    # release 10: well under a bar). KIT is on the kick's parameters.
    c.state(sec, 1, c.KIT, at=bar(44) + 4)

    # ================================================================ the slow changes
    # First descent: the fifths open a little, to their widest at the end
    # of the Eb phrase.
    sec.ramp(3, "filter_freq", to=FILTER_WIDE, start=bar(15), end=bar(24))
    # Second descent: everything goes away along one line. Level down,
    # reverb send up, the guitar's filter closing; the bass only gets
    # quieter (no low end in the reverb).
    a, b = bar(RECEDE_FROM), bar(RECEDE_TO)
    sec.ramp(3, "filter_freq", to=FILTER_FAR, start=a, end=b)
    sec.ramp(3, "volume", to=MARCH_VOLUME_FAR, start=a, end=b)
    sec.ramp(3, "reverb_send", to=MARCH_SEND_FAR, start=a, end=b)
    sec.ramp(2, "volume", to=BASS_VOLUME_FAR, start=a, end=b)
    sec.ramp(1, "volume", to=FEET_VOLUME_FAR, start=a, end=b)
    sec.ramp(1, "reverb_send", to=FEET_SEND_FAR, start=a, end=b)
