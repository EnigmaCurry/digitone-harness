#!/usr/bin/env python3
"""Check that each parameter in params.py audibly does something.

Sets a plain baseline sound on one track and a known state on the effects, then
for every parameter records the same note at a low, middle and high value and
compares the recordings. Needs the Digitone in USB AUDIO/MIDI mode.

WARNING: this overwrites the sound on the chosen track of the pattern that is
currently selected on the Digitone, and its effect settings, and leaves the
baseline there.

  verify_params.py [--channel 1] [NAME ...]     track parameters
  verify_params.py --fx [NAME ...]              effect parameters
"""
import argparse
import array
import cmath
import math
import os
import tempfile
import time
import wave

import digitone
import params

NOTE = 48        # C3
NOTE_SECONDS = 0.6
TAIL_SECONDS = 1.2
BLOCK = 480      # 10 ms at 48 kHz
FLOOR_DB = -70   # blocks above this count as sound
FFT_SIZE = 8192  # 171 ms at 48 kHz, 5.9 Hz per bin
VALUES = (0, 64, 127)  # the middle value catches bipolar parameters
ECHO_SECONDS = 3.0     # wait for delay and reverb tails to die away
LFO_DEST = 21          # a destination value measured to change the sound audibly

# The sound every probe starts from and returns to: the init patch, but with
# both outputs mixed so that the B operators are audible.
BASELINE = params.INIT | {"mix": 64} | params.FX_INIT

# Values to try, where the usual three would be wrong or unsafe.
PROBE_VALUES = {
    "lfo1_dest": (0, LFO_DEST, 2 * LFO_DEST),
    "lfo2_dest": (0, LFO_DEST, 2 * LFO_DEST),
    "delay_feedback": (0, 28, 56),  # echoes build up without limit by 70
}

# Parameters that only do something when others are set a certain way.
CONTEXT = {
    "filter_attack": {"filter_freq": 30, "filter_depth": 127},
    "filter_decay": {"filter_freq": 30, "filter_depth": 127, "filter_sustain": 0},
    "filter_sustain": {"filter_freq": 30, "filter_depth": 127},
    "filter_release": {"filter_freq": 30, "filter_depth": 127, "amp_release": 100},
    "filter_depth": {"filter_freq": 40},
    "filter_delay": {"filter_freq": 30, "filter_depth": 127},
    "filter_reso": {"filter_freq": 50},
    "filter_type": {"filter_freq": 30},
    "amp_decay": {"amp_sustain": 0},
    "amp_sustain": {"amp_decay": 20},
}
# The baseline has both modulator levels at zero so that it is a clean tone.
# FM parameters need the modulators turned up to be heard.
FM = {"a_level": 50, "b_level": 50}
# Gentle modulation: at high levels these drown in noise-like sidebands.
CONTEXT["ratio_a"] = CONTEXT["detune"] = {"a_level": 30}
CONTEXT["feedback"] = {"a_level": 30, "b_level": 30}
for p in ("algorithm", "ratio_b", "harmonics",
          "a_delay", "a_trig", "a_reset", "b_delay", "b_trig", "b_reset", "phase_reset"):
    CONTEXT[p] = FM
for p in ("attack", "decay", "end"):
    CONTEXT[f"a_{p}"] = {"a_level": 60}
    CONTEXT[f"b_{p}"] = {"b_level": 60}
for n in ("1", "2"):
    for p in ("speed", "mult", "fade", "wave", "phase", "mode"):
        CONTEXT[f"lfo{n}_{p}"] = {f"lfo{n}_dest": LFO_DEST, f"lfo{n}_depth": 127}
    CONTEXT[f"lfo{n}_dest"] = {f"lfo{n}_depth": 127}
    CONTEXT[f"lfo{n}_depth"] = {f"lfo{n}_dest": LFO_DEST}

