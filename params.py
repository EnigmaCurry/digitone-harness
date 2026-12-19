"""Digitone (original) MIDI CC numbers.

Source: Digitone User Manual OS 1.41, Appendix B (MIDI implementation).
Values are 7-bit (0-127). Only the CC MSB is used.

The trig parameters Portamento Time (15) and Portamento On (16) are left out:
the manual lists 16 for both Portamento On and Ratio B.
"""

# Sent on a synth track's own MIDI channel.
TRACK = {
    # Track
    "mute": 94,
    "level": 95,
    # SYN1
    "algorithm": 90,
    "ratio_c": 91,
    "ratio_a": 92,
    "ratio_b": 16,
    "harmonics": 17,
    "detune": 18,
    "feedback": 19,
    "mix": 20,
    # SYN2: operator envelopes
    "a_attack": 75,
    "a_decay": 76,
    "a_end": 77,
    "a_level": 78,
    "b_attack": 79,
    "b_decay": 80,
    "b_end": 81,
    "b_level": 82,
    "a_delay": 83,
    "a_trig": 84,
    "a_reset": 85,
    "b_delay": 86,
    "b_trig": 87,
    "b_reset": 88,
    "phase_reset": 89,
    # Filter
    "filter_freq": 23,
    "filter_reso": 24,
    "filter_type": 74,
    "filter_attack": 70,
    "filter_decay": 71,
    "filter_sustain": 72,
    "filter_release": 73,
    "filter_depth": 25,
    "filter_delay": 43,
    "filter_base": 26,
    "filter_width": 27,
    # Amp
    "amp_attack": 104,
    "amp_decay": 105,
    "amp_sustain": 106,
    "amp_release": 107,
    "drive": 9,
    "pan": 10,
    "volume": 7,
    "chorus_send": 12,
    "delay_send": 13,
    "reverb_send": 14,
    "amp_reset": 102,
    # LFO 1
    "lfo1_speed": 28,
    "lfo1_mult": 108,
    "lfo1_fade": 109,
    "lfo1_dest": 110,
    "lfo1_wave": 111,
    "lfo1_phase": 112,
    "lfo1_mode": 113,
    "lfo1_depth": 29,
    # LFO 2
    "lfo2_speed": 30,
    "lfo2_mult": 114,
    "lfo2_fade": 115,
    "lfo2_dest": 116,
    "lfo2_wave": 117,
    "lfo2_phase": 118,
    "lfo2_mode": 119,
    "lfo2_depth": 31,
}

# Sent on the FX channel (SETTINGS > MIDI CONFIG > CHANNELS > FX CHANNEL).
FX = {
    "chorus_depth": 3,
    "chorus_speed": 9,
    "chorus_highpass": 70,
    "chorus_width": 71,
    "chorus_delay_send": 12,
    "chorus_reverb_send": 13,
    "chorus_mix": 14,
    "delay_time": 15,
    "delay_pingpong": 16,
    "delay_width": 17,
    "delay_feedback": 18,
    "delay_highpass": 72,
    "delay_lowpass": 73,
    "delay_reverb_send": 19,
    "delay_mix": 20,
    "reverb_predelay": 21,
    "reverb_decay": 74,
    "reverb_shelf_freq": 75,
    "reverb_shelf_gain": 22,
    "reverb_highpass": 76,
    "reverb_lowpass": 77,
    "reverb_mix": 23,
    "overdrive": 29,
    "pattern_volume": 95,
}

# A plain starting sound: one clean carrier, filter open, no effects, no LFO.
# A song track with a `sound` table starts from this, so that songs do not
# depend on whatever sound the track held before. Raw CC values, found by
# measurement (see verify_params.py), not taken from the manual.
INIT = {
    "mute": 0, "level": 100,
    "algorithm": 0, "ratio_c": 3, "ratio_a": 3, "ratio_b": 3,
    "harmonics": 64, "detune": 0, "feedback": 0, "mix": 0,
    "a_attack": 0, "a_decay": 100, "a_end": 100, "a_level": 0,
    "b_attack": 0, "b_decay": 100, "b_end": 100, "b_level": 0,
    "a_delay": 0, "a_trig": 127, "a_reset": 127,
    "b_delay": 0, "b_trig": 127, "b_reset": 127, "phase_reset": 127,
    # filter_type 1 measured as a lowpass; 0 ignores the cutoff entirely.
    "filter_freq": 127, "filter_reso": 0, "filter_type": 1,
    "filter_attack": 0, "filter_decay": 64, "filter_sustain": 127,
    "filter_release": 64, "filter_depth": 64, "filter_delay": 0,
    "filter_base": 0, "filter_width": 127,
    "amp_attack": 0, "amp_decay": 64, "amp_sustain": 127, "amp_release": 30,
    "drive": 0, "pan": 64, "volume": 100,
    "chorus_send": 0, "delay_send": 0, "reverb_send": 0, "amp_reset": 127,
    "lfo1_speed": 110, "lfo1_mult": 8, "lfo1_fade": 64, "lfo1_dest": 0,
    "lfo1_wave": 0, "lfo1_phase": 0, "lfo1_mode": 0, "lfo1_depth": 64,
    "lfo2_speed": 110, "lfo2_mult": 8, "lfo2_fade": 64, "lfo2_dest": 0,
    "lfo2_wave": 0, "lfo2_phase": 0, "lfo2_mode": 0, "lfo2_depth": 64,
}
assert INIT.keys() == TRACK.keys()

# The effects' starting state, by the same idea as INIT: a song with an `[fx]`
# table starts from this. Chosen values, not the Digitone's own defaults.
# delay_feedback: echoes barely fade at 56 and build up without limit by 70.
FX_INIT = {
    "chorus_depth": 64, "chorus_speed": 40, "chorus_highpass": 0, "chorus_width": 100,
    "chorus_delay_send": 0, "chorus_reverb_send": 0, "chorus_mix": 100,
    "delay_time": 18, "delay_pingpong": 0, "delay_width": 64, "delay_feedback": 40,
    "delay_highpass": 0, "delay_lowpass": 127, "delay_reverb_send": 0, "delay_mix": 100,
    "reverb_predelay": 8, "reverb_decay": 70, "reverb_shelf_freq": 64, "reverb_shelf_gain": 64,
    "reverb_highpass": 0, "reverb_lowpass": 127, "reverb_mix": 100,
    "overdrive": 0, "pattern_volume": 100,
}
assert FX_INIT.keys() == FX.keys()
assert not FX.keys() & TRACK.keys()  # names say which channel a parameter is on
