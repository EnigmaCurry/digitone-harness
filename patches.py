"""Starting sounds that were measured on the Digitone, for use with score.py:

    s.sound(1, patches.KICK, amp_decay=60)

The original Digitone has no drum sounds, so percussion is built from FM.
These were checked by measurement (pitch over time, level envelope) on
2026-12-19 with the tracks cleared. Nobody had listened to them when this was
written: treat them as starting points and audition them.

The kick's pitch drop is a one-shot LFO, and LFO times follow the Digitone's
tempo: about 60 ms at 120 bpm, longer at slower tempos. Use `lfo1_mult` 5 for
half the time, 3 for double.
"""

# Play around G1 (49 Hz). The pitch starts about two octaves up and falls to
# the note in about 60 ms; the body lasts about 100 ms. Peak about -16.5 dBFS.
# `lfo1_depth` above 64 sets how far up it starts, 2 semitones per unit.
# Louder and longer: `amp_decay`. More knock: `drive`, or `a_level` 70 with
# `a_decay` 10 and `a_end` 0 for a click at the front.
KICK = {
    "phase_reset": 1,           # every hit starts the same way
    "level": 127, "volume": 127,
    "amp_attack": 0, "amp_decay": 50, "amp_sustain": 0, "amp_release": 15,
    "drive": 40,
    "lfo1_dest": 42,            # pitch, all operators
    "lfo1_wave": 4,             # exponential
    "lfo1_mode": 3,             # one shot, restarted by each note
    "lfo1_speed": 127, "lfo1_mult": 4,
    "lfo1_depth": 76,
}

# Play around C6. Noise-like, most of it above 8 kHz, gone in about 60 ms.
# `amp_decay` is the length: 14 is a closed hat, 45 an open one (about 150 ms).
# `filter_base` cuts the low end; lower it for a fuller, more metallic sound.
HAT = {
    "phase_reset": 1,
    "level": 127, "volume": 110,
    "amp_attack": 0, "amp_decay": 14, "amp_sustain": 0, "amp_release": 8,
    "a_level": 127, "b_level": 127, "ratio_a": 40, "ratio_b": 60,
    "feedback": 127, "mix": 64,
    "filter_base": 90,
}

OPEN_HAT = HAT | {"amp_decay": 45}
