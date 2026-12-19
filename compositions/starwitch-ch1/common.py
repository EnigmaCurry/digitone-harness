"""What a Weak Witch Can Do: sounds, effects, motifs and helpers shared by the sections.

One patch per track for the whole piece. A track changes role by moving a
few parameters: each role is a named *state* (a dict), set while the track
is silent with `state(sec, track, STATE, at)` or crossed slowly with
`morph(sec, track, STATE, start, end)`. Sections never call `s.sound`.

120 bpm in 2/4: a bar is 1 second and 8 steps; a *measure* is 2 bars (16
steps); a *phrase* is 4 bars (32 steps).

Values marked "measured" come from recordings of this Digitone made in the
palette stage (instruments.md has the numbers). A person listened to the
first palette and approved its sounds (heart, tick, clank, impact, kit;
drone and the basses; pad, wall, chug, riff; far, swish, shriek, lead):
those states are unchanged. The states added in the second palette for the
quiet band (KNOCK, LINE, CLEAN, MUTED, GROOVE, PAD_MID) are measured and
unheard.
"""
import math

from score import transpose, shift, stretch, retrograde, invert, thin, accent, scale  # noqa: F401  (for the sections)
import song as songmod

BAR, MEASURE, PHRASE = 8, 16, 32


def midi(p):
    return songmod.parse_pitch(p)


# ====================================================================== sounds
#
# Every state of a track has the same keys, so setting a state always leaves
# the track in a known sound whatever it was before.

# ---------------------------------------------------------------- track 1: PULSE
#
# Algorithm value 1 has two outputs. X is the carrier with operator A on
# it. Y is the B pair, an FM pair of its own: with `b_level` 127 its
# partials measured at 2, 10, 12, 18 and 26 times the played pitch, and
# `feedback` turns them into noise. `mix` crossfades: 0 is X, 127 is Y.
#
# The body states (heart, impact, kick) keep B switched off, `b_level` 0
# and `feedback` 0: that is the setting in which the thud measured as a
# clean sine. With `b_level` 127 and `feedback` 0 the same thud had odd
# harmonics up to 1 kHz and hiss, 20 dB more in the narrator's band
# (measured twice; why is not understood, see instruments.md). Leave
# `ratio_c` alone too: 0 did not lower the carrier, and the thud was harsh.
# Play the body at its real pitch: G1 is 49 Hz.
#
# LFO 1 is the pitch drop (a one-shot, restarted by every note):
# `lfo1_depth` 64 is none, each unit above is 2 semitones.
PULSE = dict(
    phase_reset=1, algorithm=1, level=127,
    ratio_a=3, a_decay=30, a_end=0,   # A at the carrier's pitch, dying fast: a knock at the front
    ratio_b=60,
    amp_attack=0, amp_sustain=0,
    lfo1_dest=42, lfo1_wave=4, lfo1_mode=3, lfo1_speed=127,
    delay_send=0, pan=64, filter_freq=127,
)

HEART = dict(mix=0, b_level=0, feedback=0, a_level=50, lfo1_depth=66, lfo1_mult=4, amp_decay=46, amp_release=14,
             drive=0, volume=104, reverb_send=6)
IMPACT = dict(mix=0, b_level=0, feedback=0, a_level=60, lfo1_depth=88, lfo1_mult=3, amp_decay=100, amp_release=60,
              drive=100, volume=112, reverb_send=70)
CLANK = dict(mix=56, b_level=127, feedback=40, a_level=40, lfo1_depth=64, lfo1_mult=4, amp_decay=30, amp_release=10,
             drive=30, volume=112, reverb_send=10)
TICK = dict(mix=127, b_level=127, feedback=0, a_level=0, lfo1_depth=64, lfo1_mult=4, amp_decay=24, amp_release=8,
            drive=0, volume=96, reverb_send=0)
SOFT_KICK = dict(mix=0, b_level=0, feedback=0, a_level=40, lfo1_depth=72, lfo1_mult=4, amp_decay=48, amp_release=14,
                 drive=20, volume=104, reverb_send=0)
# The soft kick as a knock: more of A at the front, so that the hit has
# something between 300 Hz and 1 kHz and is heard on small speakers.
# (SOFT_KICK itself measured -45 in the speech band: a thud only.)
KNOCK = dict(mix=0, b_level=0, feedback=0, a_level=80, lfo1_depth=72, lfo1_mult=4, amp_decay=48, amp_release=14,
             drive=20, volume=112, reverb_send=0)
