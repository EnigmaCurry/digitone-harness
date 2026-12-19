#!/usr/bin/env python3
"""Measure windows of a preview recording, for the palette experiments.

    tools/win.py previews/audition.wav BAR.STEP:STEPS[:PITCH] ...

For each window (start as bar.step counted from bar 1 step 0, length in
steps): peak and RMS level in dBFS, left minus right in dB, strongest
frequency, spectral centroid, and, if a pitch is given, the share of the
energy that lies within a semitone of that pitch ("f0") and within a
semitone of any of its first 8 harmonics ("harm"). A noise has small shares;
a tuned sound has large ones.

Standard library only; uses the harness's FFT.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import analyze  # noqa: E402
import song as songmod  # noqa: E402
import verify_params as v  # noqa: E402

N = 4096


def main():
    path = sys.argv[1]
    rate, left, right = analyze.read(path)
    side = analyze.sidecar(path) or {}
    bpm = side.get("bpm", 120)
    off = side.get("song_start", 0.0)
    step = 60 / bpm / 4
    print(f"{'window':>10} {'peak':>6} {'rms':>6} {'L-R':>5} {'top Hz':>7} {'centr':>6} {'f0':>5} {'harm':>5}")
    specs = []
    for spec in sys.argv[2:]:          # "1-11.0:2:G4" means bars 1 to 11
        head, rest = spec.split(".", 1)
        if "-" in head:
            a, b = head.split("-")
            specs += [f"{i}.{rest}" for i in range(int(a), int(b) + 1)]
        else:
            specs.append(spec)
    for spec in specs:
        parts = spec.split(":")
        bar, st = parts[0].split(".", 1)
        t0 = off + ((int(bar) - 1) * 16 + float(st)) * step
        n = int(float(parts[1]) * step * rate)
        a = int(t0 * rate)
        l, r = left[a:a + n], right[a:a + n]
        mono = [(x + y) / 2 for x, y in zip(l, r)]
        if not mono:
            print(f"{spec:>10} (outside the recording)")
            continue
        peak = v.db(max(max(abs(x) for x in l), max(abs(x) for x in r)) / 32768)
        rms = v.db(math.sqrt(sum(x * x for x in mono) / len(mono)) / 32768)
        bal = v.db(v.rms(l)) - v.db(v.rms(r))
        N = min(16384, 1 << max(10, len(mono).bit_length() - 1))
        win = mono[:N] + [0.0] * max(0, N - len(mono))
        m = min(len(mono), N)
        win = [x * (0.5 - 0.5 * math.cos(2 * math.pi * i / m)) if i < m else 0.0 for i, x in enumerate(win)]
        power = [abs(c) ** 2 for c in v.fft(win)[:N // 2]]
        power[0] = 0
        hz = rate / N
        total = sum(power) or 1
        top = max(range(len(power)), key=power.__getitem__) * hz
        cen = sum(i * hz * p for i, p in enumerate(power)) / total
        f0s = harms = ""
        if len(parts) > 2:
            f = 440 * 2 ** ((songmod.parse_pitch(parts[2]) - 69) / 12)
            semi = 2 ** (1 / 12)

            def share(h):
                return sum(p for i, p in enumerate(power) if f * h / semi <= i * hz <= f * h * semi) / total
            f0s = f"{share(1):5.2f}"
            harms = f"{sum(share(h) for h in range(1, 9)):5.2f}"
        # the strongest spectral peaks, as frequency (or multiple of the pitch) and dB below the top one
        pk = [i for i in range(2, len(power) - 2) if power[i] == max(power[i - 2:i + 3]) and power[i] > max(power) / 1000]
        pk = sorted(sorted(pk, key=lambda i: -power[i])[:5])
        unit = f if len(parts) > 2 else 1
        plist = " ".join(f"{i * hz / unit:.2f}{'x' if len(parts) > 2 else ''}({10 * math.log10(power[i] / max(power)):.0f})" for i in pk)
        print(f"{spec:>10} {peak:6.1f} {rms:6.1f} {bal:5.1f} {top:7.0f} {cen:6.0f} {f0s:>5} {harms:>5}  {plist}")


if __name__ == "__main__":
    main()
