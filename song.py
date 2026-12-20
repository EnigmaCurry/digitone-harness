"""Song files: a TOML description of what to play on the Digitone.

See README.md for the format. A song is turned into a flat, time-sorted list
of MIDI events, which is then streamed to the Digitone in real time.
"""
import bisect
import math
import re
import time
import tomllib

import params

# Sort order for events at the same instant: note-offs, then parameter changes
# (NRPN, pitch bend), then note-ons.
OFF, CC, ON = 0, 1, 2

AUTOMATION_RESOLUTION = 8  # automation points sent per step
BEND_RESOLUTION = 16       # pitch bend points per step: fine enough for vibrato
BEND_CENTRE = 8192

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


def breakpoints(points, where, lo, hi):
    """Check a list of [step, value] pairs and return it sorted, as floats."""
    try:
        pts = sorted((float(s), float(v)) for s, v in points)
        ok = all(not isinstance(v, bool) and lo <= v <= hi for _, v in points)
    except (TypeError, ValueError):
        raise SongError(f"{where}: expected a list of [step, value] pairs")
    if not ok:
        raise SongError(f"{where}: values must be numbers from {lo} to {hi}")
    return pts


def curve_at(pts, step):
    """Value of a breakpoint curve at a step: linear between breakpoints, flat
    before the first and after the last."""
    if step <= pts[0][0]:
        return pts[0][1]
    if step >= pts[-1][0]:
        return pts[-1][1]
    i = bisect.bisect_right(pts, (step, math.inf))   # a long song has thousands of points
    (s0, v0), (s1, v1) = pts[i - 1], pts[i]
    return v0 + (v1 - v0) * (step - s0) / (s1 - s0) if s1 > s0 else v1


def automation_points(points, total_steps, where):
    """Yield (step, value) samples of a breakpoint curve of 0-127 values.

    Values are 14-bit (see `fine`), so slow sweeps move in steps too small to
    hear. Repeated values are skipped.
    """
    pts = breakpoints(points, where, 0, 127)
    last = None
    for i in range(int(total_steps * AUTOMATION_RESOLUTION) if pts else 0):
        step = i / AUTOMATION_RESOLUTION
        val = fine(curve_at(pts, step))
        if val != last:
            yield step, val
            last = val


def bend_message(ch, value14):
    return bytes([0xE0 | ch, value14 & 0x7F, value14 >> 7])


def parse_pattern(name):
    """Program change number (0-127) of a Digitone pattern: "A01" to "H16", or 1 to 128."""
    if isinstance(name, int) and not isinstance(name, bool) and 1 <= name <= 128:
        return name - 1
    if isinstance(name, str) and len(name) in (2, 3) and name[0].upper() in "ABCDEFGH" and name[1:].isdigit():
        if 1 <= int(name[1:]) <= 16:
            return "ABCDEFGH".index(name[0].upper()) * 16 + int(name[1:]) - 1
    raise SongError(f"pattern {name!r} must be A01 to H16, or a number from 1 to 128")


def pattern_message(song):
    """The program change that selects the song's `pattern`, or None.

    `pattern_channel` is the channel the Digitone listens on for program
    change (PROG CH IN CH); its default, the auto channel, is 10.
    """
    if "pattern" not in song:
        return None
    ch = song.get("pattern_channel", 10)
    if not isinstance(ch, int) or isinstance(ch, bool) or not 1 <= ch <= 16:
        raise SongError("`pattern_channel` must be a MIDI channel from 1 to 16")
    return bytes([0xC0 | (ch - 1), parse_pattern(song["pattern"])])


def step_seconds(song):
    return 60 / song.get("bpm", 120) / song.get("steps_per_beat", 4)


def bar_steps(song):
    """Steps in a bar. `beats_per_bar` (default 4) only matters for naming bars."""
    return song.get("steps_per_beat", 4) * song.get("beats_per_bar", 4)