# The kit: this state, plus four parameters that `drums` switches per hit.
KIT = dict(mix=0, b_level=0, feedback=0, a_level=40, lfo1_depth=76, lfo1_mult=4, amp_decay=50, amp_release=14,
           drive=60, volume=116, reverb_send=0)
KICK_HIT = dict(mix=0, b_level=0, feedback=0, lfo1_depth=76)
SNARE_HIT = dict(mix=70, b_level=127, feedback=127, lfo1_depth=68)
HAT_HIT = dict(mix=127, b_level=127, feedback=127, lfo1_depth=64)

# Pitches to play on track 1.
HEART_NOTE = "G1"        # 49 Hz
IMPACT_NOTE = "G1"
CLANK_NOTE = "D3"        # body 147 Hz, metal from 1.5 kHz up
CLOCK_NOTE = "C5"        # the brass clock: partials from 5 kHz
TOCK_NOTE = "A4"         # its quieter second half
HAMMER_NOTE = "D4"       # lower and harder than the clock
WINCH_NOTES = ("A4", "B4", "C5", "D5")     # four winches, four ticks
KICK_NOTE = "B1"         # 62 Hz in `mouse`; "D2" (73 Hz) in D
SNARE_NOTE = "G3"        # body near 200 Hz under the noise
HAT_NOTE = "F#5"

# ---------------------------------------------------------------- track 2: FLOOR
#
# The carrier with operator A at the same pitch on it: a sine with a second
# and third harmonic that grow with `a_level`. No filter envelope and no
# feedback (the README's bass clicks came from those two together).
FLOOR = dict(
    phase_reset=1, algorithm=1, mix=0, level=127,
    ratio_a=3, a_decay=100, a_end=100,
    filter_reso=0, pan=64,
)

DRONE = dict(amp_attack=100, amp_decay=127, amp_sustain=127, amp_release=64, a_level=56, drive=0,
             filter_freq=127, volume=64, reverb_send=0, delay_send=0)
BASS_MUTED = dict(amp_attack=0, amp_decay=34, amp_sustain=0, amp_release=10, a_level=60, drive=30,
                  filter_freq=127, volume=112, reverb_send=0, delay_send=0)
BASS_OPEN = dict(amp_attack=0, amp_decay=96, amp_sustain=80, amp_release=14, a_level=58, drive=40,
                 filter_freq=127, volume=104, reverb_send=0, delay_send=0)
# The bass as a line: octave 2, FM depth and drive up so that its harmonics
# are heard as pitch above 300 Hz, and the level down so that the row is
# not all bass. Held notes fall to a sustain; short ones are a pluck.
LINE = dict(amp_attack=0, amp_decay=100, amp_sustain=60, amp_release=20, a_level=80, drive=35,
            filter_freq=127, volume=60, reverb_send=0, delay_send=0)
VERDICT_BASS = dict(amp_attack=8, amp_decay=127, amp_sustain=127, amp_release=50, a_level=62, drive=45,
                    filter_freq=127, volume=96, reverb_send=0, delay_send=0)

# ---------------------------------------------------------------- track 3: WALL
#
# The same structure as the bass, an octave up, in fifths. FM depth
# (`a_level`) and `drive` are the distortion; `filter_freq` decides how much
# of it reaches the narrator's band.
WALL_PATCH = dict(
    phase_reset=1, algorithm=1, mix=0, level=127,
    ratio_a=3,
    filter_reso=0, pan=64, delay_send=0,
)
STEADY = dict(a_decay=100, a_end=100)      # operator A held: the four sounds the listener approved

PAD = STEADY | dict(amp_attack=96, amp_decay=127, amp_sustain=127, amp_release=56, a_level=35, drive=0,
           filter_freq=50, volume=72, reverb_send=50)
WALL = STEADY | dict(amp_attack=22, amp_decay=127, amp_sustain=127, amp_release=60, a_level=92, drive=110,
            filter_freq=60, volume=88, reverb_send=90)
CHUG = STEADY | dict(amp_attack=0, amp_decay=40, amp_sustain=0, amp_release=8, a_level=75, drive=60,
            filter_freq=56, volume=110, reverb_send=0)
