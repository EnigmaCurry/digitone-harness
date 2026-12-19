"""Slack Water: starting sounds, effects, motifs and helpers shared by the sections.

Every value here was chosen from recordings of this Digitone (see
instruments.md for the measurements). Sections change sounds only through
automation; the ranges that were measured are given as constants below.
"""
import math

import patches
from score import transpose, stretch, thin, accent, scale, shift  # noqa: F401  (for the sections)

# ------------------------------------------------------------------ sounds

# Track 1. A sub thud that becomes a kick: `lfo1_depth` 64 is no pitch drop,
# 76 starts two octaves up. A little 2nd harmonic (a_level) so the thud can
# be found on small speakers.
THUD = dict(patches.KICK, lfo1_depth=64, amp_decay=80, drive=20, a_level=40, volume=126)
KICK_ON = dict(lfo1_depth=76, drive=90, amp_decay=66)      # track 1 at its strongest
THUD_ON = dict(lfo1_depth=64, drive=20, amp_decay=80)

# Track 2. Algorithm value 1 has two independent halves (measured): output Y
# is operator B, which with full feedback is noise around 6 to 16 kHz;
# output X is the carrier with A (ratio value 7 = twice the pitch) on it, a
# hollow tuned tone with odd harmonics that does not hear the noise at all.
# `mix` crossfades between them: 127 is all noise, 0 all tone.
TICK = dict(
    phase_reset=1, algorithm=1, level=127,
    ratio_a=7, a_level=95, a_decay=40, a_end=0,      # the tone's "mallet" attack
    ratio_b=60, b_level=127, feedback=127,           # the noise
    mix=127, filter_base=60,
    amp_attack=0, amp_decay=26, amp_sustain=0, amp_release=8,
    volume=117, delay_send=20, reverb_send=10,
)
TICK_TONE = dict(mix=0, filter_base=0, amp_decay=48, amp_release=22, volume=82)
TICK_CURVE = 1.6     # mix follows t ** 1.6: pitch stays a suspicion for the first third


def tick_at(t):
    """Track 2's process A values at t = 0 (noise ticks) to 1 (tuned mallet)."""
    out = {}
    for k, end in TICK_TONE.items():
        u = t ** TICK_CURVE if k == "mix" else t
        out[k] = round(TICK[k] + (end - TICK[k]) * u, 2)
    return out


def tick_process(sec, t0, t1, start, end, points=8):
    """Move track 2 from process position t0 to t1 between two local steps,
    as one line per parameter (several points, because `mix` is curved).
    The first point is written explicitly, so t0 must be where the last
    gesture left the sound."""
    for k in TICK_TONE:
        pts = []
        for i in range(points + 1):
            f = i / points
            pts.append((start + (end - start) * f, tick_at(t0 + (t1 - t0) * f)[k]))
        sec.curve(2, k, pts)


# Process A in the piece itself runs over 32 bars in two sections (`current`
# and the first 16 bars of `eddies`). Written as two straight halves it had a
# corner exactly on the section boundary: every parameter began to move twice
# as fast on `eddies` bar 1 step 0 (a third of the way in 16 bars, two thirds
# in the next 16). `tick_line` takes a position x along the whole span
# instead (0 at `current` bar 1, 0.5 at the boundary, 1 at `eddies` bar 17)
# and bends it once, t = x ** PROCESS_BEND, with the bend chosen so that the
# boundary still falls at t = 1/3: one curve with no corner, and the values
# at the boundary are the ones both sections were measured with.
PROCESS_BEND = math.log(3) / math.log(2)      # 0.5 ** 1.585 = 1/3


def tick_line(sec, x0, x1, start, end, points=8):
    """Process A between positions x0 and x1 of its 32-bar span, written
    between two local steps of `sec`."""
    for k in TICK_TONE:
        pts = []
        for i in range(points + 1):
            f = i / points
            x = x0 + (x1 - x0) * f
            pts.append((start + (end - start) * f, tick_at(x ** PROCESS_BEND)[k]))
        sec.curve(2, k, pts)


# Track 3. Pad: carrier plus A at the same pitch (ratio value 3). FM depth
# (`a_level`) is the "swell": 45 is close to a sine, 85 is bright. Do not
# use `b_level` for it: on the first draft it passed through a null where the
# chord almost vanished (measured, -25 dB).
PAD = dict(
    phase_reset=1, algorithm=1, mix=0, ratio_a=3, a_level=45, b_level=0,
    filter_freq=62, filter_reso=10,
    amp_attack=105, amp_decay=127, amp_sustain=127, amp_release=50,
    volume=72, chorus_send=0, reverb_send=30,
)
SWELL_BASE, SWELL_PEAK = 45, 85

# Track 4. The far voice: near-sine, quiet, all reverb. It comes near by
# volume up, reverb_send down, a_level up (to 80 at most: at 105 the
# fundamental is gone, measured).
VOICE = dict(
    phase_reset=1, algorithm=1, mix=0, ratio_a=3, a_level=30,
    amp_attack=25, amp_decay=127, amp_sustain=127, amp_release=40,
    volume=77, reverb_send=127, delay_send=0,
)
VOICE_FAR = dict(volume=77, reverb_send=127, delay_send=0, a_level=30)
VOICE_MID = dict(volume=84, reverb_send=90, delay_send=70, a_level=50)
VOICE_NEAR = dict(volume=93, reverb_send=45, delay_send=50, a_level=78)


