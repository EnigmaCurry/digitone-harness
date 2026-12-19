"""Song files: a TOML description of what to play on the Digitone.

See README.md for the format. A song is turned into a flat, time-sorted list
of MIDI events, which is then streamed to the Digitone in real time.
"""
import re
import time
import tomllib

import params

# Sort order for events at the same instant: note-offs, then CCs, then note-ons.
OFF, CC, ON = 0, 1, 2

AUTOMATION_RESOLUTION = 4  # automation points sent per step

NOTE_OFFSETS = {"c": 0, "d": 2, "e": 4, "f": 5, "g": 7, "a": 9, "b": 11}


class SongError(Exception):
    pass


def parse_pitch(p):
    """'C4' -> 60. Integers pass through as MIDI note numbers."""
    if isinstance(p, int) and not isinstance(p, bool):
        n = p
    else:
        m = re.fullmatch(r"([A-Ga-g])([#b]?)(-?\d+)", str(p))
        if not m:
            raise SongError(f"bad note {p!r} (use names like 'C4', 'F#3', 'Bb2' or MIDI numbers)")
        n = NOTE_OFFSETS[m.group(1).lower()] + {"#": 1, "b": -1, "": 0}[m.group(2)]
        n += 12 * (int(m.group(3)) + 1)
    if not 0 <= n <= 127:
        raise SongError(f"note {p!r} is outside the MIDI range")
    return n


def cc_number(table, name, where):
    if name not in table:
        raise SongError(f"{where}: unknown parameter {name!r} (run `digitone.py params` for the list)")
    return table[name]


def cc_value(v, where):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 <= v <= 127:
        raise SongError(f"{where}: value {v!r} must be a number from 0 to 127")
    return int(round(v))


def automation_points(points, total_steps, where):
    """Yield (step, value) samples of a breakpoint curve, linearly interpolated.

    The value holds flat before the first breakpoint and after the last.
    Repeated values are skipped.
    """
    try:
        pts = sorted((float(s), float(cc_value(v, where))) for s, v in points)
    except (TypeError, ValueError):
        raise SongError(f"{where}: expected a list of [step, value] pairs")
    if not pts:
        return
    last = None
    for i in range(int(total_steps * AUTOMATION_RESOLUTION)):
        step = i / AUTOMATION_RESOLUTION
        if step <= pts[0][0]:
            val = pts[0][1]
        elif step >= pts[-1][0]:
            val = pts[-1][1]
        else:
            for (s0, v0), (s1, v1) in zip(pts, pts[1:]):
                if s0 <= step <= s1:
                    val = v0 + (v1 - v0) * (step - s0) / (s1 - s0) if s1 > s0 else v1
                    break
        val = int(round(val))
        if val != last:
            yield step, val
            last = val


def load(path):
    with open(path, "rb") as f:
        try:
            return tomllib.load(f)
        except tomllib.TOMLDecodeError as e:
            raise SongError(f"{path}: {e}")


def build(song):
    """Return (setup, events, duration_seconds).

    setup:  list of MIDI messages (bytes) to send before playback starts.
    events: list of (seconds, order, bytes), sorted.
    """
    bpm = song.get("bpm", 120)
    steps = song.get("steps", 16)
    loops = song.get("loops", 1)
    step_dur = 60 / bpm / song.get("steps_per_beat", 4)

    setup, events = [], []

    if "fx" in song:
        fx = dict(song["fx"])
        fx_status = 0xB0 | (fx.pop("channel", 9) - 1)
        for name in fx:
            cc_number(params.FX, name, "fx")
        # Like track sounds, the effects start from a known state.
        for name, v in (params.FX_INIT | fx).items():
            setup.append(bytes([fx_status, params.FX[name], cc_value(v, f"fx.{name}")]))

    for key, track in song.get("track", {}).items():
        where = f"track.{key}"
        ch = track.get("channel", int(key) if key.isdigit() else None)
        if ch is None or not 1 <= ch <= 16:
            raise SongError(f"{where}: needs a `channel` from 1 to 16")
        ch -= 1

        if "sound" in track:
            for name in track["sound"]:
                cc_number(params.TRACK, name, f"{where}.sound")
            # Start from the init patch so the result does not depend on
            # whatever sound the track held before.
            for name, v in (params.INIT | track["sound"]).items():
                setup.append(bytes([0xB0 | ch, params.TRACK[name], cc_value(v, f"{where}.sound.{name}")]))

        period = track.get("repeat", steps)
        ranges = track.get("play", [[0, steps]])
        if not isinstance(period, int) or isinstance(period, bool) or period < 1:
            raise SongError(f"{where}: `repeat` must be a whole number of steps")
        if not all(isinstance(r, list) and len(r) == 2 for r in ranges):
            raise SongError(f"{where}: `play` must be a list of [from, to] step ranges")

        notes = []
        for n in track.get("notes", []):
            if not isinstance(n, list) or not 3 <= len(n) <= 4:
                raise SongError(f"{where}: note {n!r} must be [step, pitch, length] or [step, pitch, length, velocity]")
            step, pitch, length = n[0], n[1], n[2]
            vel = n[3] if len(n) == 4 else 100
            if not 0 <= step < period:
                raise SongError(f"{where}: note {n!r} starts outside steps 0 to {period - 1}")
            if length <= 0 or not 1 <= vel <= 127:
                raise SongError(f"{where}: note {n!r} needs length > 0 and velocity 1 to 127")
            pitches = pitch if isinstance(pitch, list) else [pitch]
            pitches = [parse_pitch(p) for p in pitches]
            # Tile the pattern across the song, keeping only the ranges to play.
            for start in range(0, steps, period):
                at = start + step
                if at < steps and any(lo <= at < hi for lo, hi in ranges):
                    notes.append((at, pitches, length, vel))

        curves = []
        for name, points in track.get("automation", {}).items():
            num = cc_number(params.TRACK, name, f"{where}.automation")
            curves.append((num, list(automation_points(points, steps, f"{where}.automation.{name}"))))

        for loop in range(loops):
            base = loop * steps
            for step, pitches, length, vel in notes:
                for p in pitches:
                    events.append(((base + step) * step_dur, ON, bytes([0x90 | ch, p, vel])))
                    # A note running past the end of the song is released at the end.
                    off = min(base + step + length, loops * steps)
                    events.append((off * step_dur, OFF, bytes([0x80 | ch, p, 0])))
            for num, points in curves:
                for step, val in points:
                    events.append(((base + step) * step_dur, CC, bytes([0xB0 | ch, num, val])))

    events.sort()
    return setup, events, loops * steps * step_dur