RIFF = STEADY | dict(amp_attack=0, amp_decay=90, amp_sustain=90, amp_release=10, a_level=96, drive=127,
            filter_freq=70, volume=102, reverb_send=4)

# The same guitar played clean. CLEAN is picked: A falls after the attack
# (a pluck), no drive, the filter open, a short release so that a ringing
# note gives its voice back. MUTED is the palm mute with no drive and the
# filter far enough open to be in the speech band; GROOVE is CHUG with the
# filter raised for the same reason. PAD_MID is the pad for chords in
# octaves 3 and 4.
CLEAN = dict(a_decay=50, a_end=20, amp_attack=0, amp_decay=70, amp_sustain=0, amp_release=16, a_level=50, drive=0,
             filter_freq=127, volume=72, reverb_send=30)
MUTED = STEADY | dict(amp_attack=0, amp_decay=40, amp_sustain=0, amp_release=8, a_level=75, drive=0,
                      filter_freq=90, volume=120, reverb_send=0)
GROOVE = CHUG | dict(filter_freq=70)
PAD_MID = PAD | dict(a_level=70, filter_freq=90, volume=54)

# ---------------------------------------------------------------- track 4: SIGNAL
#
# X is a bell-like tone (A at twice the pitch, its envelope falling); Y is
# B at 16 times the pitch with full feedback, which is noise: the SWISH.
SIGNAL = dict(
    phase_reset=1, algorithm=1, level=127,
    ratio_a=7, a_decay=60, a_end=30,
    ratio_b=60, b_level=127, feedback=127,
    filter_reso=0,
)

FAR = dict(mix=0, a_level=36, amp_attack=18, amp_decay=110, amp_sustain=70, amp_release=70, drive=0,
           filter_base=0, volume=46, reverb_send=112, delay_send=0, pan=64)
SWISH_STATE = dict(mix=127, a_level=0, amp_attack=88, amp_decay=127, amp_sustain=127, amp_release=66, drive=0,
                   filter_base=70, volume=96, reverb_send=30, delay_send=0, pan=64)
SHRIEK = dict(mix=0, a_level=80, amp_attack=40, amp_decay=127, amp_sustain=127, amp_release=50, drive=40,
              filter_base=40, volume=70, reverb_send=100, delay_send=40, pan=64)
LEAD = dict(mix=0, a_level=78, amp_attack=0, amp_decay=80, amp_sustain=90, amp_release=14, drive=50,
            filter_base=0, volume=54, reverb_send=8, delay_send=0, pan=64)
CREAK = dict(mix=0, a_level=110, amp_attack=10, amp_decay=40, amp_sustain=0, amp_release=14, drive=30,
             filter_base=0, volume=80, reverb_send=0, delay_send=0, pan=64)

SWISH_NOTE = "C5"        # noise centred near 8 kHz
SHRIEK_NOTES = ("C8", "D8", "E8")      # 4186 Hz and up: clear of the narrator's band

# ---------------------------------------------------------------- effects
#
# One echo is (delay_time + 1) / 128 of a 4/4 bar: 95 is 12 steps, a bar
# and a half of this piece.
FX_START = dict(
    delay_time=95, delay_feedback=36, delay_mix=100, delay_width=64, delay_lowpass=90,
    reverb_decay=100, reverb_mix=100, reverb_lowpass=90, reverb_highpass=24, reverb_predelay=20,
    pattern_volume=127,
)
REVERB_VAST = dict(reverb_decay=112)     # the Queen's flood; space
REVERB_HALL = dict(reverb_decay=100)
REVERB_ROOM = dict(reverb_decay=48)      # inside the witch pit

# The level ladder (concept.md): the level of a whole outline row as
# recorded, in dBFS, by the row's energy. Energies 2 to 5 and 8 are measured
# (second palette, instruments.md); 6 and 7 are between them by design.
LADDER = {1: -42, 2: -29, 3: -28, 4: -27, 5: -24.5, 6: -22.5, 7: -20, 8: -17}
# The same rows in the speech band (300 Hz to 3.4 kHz) as recorded. This is
# what a listener hears as the band's level behind the narrator, and it
# hardly moves: energy is what is played, not how loud.
LADDER_SPEECH = {2: -31.5, 3: -31, 4: -30, 5: -29, 6: -28, 7: -26.5, 8: -25}
# Under the voice the speech band as recorded must stay inside this window
# (6 to 22 dB under the voice after the mix's -12 dB; tools/rows.py has it
# row by row). Safe in every row of this recording: -34 to -21.5.
SPEECH_WINDOW = (-36, -20)
SPEECH_LIMIT = SPEECH_WINDOW[1]
PATTERN_VOLUME = 127