# The overall level. Measured: `pattern_volume` given to s.fx() changed
# nothing (127, 115 and 100 gave the same level within 0.2 dB), but set by
# automation it works: 106, 100 and 96 came out 3.1, 4.2 and 4.9 dB below
# the unpinned level. So the first section (and the audition) must call
# `pin_levels(sec)`, which sets it by automation at step 0. It is at its
# maximum: the busiest bars of the audition peak at -7.4 to -6.3 dBFS with
# it (target -8 to -5). See "Level" in instruments.md.
PATTERN_VOLUME = 127


# The first half is ridden a little under it (final review). Measured on
# the first whole take with 127 throughout: the last build bars of `eddies`
# (song bars 41-44, RMS -18.9 dBFS) were as loud as the arrival of `turn`
# (bars 59-66, -19.0) and within 1 dB of its peak (bars 67-76, -18.3), where
# the plan has energy 6 against 8. `turn` cannot be made louder (see "Level"
# in instruments.md), so everything before it is made quieter: `sluice`
# pins 116 (by the square law measured in the palette, 1.6 dB down), and
# `slack` brings it back to 127 on one slow line (`restore_level`), so that
# `turn` arrives at the full level. The balance between tracks and effects
# is not touched.
FIRST_HALF_VOLUME = 116


def pin_levels(sec, value=PATTERN_VOLUME):
    sec.set("fx", "pattern_volume", value, at=0)


def restore_level(sec, start, end):
    """Back to the full level, slowly (about 0.15 dB per value)."""
    sec.ramp("fx", "pattern_volume", to=PATTERN_VOLUME, start=start, end=end)


def setup(s):
    s.fx(delay_time=23,            # one echo = 3 steps, the motif's first two gaps
         delay_feedback=30, delay_mix=100, delay_width=64,
         reverb_decay=62, reverb_mix=100, reverb_lowpass=60,
         chorus_depth=0, chorus_speed=0, chorus_mix=100,   # a fixed doubling: the same on every take
         pattern_volume=PATTERN_VOLUME)
    s.sound(1, THUD)
    s.sound(2, TICK)
    s.sound(3, PAD)
    s.sound(4, VOICE)
    s.vibrato(4, rate=5.2, depth=0.05, delay=4, fade=4)    # only notes longer than a beat bloom


# ------------------------------------------------------------------ motifs
# Phrases are lists of (step, pitch, length, velocity).

# "tide": the main motif. 3+3+2+4+4. The D is the loudest note; the E is the
# fifth note, withheld until `turn`.
TIDE5 = [(0, "G4", 2, 96), (3, "Bb4", 2, 80), (6, "A4", 2, 88), (8, "D5", 2, 112), (12, "E5", 3, 104)]
TIDE4 = TIDE5[:4]
TIDE_CELL = 12        # the four-note cell that slips against the bar
TIDE_BAR = 16         # the five-note cell, locked

# "ebb": the answer, on track 4. The motif's notes handed back down, in the
# motif's rhythm backwards and doubled (2+3+3 becomes 4+6+6). 24 steps.
EBB = [(0, "D5", 4, 96), (4, "C5", 6, 84), (10, "A4", 6, 88), (16, "G4", 8, 92)]
# its rising form for `turn` (ebb upside down around B4, without the last step)
FLOW = [(0, "G4", 4, 92), (4, "A4", 6, 84), (10, "C5", 6, 90), (16, "D5", 8, 98)]

# "heartbeat": two onsets per bar. Step 0 is always G; step 10 names the harmony.
def heartbeat(low="G1", velocity=1.0):
    return scale([(0, "G1", 3, 110), (10, low, 3, 94)], velocity=velocity)


# the same heartbeat inside the kick pattern: four beats, step 10 kept
def kick(low="G1", low_velocity=88, low_length=2):
    return [(0, "G1", 2, 112), (4, "G1", 2, 104), (8, "G1", 2, 110),
            (10, low, low_length, low_velocity), (12, "G1", 2, 104)]


# Pad voicings. G4 and A4 never move; only the lowest voice does.
P0 = ["G4", "A4"]               # hollow (slack)
P1 = ["D4", "G4", "A4"]         # still
P2 = ["Eb4", "G4", "A4"]        # dark (first half)
P3 = ["E4", "G4", "A4"]         # bright (from turn)
P4 = ["G3", "D4", "A4", "E5"]   # fifths (estuary)
HELD = ["G4", "A4"]
MOVING = {"P1": "D4", "P2": "Eb4", "P3": "E4"}

# The lone E: track 4, step 12 of a bar, where the motif's fifth note belongs.
LONE_E = [(12, "E6", 12, 62)]


def breath(sec, plan, at=0, velocity=92, gap=1):
    """The pad's moving voice only. `plan` is a list of (name, bars), for
    example [("P1", 3), ("P2", 1)]; each entry strikes that voicing's lowest
    note once and holds it `gap` steps short of the next. G4 and A4 are not
    touched: strike them once with `sec.note(3, step, common.HELD, length)`."""
    step = at
    for name, bars in plan:
        n = bars * sec.score.bar_steps
        sec.note(3, step, MOVING[name], n - gap, velocity)
        step += n
    return step


def swell(sec, start, length=32, peak=SWELL_PEAK, base=SWELL_BASE):
    """The pad's intake of breath: FM depth up and back, over `length` steps."""
    sec.curve(3, "a_level", [(start, None), (start + length / 2, peak), (start + length, base)])