def sections(song):
    """The song's named sections, as written by score.py: dicts with name, start, steps."""
    out = song.get("sections", [])
    if not isinstance(out, list) or not all(isinstance(s, dict) and {"name", "start", "steps"} <= set(s) for s in out):
        raise SongError("`sections` must be a list of {name, start, steps} tables")
    return out


def step_range(song, bars=None, section=None, lead_in=0):
    """The (first, last) steps to play for a part of the song.

    bars:    "A:B", "A:" or ":B", counted from 1, both ends included.
    section: a section name, or "first:last" for a run of sections.
    lead_in: extra bars to play before it, so that echoes and held notes are
             already there when the part begins.
    """
    total = song.get("steps", 16) * song.get("loops", 1)
    per_bar = bar_steps(song)
    lo, hi = 0, total
    if bars and section:
        raise SongError("give bars or a section, not both")
    if bars:
        try:
            a, b = bars.split(":") if ":" in bars else (bars, bars)
            lo = (int(a) - 1) * per_bar if a else 0
            hi = int(b) * per_bar if b else total
        except ValueError:
            raise SongError(f"bars {bars!r}: use A:B, A: or :B, counting bars from 1")
    if section:
        names = section.split(":")
        found = {s["name"]: s for s in sections(song)}
        for n in names:
            if n not in found:
                raise SongError(f"no section {n!r} (the song has: {', '.join(found) or 'none'})")
        lo = found[names[0]]["start"]
        hi = found[names[-1]]["start"] + found[names[-1]]["steps"]
    lo = max(0, lo - lead_in * per_bar)
    hi = min(hi, total)
    if not 0 <= lo < hi:
        raise SongError("that part of the song is empty")
    return lo, hi


def window(events, t0, t1):
    """Cut the events down to those from t0 to t1 seconds.

    Returns (chase, events): `events` start at 0, and `chase` is the last
    value of every parameter and pitch bend set before t0, so the part starts
    with the sounds as they would be at that point in the full song. Notes
    already sounding at t0 are not restarted, and echoes of earlier notes are
    not there: start a little earlier if they matter.
    """
    state, out = {}, []
    for t, order, msg in events:
        if t < t0:
            if order == CC:
                key = msg[:6] if len(msg) == 12 else msg[:2] if msg[0] & 0xF0 == 0xB0 else msg[:1]
                state.pop(key, None)
                state[key] = msg
        elif t < t1:
            out.append((t - t0, order, msg))
    return list(state.values()), out


def clock_bpm(song):
    """Tempo of the MIDI clock to send while the song plays, or None.

    `clock = true` sends clock at the song's own tempo; a number sends it at
    that tempo instead.
    """
    c = song.get("clock", False)
    if c is False:
        return None
    if c is True:
        return float(song.get("bpm", 120))
    if isinstance(c, (int, float)) and 20 <= c <= 300:
        return float(c)
    raise SongError("`clock` must be true, false or a tempo from 20 to 300 bpm")


def fine(v):
    """A 0-127 value, fractions allowed, as the 14-bit number NRPN carries."""
    return min(16383, max(0, int(round(v * 128))))


def nrpn_message(ch, number, value14):
    """The four controller messages that set one NRPN, as one bytes object."""
    status = 0xB0 | ch
    return bytes([status, 99, number[0], status, 98, number[1],
                  status, 6, value14 >> 7, status, 38, value14 & 0x7F])


def set_message(ch, table, name, v, where):
    """The message that sets one parameter at the start of a song: a plain CC
    for a whole value, an NRPN (which has a fine byte) for a fraction."""
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 <= v <= 127:
        raise SongError(f"{where}: value {v!r} must be a number from 0 to 127")
    if v != int(v) and name in params.NRPN:
        return nrpn_message(ch, params.NRPN[name], fine(v))
    return bytes([0xB0 | ch, table[name], int(round(v))])


def load(path):
    with open(path, "rb") as f:
        try:
            return tomllib.load(f)
        except tomllib.TOMLDecodeError as e:
            raise SongError(f"{path}: {e}")