# The piece opens with the band playing on its first step, so the patches
# start in the band's states. (They used to start as HEART, DRONE and PAD
# with the states set by automation at step 0. Measured in `credits`: the
# first bass note then sounded with the drone's slow attack and full
# sustain, 14 dB more below 150 Hz than the same note two bars later, and
# the first guitar note was 2.5 dB down: a state set on the very step of a
# note is not in place for that note. The same fault was in the audition's
# first two bars.)
STARTING = {1: (PULSE, TICK), 2: (FLOOR, LINE), 3: (WALL_PATCH, CLEAN), 4: (SIGNAL, FAR)}

# The build's voice estimate reads each track's *starting* decay and
# release. Tracks 3 and 4 start in long-release states, and the estimate
# would then count every chug and lead note of `mouse` as ringing for half a
# second. So the starting sound carries short releases for the estimate and
# the real value is put in place by automation at step 0. The estimate
# therefore UNDERCOUNTS in the pad, wall, far, swish and drone states: add a
# voice for each of their notes for release / 125 seconds after it ends
# (64 is about half a second).
ESTIMATE_RELEASE = {1: 14, 2: 14, 3: 12, 4: 16}


def setup(s):
    s.fx(**FX_START)
    for track, (patch, st) in STARTING.items():
        s.sound(track, patch | st | {"amp_release": ESTIMATE_RELEASE[track]})
        s._add_gesture(track, "amp_release", [(0, st["amp_release"])], "setup")
    # `pattern_volume` given to s.fx() measured as having no effect in Slack
    # Water; by automation it works. Pin it here so no section can forget.
    s._add_gesture("fx", "pattern_volume", [(0, PATTERN_VOLUME)], "setup")


# ====================================================================== helpers

def state(sec, track, values, at):
    """Jump a track (or "fx") to a state at a local step. Do it while the
    track is silent: half a step before its next note is enough."""
    for k, v in values.items():
        sec.set(track, k, v, at=at)


def morph(sec, track, values, start, end):
    """Move a track (or "fx") to a state along straight lines, from wherever
    each parameter is."""
    for k, v in values.items():
        sec.ramp(track, k, to=v, start=start, end=end)


def breathe(sec, track, param, low, high, period, start, end, phase=0.0):
    """A slow even swell of one parameter between two values, by
    automation (the same on every take): one cycle per `period` steps,
    starting at `low` (or `phase` cycles in)."""
    n = max(1, int((end - start) / (period / 8)))
    pts = []
    for i in range(n + 1):
        x = start + (end - start) * i / n
        w = 0.5 - 0.5 * math.cos(2 * math.pi * ((x - start) / period + phase))
        pts.append((x, round(low + (high - low) * w, 2)))
    sec.curve(track, param, pts)


def between(a, b, t):
    """The state a share t of the way from state a to state b."""
    return {k: round(a[k] + (b[k] - a[k]) * t, 2) for k in a}


def wobble(start, length, depth=0.06, rate=5.5, rise=4, base=0.0, to=None, bpm=120):
    """Bend points for a held note: vibrato of `depth` (share of the bend
    range; 0.06 is about 12 cents each way) at `rate` cycles a second,
    growing over `rise` steps, on top of a slow line from `base` to `to`.
    Give the result to sec.bend(track, points). The same on every take."""
    to = base if to is None else to
    step_s = 60 / bpm / 4
    n = int(length * 8)
    pts = []
    for i in range(n + 1):
        x = i / 8
        grow = min(1.0, x / rise) if rise else 1.0
        v = base + (to - base) * (x / length) + depth * grow * math.sin(2 * math.pi * rate * x * step_s)
        pts.append((start + x, max(-1.0, min(1.0, v))))
    return pts