# Effects are only heard on a track that sends to them. A short pluck leaves
# room to hear echoes and reverb tails.
PLUCK = {"amp_sustain": 0, "amp_decay": 20}
CHORUS = {"chorus_send": 127, "chorus_mix": 127}
DELAY = PLUCK | {"delay_send": 127, "delay_mix": 127}
REVERB = PLUCK | {"reverb_send": 127, "reverb_mix": 127}
for p in params.FX:
    if p.startswith("chorus_"):
        CONTEXT[p] = CHORUS
    elif p.startswith("delay_"):
        CONTEXT[p] = DELAY
    elif p.startswith("reverb_"):
        CONTEXT[p] = REVERB
CONTEXT["chorus_delay_send"] = CHORUS | {"delay_mix": 127}
CONTEXT["chorus_reverb_send"] = CHORUS | {"reverb_mix": 127}
CONTEXT["delay_reverb_send"] = DELAY | {"reverb_mix": 127}
CONTEXT["chorus_mix"] = {"chorus_send": 127}
CONTEXT["delay_mix"] = PLUCK | {"delay_send": 127}
CONTEXT["reverb_mix"] = PLUCK | {"reverb_send": 127}

# (feature, unit, smallest difference that counts as a change)
FEATURES = [
    ("rms", "dB", 2.0),       # loudness
    ("pitch", "Hz", None),    # strongest frequency; relative threshold
    ("bright", "Hz", None),   # spectral centroid; relative threshold
    ("balance", "dB", 2.0),   # left minus right
    ("rise", "ms", 30.0),     # onset to near-peak
    ("length", "ms", 100.0),  # first to last audible block
]


def db(x):
    return 20 * math.log10(x) if x > 1e-6 else -120.0


def rms(samples):
    return math.sqrt(sum(s * s for s in samples) / len(samples)) / 32768 if samples else 0.0