def play(midi, setup, events, duration, start=None):
    """Stream events to the Digitone in real time. Always releases held notes.

    start: time.monotonic() value at which step 0 falls (default: right away).
    """
    for msg in setup:
        midi.send(*msg)
    if start is None:
        start = time.monotonic() + 0.05  # let the sound settle before the first note
    time.sleep(max(0, start - time.monotonic()))
    held = set()
    try:
        for t, order, msg in events:
            delay = start + t - time.monotonic()
            if delay > 0:
                time.sleep(delay)
            midi.send(*msg)
            if order == ON:
                held.add((msg[0] & 0x0F, msg[1]))
            elif order == OFF:
                held.discard((msg[0] & 0x0F, msg[1]))
        delay = start + duration - time.monotonic()
        if delay > 0:
            time.sleep(delay)
    finally:
        for ch, note in held:
            midi.send(0x80 | ch, note, 0)


VOICES = 8  # measured: a ninth note cuts the oldest one off dead

# Rough envelope times, from measurement: a release of 30 took about 0.55 s to
# fall 70 dB, and a decay of 64 with no sustain about 1.1 s. A voice is counted
# until it has faded by about 30 dB: cutting off a quieter tail is not heard.
RELEASE_SECONDS = 0.008  # per unit of amp_release
DECAY_SECONDS = 0.007    # per unit of amp_decay, when amp_sustain is 0


def voice_load(song):
    """Estimate how many voices sound at once.

    A note holds a voice from note-on until its release has mostly faded. Returns
    (peak, overloads), where overloads lists (step, count) for each point at
    which the count rises above VOICES. Release times are estimates, so treat
    a peak of exactly VOICES + 1 as "probably", not "certainly".
    """
    _, events, _ = build(song)
    step_dur = 60 / song.get("bpm", 120) / song.get("steps_per_beat", 4)
    sounds = {}
    for key, track in song.get("track", {}).items():
        ch = track.get("channel", int(key)) - 1
        sounds[ch] = params.INIT | track.get("sound", {})

    changes, started = [], {}
    for t, order, msg in events:
        ch, key = msg[0] & 0x0F, (msg[0] & 0x0F, msg[1])
        if order == ON:
            started[key] = t
        elif order == OFF and key in started:
            start, sound = started.pop(key), sounds[ch]
            end = t + sound["amp_release"] * RELEASE_SECONDS
            if sound["amp_sustain"] == 0:  # the note dies on its own, held or not
                end = min(end, start + sound["amp_decay"] * DECAY_SECONDS)
            changes += [(start, 1), (max(end, start), -1)]

    peak = count = 0
    overloads = []
    for t, delta in sorted(changes):  # at equal times, voices end before they start
        count += delta
        peak = max(peak, count)
        if delta > 0 and count > VOICES:
            overloads.append((t / step_dur, count))
    return peak, overloads


def describe(setup, events, duration):
    """Human-readable event list, for --dry-run."""
    lines = [f"setup   {m.hex(' ')}" for m in setup]
    lines += [f"{t:7.3f} {m.hex(' ')}" for t, _, m in events]
    lines.append(f"{duration:7.3f} end ({len(setup)} setup messages, {len(events)} events)")
    return "\n".join(lines)