# ====================================================================== motifs
#
# A phrase is a list of (step, pitch, length, velocity). Pitches are MIDI
# numbers after `transpose`; the reference keys are the ones in concept.md.

# ---- CELL: the measure. Hits at these steps of 16; step 8 belongs to track 1.
CELL = (0, 6, 10, 14)


def cell(pitch, length=1.5, velocities=(100, 88, 92, 76), hits=CELL):
    """CELL on one pitch (or one pitch per hit): a 16-step measure."""
    ps = pitch if isinstance(pitch, (list, tuple)) else [pitch] * len(hits)
    return [(st, ps[i], length, velocities[i % len(velocities)]) for i, st in enumerate(hits)]


# ---- The picked figure: CELL on a clean track 3. Three notes low to high
# at steps 0, 6, 10, left to ring, and a pickup at 14 on the middle note.
# A shape is three intervals above its root, in semitones.
SHAPES = dict(
    squeezed=(0, 7, 13),     # 1 5 b9: scene 1, G3 D4 Ab4
    open=(0, 7, 14),         # 1 5 9: MASTS, C#4 G#4 D#5
    minor=(0, 7, 15),        # 1 5 b3 (a tenth): the ship's first change
    fourths=(0, 5, 10),      # 1 4 b7: `sails`
    major=(0, 7, 16),        # 1 5 3: `sails` bars 17-24 and `brownies`, nowhere else
    bare=(0, 7),             # 1 5 and a gap: `book`
)
FIGURE_VELOCITIES = (96, 84, 90, 70)


def figure(root="G3", shape="squeezed", ring=5, pickup=True, hits=(0, 1, 2), velocity=1.0, every=1):
    """One measure of the picked figure (16 steps; `every`=2 is the half
    speed of `hull`, 32 steps). `hits` picks which of the three notes are
    played; `shape` is a name in SHAPES or a tuple of intervals."""
    r = midi(root)
    iv = SHAPES[shape] if isinstance(shape, str) else shape
    out = [(CELL[i] * every, r + iv[i], ring * every, round(FIGURE_VELOCITIES[i] * velocity))
           for i in hits if i < len(iv)]
    if pickup and len(iv) > 1:
        out.append((CELL[3] * every, r + iv[1], 2 * every, round(FIGURE_VELOCITIES[3] * velocity)))
    return sorted(out)