def fft(x):
    """Radix-2 FFT of a list whose length is a power of two."""
    n = len(x)
    if n == 1:
        return x
    even, odd = fft(x[0::2]), fft(x[1::2])
    out = [0j] * n
    for k in range(n // 2):
        t = cmath.exp(-2j * math.pi * k / n) * odd[k]
        out[k], out[k + n // 2] = even[k] + t, even[k] - t
    return out


def spectrum(sound, rate):
    """(strongest frequency, spectral centroid) in Hz of the sustained part.

    Looks at one FFT_SIZE window starting just after the attack.
    """
    start = min(int(0.1 * rate), max(0, len(sound) - FFT_SIZE))
    win = list(sound[start:start + FFT_SIZE])
    win += [0] * (FFT_SIZE - len(win))
    win = [v * (0.5 - 0.5 * math.cos(2 * math.pi * i / FFT_SIZE)) for i, v in enumerate(win)]
    mags = [abs(c) for c in fft(win)[1:FFT_SIZE // 2]]
    total = sum(mags)
    if total == 0:
        return 0.0, 0.0
    hz = rate / FFT_SIZE
    peak = (max(range(len(mags)), key=mags.__getitem__) + 1) * hz
    centroid = sum((i + 1) * hz * m for i, m in enumerate(mags)) / total
    return peak, centroid


def features(path):
    with wave.open(path, "rb") as w:
        rate = w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))
    left, right = data[0::2], data[1::2]
    mono = array.array("h", ((a + b) // 2 for a, b in zip(left, right)))
    env = [db(rms(mono[i:i + BLOCK])) for i in range(0, len(mono) - BLOCK + 1, BLOCK)]
    loud = [i for i, e in enumerate(env) if e > FLOOR_DB]
    block_ms = 1000 * BLOCK / rate
    if not loud:
        return {"rms": -120.0, "pitch": 0.0, "bright": 0.0, "balance": 0.0, "rise": 0.0, "length": 0.0}
    first, last = loud[0], loud[-1]
    near_peak = next(i for i in range(first, last + 1) if env[i] >= max(env) - 3)
    sound = mono[first * BLOCK:(last + 1) * BLOCK]
    pitch, centroid = spectrum(sound, rate)
    return {
        "rms": db(rms(sound)),
        "pitch": pitch,
        "bright": centroid,
        "balance": db(rms(left)) - db(rms(right)),
        "rise": (near_peak - first) * block_ms,
        "length": (last - first + 1) * block_ms,
    }


def changed(a, b):
    """Names of the features that differ between two recordings."""
    out = []
    for name, _, threshold in FEATURES:
        if threshold is None:
            threshold = max(10.0, 0.10 * max(a[name], b[name]))
        if abs(a[name] - b[name]) >= threshold:
            out.append(name)
    return out


class Bench:
    def __init__(self, channel, fx_channel=9):
        self.midi = digitone.Midi()
        self.channel = channel
        self.fx_channel = fx_channel
        self.tail = TAIL_SECONDS
        self.tmp = tempfile.TemporaryDirectory()

    def set(self, values, nrpn=False):
        """Set track and effect parameters, each on its own channel."""
        for name, val in values.items():
            if nrpn:
                self.midi.nrpn(self.fx_channel if name in params.FX else self.channel, name, val)
            elif name in params.FX:
                self.midi.cc(self.fx_channel, params.FX[name], val)
            else:
                self.midi.cc(self.channel, params.TRACK[name], val)

    def measure(self):
        time.sleep(0.1)
        path = os.path.join(self.tmp.name, "probe.wav")
        rec = digitone.Recorder(path, self.midi.card)
        self.midi.note_on(self.channel, NOTE, 100)
        time.sleep(NOTE_SECONDS)
        self.midi.note_off(self.channel, NOTE)
        time.sleep(self.tail)
        rec.proc.terminate()
        rec.proc.wait()
        return features(path)


def fmt(f):
    return (f"rms {f['rms']:6.1f}  pitch {f['pitch']:6.0f}  bright {f['bright']:6.0f}  bal {f['balance']:+5.1f}  "
            f"rise {f['rise']:4.0f}  len {f['length']:5.0f}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*", help="parameters to check (default: all)")
    ap.add_argument("--channel", type=int, default=1)
    ap.add_argument("--fx", action="store_true", help="check the effect parameters")
    ap.add_argument("--fx-channel", type=int, default=9)
    ap.add_argument("--nrpn", action="store_true",
                    help="set the probed parameter by NRPN instead of CC, to check the NRPN numbers")
    args = ap.parse_args()
    table = params.FX if args.fx else params.TRACK
    names = args.names or list(table)
    for n in names:
        if n not in table:
            ap.error(f"unknown parameter {n!r}")

    bench = Bench(args.channel, args.fx_channel)
    if args.fx:
        bench.tail = 2.5  # room for echoes and reverb tails
    bench.set(BASELINE)

    # How much do two identical takes differ? Anything below is noise.
    takes = [bench.measure() for _ in range(3)]
    for t in takes:
        print(f"{'baseline':16s} {fmt(t)}", flush=True)
    if takes[0]["rms"] <= -100:
        raise SystemExit("The baseline sound is silent: nothing can be measured.")
    noisy = sorted({name for a in takes for b in takes for name in changed(a, b)})
    if noisy:
        print(f"note: baseline takes already differ in: {', '.join(noisy)}")

    silent = []
    for name in names:
        ctx = CONTEXT.get(name, {})
        bench.set(ctx)
        results = []
        values = PROBE_VALUES.get(name, VALUES)
        for val in values:
            bench.set({name: val}, nrpn=args.nrpn)
            results.append(bench.measure())
        diff = sorted({d for a in results for b in results for d in changed(a, b)} - set(noisy))
        print(f"{name:16s} {'CHANGED ' + ','.join(diff) if diff else 'no change'}", flush=True)
        for val, r in zip(values, results):
            print(f"  {val:3d}            {fmt(r)}", flush=True)
        if not diff:
            silent.append(name)
        bench.set({k: BASELINE[k] for k in (name, *ctx)})
        if name.endswith("_send") or name in params.FX:
            time.sleep(ECHO_SECONDS)

    print(f"\n{len(names) - len(silent)} of {len(names)} parameters changed the sound.")
    if silent:
        print("No measurable change:", ", ".join(silent))


if __name__ == "__main__":
    main()