def with_kit(song, kit):
    """The song with a kit's sounds: each of its tracks that the kit has takes
    the kit's `sound` and `transpose`, and the effect settings become the
    kit's. The notes, tempo, clock and all automation stay the song's.
    Returns (new song, notes): notes are lines on what may not fit."""
    import copy
    out, notes = copy.deepcopy(song), []
    if "fx" in kit:
        fx = {k: v for k, v in kit["fx"].items() if k not in ("automation", "channel")}
        for k in ("channel", "automation"):
            if k in song.get("fx", {}):
                fx[k] = copy.deepcopy(song["fx"][k])
        out["fx"] = fx
    ktracks = kit.get("track", {})
    for key, tr in out.get("track", {}).items():
        k = ktracks.get(key)
        if not k or "sound" not in k:
            notes.append(f"track {key}: the kit has no sound for it, so it keeps the song's")
            continue
        tr["sound"] = dict(k["sound"])
        if k.get("transpose"):
            tr["transpose"] = k["transpose"]
        else:
            tr.pop("transpose", None)
        auto = sorted(p for p in tr.get("automation", {}) if p not in ("pan", "bend") and not p.endswith("_send"))
        if auto:
            notes.append(f"track {key}: the song automates {', '.join(auto)}, with values set for its own sound")
    return out, notes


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

    fx_curves = []
    if "fx" in song:
        fx = dict(song["fx"])
        fx_ch = fx.pop("channel", 9) - 1
        fx_status = 0xB0 | fx_ch
        for name, points in fx.pop("automation", {}).items():
            cc_number(params.FX, name, "fx.automation")
            fx_curves.append((name, list(automation_points(points, steps, f"fx.automation.{name}"))))
        for name in fx:
            cc_number(params.FX, name, "fx")
        # Like track sounds, the effects start from a known state.
        for name, v in (params.FX_INIT | fx).items():
            setup.append(set_message(fx_ch, params.FX, name, v, f"fx.{name}"))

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
                setup.append(set_message(ch, params.TRACK, name, v, f"{where}.sound.{name}"))
            # Mod wheel, breath and aftertouch at rest, and the bend centred: the
            # sound loaded on the Digitone may have them assigned to something.
            setup += [bytes([0xB0 | ch, 1, 0]), bytes([0xB0 | ch, 2, 0]), bytes([0xD0 | ch, 0]),
                      bend_message(ch, BEND_CENTRE)]

        period = track.get("repeat", steps)
        ranges = track.get("play", [[0, steps]])
        if not isinstance(period, int) or isinstance(period, bool) or period < 1:
            raise SongError(f"{where}: `repeat` must be a whole number of steps")
        if not all(isinstance(r, list) and len(r) == 2 for r in ranges):
            raise SongError(f"{where}: `play` must be a list of [from, to] step ranges")

        transpose = track.get("transpose", 0)
        if not isinstance(transpose, int) or isinstance(transpose, bool):
            raise SongError(f"{where}: `transpose` must be a whole number of semitones")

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
            pitches = [parse_pitch(p) + transpose for p in pitches]
            if not all(0 <= p <= 127 for p in pitches):
                raise SongError(f"{where}: note {n!r} is out of range after `transpose`")
            # Tile the pattern across the song, keeping only the ranges to play.
            for start in range(0, steps, period):
                at = start + step
                if at < steps and any(lo <= at < hi for lo, hi in ranges):
                    notes.append((at, pitches, length, vel))

        curves = []
        automation = dict(track.get("automation", {}))
        bend = automation.pop("bend", None)
        for name, points in automation.items():
            cc_number(params.TRACK, name, f"{where}.automation")
            curves.append((params.NRPN[name], list(automation_points(points, steps, f"{where}.automation.{name}"))))

        # Pitch bend: a curve from -1 to 1 (full bend down to full bend up),
        # with an optional steady vibrato on top.
        bend_pts = breakpoints(bend, f"{where}.automation.bend", -1, 1) if bend else [(0.0, 0.0)]
        vibrato = track.get("vibrato")
        if vibrato is not None:
            if not isinstance(vibrato, dict) or set(vibrato) - {"rate", "depth", "delay", "fade"}:
                raise SongError(f"{where}: `vibrato` takes `rate`, `depth`, `delay` and `fade`")
            rate, depth = vibrato.get("rate"), vibrato.get("depth")
            v_delay, v_fade = vibrato.get("delay", 0), vibrato.get("fade", 0)
            if any(isinstance(x, bool) or not isinstance(x, (int, float)) for x in (rate, v_delay, v_fade)) \
                    or rate <= 0 or v_delay < 0 or v_fade < 0:
                raise SongError(f"{where}: `vibrato` needs a `rate` in Hz; `delay` and `fade` are in steps")
            # depth: one number, or [step, depth] breakpoints like automation
            if isinstance(depth, list):
                depth_pts = breakpoints(depth, f"{where}.vibrato.depth", 0, 1)
            elif isinstance(depth, (int, float)) and not isinstance(depth, bool) and 0 <= depth <= 1:
                depth_pts = [(0.0, float(depth))]
            else:
                raise SongError(f"{where}: vibrato `depth` must be from 0 to 1, or a list of [step, depth] pairs")
            if not depth_pts:
                raise SongError(f"{where}: vibrato `depth` has no points")
            note_starts = sorted({at for at, _, _, _ in notes})
        bends = bend is not None or vibrato is not None
        if bends:
            setup.append(bend_message(ch, BEND_CENTRE))

        for loop in range(loops):
            base = loop * steps
            for step, pitches, length, vel in notes:
                for p in pitches:
                    events.append(((base + step) * step_dur, ON, bytes([0x90 | ch, p, vel])))
                    # A note running past the end of the song is released at the end.
                    off = min(base + step + length, loops * steps)
                    events.append((off * step_dur, OFF, bytes([0x80 | ch, p, 0])))
            for number, points in curves:
                for step, val in points:
                    events.append(((base + step) * step_dur, CC, nrpn_message(ch, number, val)))
            last = None
            for i in range(steps * BEND_RESOLUTION if bends else 0):
                t = (base + i / BEND_RESOLUTION) * step_dur
                step = i / BEND_RESOLUTION
                v = curve_at(bend_pts, step)
                if vibrato:
                    depth = curve_at(depth_pts, step)
                    if v_delay or v_fade:
                        # Each note starts straight; the vibrato comes in after it.
                        k = bisect.bisect_right(note_starts, step)
                        since = step - note_starts[k - 1] if k else 0.0
                        depth *= min(1.0, max(0.0, (since - v_delay) / v_fade if v_fade else float(since >= v_delay)))
                    v += depth * math.sin(2 * math.pi * rate * t)
                val = BEND_CENTRE + int(round(max(-1.0, min(1.0, v)) * 8191))
                if val != last:
                    events.append((t, CC, bend_message(ch, val)))
                    last = val

    for name, points in fx_curves:
        for loop in range(loops):
            last = None
            for step, val in points:
                if name in params.NRPN:
                    msg = nrpn_message(fx_ch, params.NRPN[name], val)
                else:  # the chorus: no working NRPN, so the coarse value by CC
                    msg = bytes([fx_status, params.FX[name], val >> 7])
                if msg != last:
                    events.append(((loop * steps + step) * step_dur, CC, msg))
                    last = msg

    events.sort()
    return setup, events, loops * steps * step_dur