def arpeggio(root="C#4", shape="open", length=1.6, velocity=1.0):
    """The figure with its gaps filled: 8th notes through the shape for one
    measure, CELL's hits keeping the figure's own notes and accents
    (`sails`, `alone`)."""
    r = midi(root)
    iv = SHAPES[shape] if isinstance(shape, str) else shape
    order = (0, 1, 2, 1, 0, 2, 1, 2) if len(iv) > 2 else (0, 1, 0, 1, 0, 1, 0, 1)
    own = dict(zip(CELL, (0, 1, 2, 1)))
    out = []
    for st in range(0, 16, 2):
        i = own.get(st, order[st // 2])
        v = FIGURE_VELOCITIES[CELL.index(st)] if st in CELL else 62
        out.append((st, r + iv[min(i, len(iv) - 1)], length, round(v * velocity)))
    return out


def muted(pitch="G3", accent_velocity=104, velocity=74, sixteenths=False, fifths=False, length=1.0):
    """One measure of palm-muted notes on one pitch, accents on CELL: 8ths
    on a single string (`whisper`, `grit`, `orbit`; state MUTED), or 16ths
    with the accents in fifths (`kneeling`, `wake`; state GROOVE).

    `length` is how long an accent rings. The root is struck again on the
    next grid step, so its accent is never longer than the grid (a longer
    one would still be held when the next note on the same pitch starts,
    and its note-off would cut that note); only the fifth above, which the
    notes between accents do not touch, rings the full `length`."""
    r = midi(pitch)
    grid = 1 if sixteenths else 2
    out = []
    for st in range(0, 16, grid):
        hit = st in CELL
        vel = accent_velocity if hit else velocity
        out.append((st, r, min(length, grid) if hit else min(length, 0.7), vel))
        if hit and fifths:
            out.append((st, r + 7, min(length, 2), vel))     # accents are at least 2 steps apart (14 -> 16)
    return out


# ---- The rounds: the roots the bass walks, one a measure (G) or a phrase.
G_ROUND = ("G2", "G2", "Ab2", "G2", "G2", "G2", "Db3", "G2")       # its last two are VERDICT
SHIP_WALK = ("C#2", "C#2", "E2", "D2", "C#2", "C#2", "B1", "C#2")  # `winches`
CONTOUR_ROUND = ("G2", "F2", "Eb2", "D2")                          # `alone`: MOUSE without its head
CODA_ROUND = ("B2", "G2", "A2", "B2")                              # `book`


def bass_line(roots, every=MEASURE, length=None, velocity=96, hits=(0,)):
    """A round on track 2 (state LINE): each root struck at the given steps
    of its span. hits=(0,) is one held note a measure; (0, 10) the walking
    bass of `winches`; CELL[:3] a bass on CELL."""
    out = []
    for i, root in enumerate(roots):
        for n, h in enumerate(hits):
            nxt = hits[n + 1] if n + 1 < len(hits) else every
            ln = (nxt - h - 1.5) if length is None else length
            out.append((i * every + h, root, ln, velocity if n == 0 else velocity - 10))
    return out


# ---- MOUSE: Amelia's theme, six notes on CELL, one phrase. Degrees in
# semitones above the tonic: 1 b5 4 | b3 b2 1, each measure ending with a
# pickup on the tonic.
MOUSE_DEGREES = (0, 6, 5, 3, 1, 0)
MOUSE_STEPS = (0, 6, 10, 16, 22, 26)
PICKUPS = (14, 30)


def mouse(tonic="B1", length=3, pickups=True, velocity=108):
    """The theme as single notes (the bass, the lead). In B: B F E | D C B."""
    t = midi(tonic)
    out = [(st, t + d, length, velocity) for st, d in zip(MOUSE_STEPS, MOUSE_DEGREES)]
    if pickups:
        out += [(st, t, 1.5, velocity - 22) for st in PICKUPS]
    return sorted(out)


MOUSE_HEAD = (0, 1)            # indexes for score.thin: the rising tritone (VERDICT inverted)
MOUSE_FIRST_MEASURE = (0, 1, 2)
MOUSE_TAIL = (3, 4, 5)         # TEARS
MOUSE_NO_HEAD = (2, 3, 4, 5)   # the contour of `alone`: 4 b3 b2 1


def riff(tonic="B2", hit=2.5, chug=0.6, hit_velocity=112, chug_velocity=78, fifths=True, measures=(0, 1)):
    """MOUSE as the riff for track 3: hits in fifths on CELL, and muted 16th
    chugs on the tonic in the gaps. `measures` picks measure 0, 1 or both
    (the head alone is measures=(0,)). The result is 16 steps per measure
    chosen, starting at step 0."""
    t = midi(tonic)
    out = []
    for n, m in enumerate(measures):
        hits = {st - 16 * m: d for st, d in zip(MOUSE_STEPS, MOUSE_DEGREES) if st // 16 == m}
        taken = set()
        for st, d in hits.items():
            p = [t + d, t + d + 7] if fifths else t + d
            out.append((16 * n + st, p, hit, hit_velocity))
            taken |= {st + i for i in range(math.ceil(hit))}
        for st in range(16):
            if st not in taken:
                v = chug_velocity + (10 if st == 14 else 0)          # the pickup leans in
                out.append((16 * n + st, t, chug, v))
    return sorted(out, key=lambda x: x[0])


# ---- THRONE: the Queen. G long, Ab, G, then Db falling into G. No metre:
# a 27-step cycle with two entries on half steps.
THRONE_CYCLE = 27
THRONE = [(0, "G1", 8.5, 112), (9, "Ab1", 4.5, 100), (14, "G1", 5.5, 104),
          (20, "Db2", 3.4, 118), (23.5, "G1", 3.4, 110)]
THRONE_LEAN = (0, 1, 2)        # G Ab G: the whisper, the sting


def throne(sec, track, at, phrase=None, up=0, fifths=False, slide=True, velocity=1.0):
    """One cycle of THRONE at a local step (which may be fractional), `up`
    semitones above octave 1. With `slide` the Db is bent down a tone
    through its second half and the bend is let go as the last G starts;
    the track must have nothing else sounding then."""
    for st, p, ln, v in (THRONE if phrase is None else phrase):
        n = midi(p) + up
        sec.note(track, at + st, [n, n + 7] if fifths else n, ln, max(1, min(127, round(v * velocity))))
    if slide and phrase is None:
        sec.bend(track, [(at + 21.5, 0), (at + 23.4, -1), (at + 23.5, 0)])


# ---- VERDICT: "too weak". THRONE's last two notes alone, a measure each.
VERDICT = [(0, "Db2", 15, 112), (16, "G1", 15, 112)]

# ---- TEARS: b3 b2 1, falling onto the tonic, one note every two bars.
TEARS_DEGREES = (3, 1, 0)


def tears(tonic="G5", every=16, length=14, velocity=56):
    t = midi(tonic)
    return [(i * every, t + d, length, velocity - 4 * i) for i, d in enumerate(TEARS_DEGREES)]


# ---- MASTS: 1 5 9, three notes in stacked fifths; and the sail figure 1 up to 4.
MAST_DEGREES = (0, 7, 14)


def masts(tonic="C#4"):
    """The three pitches, for single notes far apart or a chord."""
    t = midi(tonic)
    return [t + d for d in MAST_DEGREES]


def sail(tonic="C#5", gap=6, length=10, velocity=72):
    t = midi(tonic)
    return [(0, t, gap, velocity - 8), (gap, t + 5, length, velocity)]


# ---- the pulse on track 1
def heartbeat(note=HEART_NOTE, velocity=92):
    """Lub-dub: steps 0 and 3."""
    return [(0, note, 1.5, velocity), (3, note, 1.5, velocity - 22)]


def drums(sec, hits, at=0, track=1, kick=None, lead=1.5):
    """Kit hits from the KIT state. `hits` is a list of (step, kind,
    velocity) with kind "k", "s" or "h". The parameters that make a kick, a
    snare or a hat are switched `lead` steps before each hit whose kind
    differs from the one before, but not before the hit before it has
    ended (then a quarter step after its end, and never later than three
    eighths of a step before the hit).

    The lead was three eighths of a step until `kneeling`. Measured there
    (2026-12-19, twice): with that lead a snare on step 8 sounded with the
    kick's parameters (no noise at all) and the kick eight steps later
    with the snare's (noise on the kick), although the messages sent were
    the same as in the audition, where it had worked. With 1.5 steps or
    more every hit had its own sound, also a kick 3 steps after a snare.
    Leads between were not tried."""
    kinds = {"k": (kick or KICK_NOTE, KICK_HIT, 1.0), "s": (SNARE_NOTE, SNARE_HIT, 1.0), "h": (HAT_NOTE, HAT_HIT, 0.5)}
    last, free = None, None
    for st, kind, vel in sorted(hits, key=lambda h: h[0]):
        note, values, ln = kinds[kind]
        if kind != last:
            when = st - lead if free is None else min(st - 0.375, max(st - lead, free + 0.25))
            for k, v in values.items():
                if last is None or kinds[last][1][k] != v:
                    sec.set(track, k, v, at=max(0, at + when))
            last = kind
        sec.note(track, at + st, note, ln, vel)
        free = st + ln


# ---- SWISH: the Queen's dress. Noise that swells and crosses the field.
def swish(sec, at, bars=3, pan=(64, 20), volume=(96, 60), reverb=(20, 110), velocity=90):
    """One SWISH on track 4 (which must be in SWISH_STATE), `bars` long,
    with pan, level and reverb send moving from the first value to the
    second. 3:13 is the default: from the centre away to one side."""
    n = bars * BAR
    sec.note(4, at, SWISH_NOTE, n - 4, velocity)
    for name, (a, b) in (("pan", pan), ("volume", volume), ("reverb_send", reverb)):
        sec.curve(4, name, [(at, a), (at + n, b)])


# ====================================================================== harmony
#
# A pedal and what leans on it. Clean chords are open and stacked fifths.
KEYS = {"queen": "G", "ship": "C#", "wake": "D", "fall": "C", "hers": "B"}
DRONE_NOTES = {"G": "G1", "C#": "C#1", "D": "D1", "C": "C1", "B": "B1"}


def fifth(root):
    r = midi(root)
    return [r, r + 7]


def stack(root):
    r = midi(root)
    return [r, r + 7, r + 14]
