"""Measure a recording bar by bar: level, band balance, clicks, flat tops, silence.

These numbers stand in for listening when nobody can listen. They show where
a recording is loud, dull, bright, clicking or empty, and how that changes
over time. They do not show whether it is good.

`digitone.py play --record out.wav` writes `out.wav.json` beside the recording
with the tempo, where the song starts in the file, which bars were played and
the song's sections; `report` uses it when it is there.
"""
import array
import json
import math
import os
import wave

import verify_params as v

BANDS = (("low", 0, 150), ("mid", 150, 2000), ("high", 2000, 8000), ("air", 8000, 1e9))
SILENT_DB = -60.0      # a bar quieter than this counts as silent
CLICK_JUMP = 2500      # a click: a sample-to-sample jump at least this big...
CLICK_RATIO = 12       # ...and this many times the typical jump just before it
HOT_DB = -1.0          # peaks above this are close to clipping


def read(path):
    with wave.open(path, "rb") as w:
        if w.getnchannels() != 2 or w.getsampwidth() != 2:
            raise ValueError(f"{path}: expected 16-bit stereo")
        rate = w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))
    return rate, data[0::2], data[1::2]


def sidecar(path):
    try:
        with open(path + ".json") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def band_levels(mono, rate, windows=6):
    """Energy in each band, in dB on an arbitrary scale: for comparing, not absolute."""
    n = v.FFT_SIZE
    if len(mono) < n:
        return None
    total = [0.0] * len(BANDS)
    hop = max(1, (len(mono) - n) // max(1, windows - 1))
    count = 0
    for off in range(0, len(mono) - n + 1, hop):
        win = [x * (0.5 - 0.5 * math.cos(2 * math.pi * i / n)) for i, x in enumerate(mono[off:off + n])]
        for k, c in enumerate(v.fft(win)[1:n // 2], 1):
            f = k * rate / n
            for b, (_, lo, hi) in enumerate(BANDS):
                if lo <= f < hi:
                    total[b] += c.real * c.real + c.imag * c.imag
                    break
        count += 1
        if count >= windows:
            break
    return [10 * math.log10(t / count / 1e12) if t > 0 else -99.0 for t in total]


def find_clicks(mono, rate):
    """Sample positions of clicks: jumps far larger than the signal around them."""
    out, window = [], 2000
    if len(mono) <= window + 1:
        return out
    diffs = [abs(mono[i] - mono[i - 1]) for i in range(1, len(mono))]
    acc = sum(diffs[:window])
    for i in range(window, len(diffs)):
        d = diffs[i]
        if d > CLICK_JUMP and d * window > CLICK_RATIO * acc and (not out or i - out[-1] > rate // 50):
            out.append(i)
        acc += d - diffs[i - window]
    return out


FLAT_LEVEL = 29500     # about -0.9 dBFS: flat runs below this are wave crests, not clipping


def flat_tops(ch):
    """Runs of 5 or more equal samples close to full scale: clipping.

    The level matters: the crest of a clean low sine is also a long run of
    nearly equal samples, at any level.
    """
    runs, run = 0, 1
    for i in range(1, len(ch)):
        a, b = ch[i - 1], ch[i]
        if abs(b) > FLAT_LEVEL and abs(a - b) <= 2:
            run += 1
        else:
            runs += run >= 5
            run = 1
    return runs


def measure(path, bpm=None, steps_per_beat=4, beats_per_bar=4, offset=None, first_bar=1, group=None, sections=None):
    """Return a dict of measurements. Timing comes from the sidecar file when
    there is one; arguments given here override it."""
    info = sidecar(path) or {}
    bpm = bpm or info.get("bpm")
    if not bpm:
        raise ValueError(f"{path}: no tempo. Give --bpm (there is no {os.path.basename(path)}.json beside it)")
    steps_per_beat = info.get("steps_per_beat", steps_per_beat)
    beats_per_bar = info.get("beats_per_bar", beats_per_bar)
    first_bar = info.get("first_bar", first_bar)
    sections = info.get("sections", sections) or []
    rate, left, right = read(path)
    mono = array.array("h", ((a + b) // 2 for a, b in zip(left, right)))
    if offset is None:
        offset = info.get("song_start")
    if offset is None:   # no sidecar: take the first sound as the start of the song
        offset = next((i for i, x in enumerate(mono) if abs(x) > 33), 0) / rate
    start = int(offset * rate)
    bar_len = rate * 60 / bpm * beats_per_bar
    bar_steps = steps_per_beat * beats_per_bar
    n_bars = info.get("bars") or max(1, int((len(mono) - start) / bar_len))
    if group is None:
        group = 1 if n_bars <= 48 else 4 if n_bars <= 256 else 8

    def section_at(bar):
        step = (bar - 1) * bar_steps
        for s in sections:
            if s["start"] <= step < s["start"] + s["steps"]:
                return s["name"]
        return ""

    rows = []
    for g in range(0, n_bars, group):
        a = start + int(g * bar_len)
        b = min(len(mono), start + int(min(n_bars, g + group) * bar_len))
        seg = mono[a:b]
        if not seg:
            break
        bar = first_bar + g
        rows.append({
            "bar": bar, "bars": min(group, n_bars - g), "section": section_at(bar),
            "rms": v.db(v.rms(seg)), "peak": v.db(max(abs(x) for x in seg) / 32768),
            "bands": band_levels(seg, rate),
            "balance": v.db(v.rms(left[a:b])) - v.db(v.rms(right[a:b])),
        })

    def where(i):
        s = (i - start) / bar_len * bar_steps
        return {"seconds": i / rate, "bar": first_bar + int(s // bar_steps), "step": round(s % bar_steps, 2)}

    return {
        "path": path, "seconds": len(mono) / rate, "bpm": bpm, "group": group,
        "peak": v.db(max((abs(x) for x in left + right), default=0) / 32768),
        "rms": v.db(v.rms(mono)),
        "rows": rows,
        "clicks": [where(i) for i in find_clicks(mono, rate) if i >= start],
        "flat_tops": flat_tops(left) + flat_tops(right),
        "tail_rms": v.db(v.rms(mono[start + int(n_bars * bar_len):])),
        "sections": sections,
    }


def report(m):
    """The measurements as text."""
    out = [f"{m['path']}: {m['seconds']:.1f} s at {m['bpm']:g} bpm, peak {m['peak']:.1f} dBFS, rms {m['rms']:.1f} dBFS"]
    problems = []
    if m["peak"] > HOT_DB:
        problems.append(f"peak {m['peak']:.1f} dBFS is close to clipping")
    if m["flat_tops"]:
        problems.append(f"{m['flat_tops']} flat-topped runs of samples at full scale (clipping)")
    if m["clicks"]:
        first = ", ".join(f"bar {c['bar']} step {c['step']:g}" for c in m["clicks"][:8])
        problems.append(f"{len(m['clicks'])} clicks (a hard percussive onset out of silence also counts): {first}"
                        + (" ..." if len(m["clicks"]) > 8 else ""))
    silent = [r["bar"] for r in m["rows"] if r["rms"] < SILENT_DB]
    if silent:
        problems.append("silent: " + ", ".join(f"bar {b}" for b in silent[:12]) + (" ..." if len(silent) > 12 else ""))
    for a, b in zip(m["rows"], m["rows"][1:]):
        if abs(b["rms"] - a["rms"]) >= 9 and max(a["rms"], b["rms"]) > -45:
            problems.append(f"level changes by {b['rms'] - a['rms']:+.0f} dB at bar {b['bar']}")
    out.append("problems: " + ("; ".join(problems) if problems else "none found by these checks"))

    span = "bar" if m["group"] == 1 else f"{m['group']} bars from"
    out.append(f"{span:>12s}   rms   peak    low    mid   high    air  L-R  section")
    for r in m["rows"]:
        bands = "  ".join(f"{x:5.1f}" for x in r["bands"]) if r["bands"] else "     (too short)          "
        out.append(f"{r['bar']:12d} {r['rms']:6.1f} {r['peak']:6.1f}  {bands} {r['balance']:+4.1f}  {r['section']}")
    out.append(f"after the last bar: rms {m['tail_rms']:.1f} dBFS")
    out.append("(band columns are relative dB, for comparing bars and takes; rms and peak are dBFS)")

    names = [s["name"] for s in m["sections"]]
    rows_by = {n: [r for r in m["rows"] if r["section"] == n] for n in names}
    if any(rows_by.values()):
        out.append("")
        out.append(f"{'section':20s}    rms   peak    low    mid   high    air")
        for n in names:
            rs = [r for r in rows_by[n] if r["bands"]]
            if not rs:
                continue
            power = 10 * math.log10(sum(10 ** (r["rms"] / 10) * r["bars"] for r in rs) / sum(r["bars"] for r in rs))
            bands = [10 * math.log10(sum(10 ** (r["bands"][i] / 10) for r in rs) / len(rs)) for i in range(len(BANDS))]
            out.append(f"{n:20s} {power:6.1f} {max(r['peak'] for r in rs):6.1f}  " + "  ".join(f"{x:5.1f}" for x in bands))
    return "\n".join(out)