PPQ = 480  # ticks per quarter note in exported MIDI files


def _messages(data):
    """Split a run of bytes into MIDI messages (an NRPN is four control changes)."""
    i = 0
    while i < len(data):
        n = 2 if data[i] & 0xF0 in (0xC0, 0xD0) else 3
        yield bytes(data[i:i + n])
        i += n


def _varlen(n):
    out = [n & 0x7F]
    while n > 0x7F:
        n >>= 7
        out.append(0x80 | n & 0x7F)
    return bytes(reversed(out))


def midi_file(song, notes_only=False, fx=False, title="", bend=False):
    """The song as a Standard MIDI File (format 1): a tempo track, then one
    track per Digitone track, each on its own channel.

    By default a track holds what `play` sends on its channel: the sound (at
    the start), the notes, pitch bend and automation, so that playing the
    file into a Digitone gives the song. notes_only leaves just the notes
    (with their velocities); with bend, their pitch bend (and vibrato) too.
    fx adds one more track with the effects channel's settings and automation."""
    setup, events, duration = build(song)
    bpm = song.get("bpm", 120)
    tick = lambda seconds: round(seconds * bpm / 60 * PPQ)
    fx_ch = song.get("fx", {}).get("channel", 9) - 1
    wanted = {}        # channel -> track name
    for key, track in sorted(song.get("track", {}).items()):
        wanted[track.get("channel", int(key) if key.isdigit() else 0) - 1] = f"Track {key}"
    if fx and "fx" in song and not notes_only:
        wanted[fx_ch] = "FX"
    per = {ch: [] for ch in wanted}                      # channel -> [(tick, message)]
    keep = (0x80, 0x90, 0xE0) if bend else (0x80, 0x90)
    timed = [(0, m) for raw in setup for m in _messages(raw)]
    timed += [(tick(t), m) for t, _, raw in events for m in _messages(raw)]
    for at, m in timed:                                  # already in playing order
        ch = m[0] & 0x0F
        if ch in per and (not notes_only or m[0] & 0xF0 in keep):
            per[ch].append((at, m))

    def chunk(name, items):
        body = b"\x00\xff\x03" + _varlen(len(name.encode())) + name.encode()
        last = 0
        for at, m in items:
            body += _varlen(at - last) + m
            last = at
        body += _varlen(max(0, tick(duration) - last)) + b"\xff\x2f\x00"
        return b"MTrk" + len(body).to_bytes(4, "big") + body

    beats = song.get("beats_per_bar", 4)
    conductor = [(0, b"\xff\x51\x03" + round(60_000_000 / bpm).to_bytes(3, "big")),
                 (0, b"\xff\x58\x04" + bytes([beats, 2, 24, 8]))]
    tracks = [chunk(title or "song", conductor)] + [chunk(wanted[ch], per[ch]) for ch in wanted]
    return b"MThd" + (6).to_bytes(4, "big") + (1).to_bytes(2, "big") + len(tracks).to_bytes(2, "big") \
        + PPQ.to_bytes(2, "big") + b"".join(tracks)


FEEDBACK_LIMIT = 56  # measured: by 70 the delay's echoes grow instead of fading


def feedback_peak(song):
    """Highest delay_feedback the song sets, at the start or by automation."""
    fx = song.get("fx", {})
    values = [fx.get("delay_feedback", 0)]
    values += [v for _, v in fx.get("automation", {}).get("delay_feedback", [])]
    return max(values)


def play(midi, setup, events, duration, start=None):
    """Stream events to the Digitone in real time. Always releases held notes.

    start: time.monotonic() value at which step 0 falls (default: right away).
    """
    for msg in setup:
        midi.send(*msg)
    if start is None:
        start = time.monotonic() + 0.05  # let the sound settle before the first note
    time.sleep(max(0, start - time.monotonic()))
    held, bent = set(), set()
    try:
        for t, order, msg in events:
            delay = start + t - time.monotonic()
            if delay > 0:
                time.sleep(delay)
            midi.send(*msg)
            if msg[0] & 0xF0 == 0xE0:
                bent.add(msg[0] & 0x0F)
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
        for ch in bent:  # never leave a track bent out of tune
            midi.send(*bend_message(ch, BEND_CENTRE))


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
