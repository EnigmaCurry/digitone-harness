"""Compose a long song from sections, and assemble it into one song file.

A Score holds the sounds and a list of sections. Each section has its own
timeline starting at step 0, so it can be written, moved and resized without
touching the others. `Score.song()` puts everything on one absolute timeline
in the format `song.build` plays, and `Score.write()` saves it as TOML.

    import score

    s = score.Score(bpm=124)
    s.sound(1, a_level=60, amp_release=20)
    s.fx(delay_time=23, delay_feedback=40)

    a = s.section("emergence", bars=16)
    a.repeat(1, [(0, "C2", 3, 110), (10, "C2", 2, 90)], every=16)
    a.ramp(1, "filter_freq", to=90, start=0, end=a.steps)   # from wherever it is now

    b = s.section("gravity", bars=32)
    b.note(1, 0, "C2", 8)
    b.set(1, "filter_freq", 60, at=b.bar(17))

    s.write("song.toml")

What the assembler takes care of:

- Automation. The player draws a straight line between breakpoints, so two
  gestures minutes apart would turn into one slow drift. Between gestures the
  assembler adds a point that holds the last value. A gesture can start from
  "wherever the parameter is now", which is how one section inherits the state
  the previous one left. Two gestures for the same parameter may not overlap.
- Notes may start before a section (a pickup) or ring past its end.
- Everything is deterministic: `Score.rng(name)` gives a seeded generator.
"""
import random

import params
import song as songmod


class ScoreError(Exception):
    pass


# The player samples automation this many times per step; a jump is drawn as
# two points this far apart.
EPS = 1 / songmod.AUTOMATION_RESOLUTION
BEND_EPS = 1 / songmod.BEND_RESOLUTION


# ---------------------------------------------------------------- phrases
#
# A phrase is a list of (step, pitch, length) or (step, pitch, length, velocity).
# Pitch is a note name, a MIDI number, or a list of them (a chord).

def _pitches(p):
    return [songmod.parse_pitch(x) for x in p] if isinstance(p, (list, tuple)) else songmod.parse_pitch(p)


def _map_pitch(p, fn):
    p = _pitches(p)
    return [fn(x) for x in p] if isinstance(p, list) else fn(p)


def _note(n):
    if len(n) not in (3, 4):
        raise ScoreError(f"note {n!r} must be (step, pitch, length) or (step, pitch, length, velocity)")
    return (n[0], _pitches(n[1]), n[2], n[3] if len(n) == 4 else 100)


def transpose(phrase, semitones):
    return [(s, _map_pitch(p, lambda x: x + semitones), l, v) for s, p, l, v in map(_note, phrase)]


def shift(phrase, steps):
    """Move a phrase later (or earlier, with a negative number)."""
    return [(s + steps, p, l, v) for s, p, l, v in map(_note, phrase)]


def stretch(phrase, factor):
    """Augmentation (factor 2) or diminution (factor 0.5): times and lengths scale."""
    return [(s * factor, p, l * factor, v) for s, p, l, v in map(_note, phrase)]


def retrograde(phrase, length):
    """The phrase backwards within `length` steps: each note ends where it used to start."""
    return sorted(((length - s - l, p, l, v) for s, p, l, v in map(_note, phrase)), key=lambda n: n[0])


def invert(phrase, axis):
    """Mirror the pitches around `axis` (a note name or number)."""
    a = songmod.parse_pitch(axis)
    return [(s, _map_pitch(p, lambda x: 2 * a - x), l, v) for s, p, l, v in map(_note, phrase)]


def thin(phrase, keep):
    """Keep only some notes: `keep` is a list of indexes, or a function of (index, note)."""
    notes = list(map(_note, phrase))
    if callable(keep):
        return [n for i, n in enumerate(notes) if keep(i, n)]
    return [n for i, n in enumerate(notes) if i in set(keep)]


def accent(phrase, velocities):
    """Give the notes these velocities in turn (the list repeats)."""
    return [(s, p, l, velocities[i % len(velocities)]) for i, (s, p, l, _) in enumerate(map(_note, phrase))]


def scale(phrase, velocity=1.0, length=1.0):
    """Scale all velocities and/or lengths."""
    return [(s, p, l * length, max(1, min(127, round(v * velocity)))) for s, p, l, v in map(_note, phrase)]


# ---------------------------------------------------------------- score

class Section:
    def __init__(self, score, name, start, steps):
        self.score, self.name, self.start, self.steps = score, name, start, steps
        self.bars = steps // score.bar_steps

    @property
    def end(self):
        """Local step at which the section ends (the next one starts)."""
        return self.steps

    def bar(self, n, beat=1, step=0):
        """Local step of bar `n` (counted from 1), optionally a beat and step into it."""
        return (n - 1) * self.score.bar_steps + (beat - 1) * self.score.steps_per_beat + step

    # notes
    def note(self, track, step, pitch, length, velocity=100):
        self.score._add_note(track, self.start + step, pitch, length, velocity, self.name)

    def notes(self, track, phrase, at=0):
        for s, p, l, v in map(_note, phrase):
            self.note(track, at + s, p, l, v)

    def repeat(self, track, phrase, every, start=0, end=None, vary=None):
        """Tile a phrase every `every` steps from `start` up to `end` (default:
        the end of the section).

        `vary(i, phrase)` may return a changed phrase for repetition `i`
        (counted from 0), or None to leave that repetition silent.
        """
        end = self.steps if end is None else end
        if every <= 0:
            raise ScoreError("`every` must be more than 0 steps")
        i, at = 0, start
        while at < end:
            p = phrase if vary is None else vary(i, phrase)
            if p is not None:
                self.notes(track, [n for n in map(_note, p) if at + n[0] < end], at=at)
            i, at = i + 1, at + every

    # automation
    def curve(self, track, param, points):
        """Automation through these (step, value) points, local to the section.
        A value of None means "whatever the parameter is at that moment" and
        is only allowed for the first point."""
        self.score._add_gesture(track, param, [(self.start + s, v) for s, v in points], self.name)

    def ramp(self, track, param, to, start, end, frm=None):
        """Move a parameter to `to` between two steps, from `frm` or from
        wherever it is."""
        self.curve(track, param, [(start, frm), (end, to)])

    def set(self, track, param, value, at=0):
        """Jump to a value at a step and stay there."""
        self.curve(track, param, [(at, value)])

    def bend(self, track, points):
        """Pitch bend from -1 to 1 (2 semitones each way on a cleared track)."""
        self.curve(track, "bend", points)


class Score:
    def __init__(self, bpm, steps_per_beat=4, beats_per_bar=4, clock=True, seed=0, pattern=None):
        self.bpm, self.steps_per_beat, self.beats_per_bar = bpm, steps_per_beat, beats_per_bar
        self.clock, self.seed, self.pattern = clock, seed, pattern
        self.sections = []
        self.tail_bars = 0
        self._sounds = {}      # track -> {param: value}
        self._extra = {}       # track -> other track settings (vibrato, transpose)
        self._fx = {}
        self._notes = {}       # track -> [(step, pitch, length, velocity)]
        self._gestures = {}    # (track, param) -> [(points, section name)]

    @property
    def bar_steps(self):
        return self.steps_per_beat * self.beats_per_bar

    @property
    def steps(self):
        return sum(s.steps for s in self.sections) + self.tail_bars * self.bar_steps

    def seconds(self, steps):
        return steps / self.steps_per_beat * 60 / self.bpm

    def rng(self, name):
        """A random generator that gives the same numbers on every build."""
        return random.Random(f"{self.seed}/{name}")

    # sounds
    def sound(self, track, patch=None, **values):
        """Set the starting sound of a track: a dict (for example a patch) and/or
        named values. Later calls add to earlier ones."""
        self._check_track(track)
        new = dict(patch or {}) | values
        for name in new:
            if name not in params.TRACK:
                raise ScoreError(f"track {track}: unknown sound parameter {name!r}")
        self._sounds.setdefault(track, {}).update(new)

    def fx(self, **values):
        for name in values:
            if name not in params.FX:
                raise ScoreError(f"unknown effect parameter {name!r}")
        self._fx.update(values)

    def vibrato(self, track, rate, depth, delay=0, fade=0):
        """Vibrato for a whole track, as in the song format. `depth` may be a
        list of (absolute step, depth) points."""
        self._check_track(track)
        if isinstance(depth, (list, tuple)):
            depth = [list(p) for p in depth]
        self._extra.setdefault(track, {})["vibrato"] = {"rate": rate, "depth": depth, "delay": delay, "fade": fade}

    def tail(self, bars):
        """Bars of silence after the last section, for the echoes to die away."""
        self.tail_bars = bars

    def section(self, name, bars):
        if any(s.name == name for s in self.sections):
            raise ScoreError(f"there are two sections called {name!r}")
        if not isinstance(bars, int) or bars < 1:
            raise ScoreError(f"section {name!r}: `bars` must be a whole number, 1 or more")
        start = sum(s.steps for s in self.sections)
        sec = Section(self, name, start, bars * self.bar_steps)
        self.sections.append(sec)
        return sec

    # internals
    def _check_track(self, track):
        if track not in (1, 2, 3, 4):
            raise ScoreError(f"track {track!r}: the Digitone has tracks 1 to 4")

    def _add_note(self, track, step, pitch, length, velocity, where):
        self._check_track(track)
        if step < 0:
            raise ScoreError(f"section {where!r}: a note on track {track} starts before the song does")
        if length <= 0 or not 1 <= velocity <= 127:
            raise ScoreError(f"section {where!r}: note at step {step:g} needs length > 0 and velocity 1 to 127")
        self._notes.setdefault(track, []).append((step, _pitches(pitch), length, int(velocity)))

    def _add_gesture(self, track, param, points, where):
        if track != "fx":
            self._check_track(track)
        table = params.FX if track == "fx" else params.TRACK
        if param != "bend" and param not in table:
            raise ScoreError(f"section {where!r}: unknown parameter {param!r} for {track}")
        if param == "bend" and track == "fx":
            raise ScoreError("the effects have no pitch bend")
        points = [(float(s), v) for s, v in points]
        if not points or any(b[0] < a[0] for a, b in zip(points, points[1:])):
            raise ScoreError(f"section {where!r}: automation points for {param!r} must be in time order")
        if any(v is None for _, v in points[1:]):
            raise ScoreError(f"section {where!r}: only the first point of {param!r} may be None (the current value)")
        lo, hi = (-1, 1) if param == "bend" else (0, 127)
        if any(v is not None and not lo <= v <= hi for _, v in points):
            raise ScoreError(f"section {where!r}: values for {param!r} must be from {lo} to {hi}")
        if points[0][0] < 0:
            raise ScoreError(f"section {where!r}: automation for {param!r} starts before the song does")
        self._gestures.setdefault((track, param), []).append((points, where))

    def _initial(self, track, param):
        if param == "bend":
            return 0.0
        if track == "fx":
            return float(self._fx.get(param, params.FX_INIT[param]))
        return float(self._sounds.get(track, {}).get(param, params.INIT[param]))

    def _timeline(self, track, param):
        """One breakpoint list for a parameter, with holds between gestures."""
        eps = BEND_EPS if param == "bend" else EPS
        gestures = sorted(self._gestures[(track, param)], key=lambda g: g[0][0][0])
        current = self._initial(track, param)
        out = [(0.0, current)]
        for points, where in gestures:
            start, first = points[0]
            last = out[-1][0]
            if start < last and len(out) > 1:
                raise ScoreError(f"automation for {param!r} on {track} overlaps: section {where!r} starts a gesture "
                                 f"at step {start:g}, before the previous one ends at step {last:g}")
            first = current if first is None else float(first)
            if start <= eps:                       # at the very start: replace the opening value
                out = [(0.0, first)]
            elif first == current:
                if start > last:
                    out.append((start, current))   # hold, then carry on from the same value
            else:
                if start - eps > last:
                    out.append((start - eps, current))   # hold right up to the jump
                out.append((max(start, last + eps), first))
            for s, v in points[1:]:
                s = max(s, out[-1][0] + eps)       # two points on one step would be a jump: keep them apart
                out.append((s, float(v)))
            current = out[-1][1]
        return out

    # output
    def song(self):
        """The whole score as a song dict, as `song.build` takes it."""
        if not self.sections:
            raise ScoreError("the score has no sections")
        steps = self.steps
        out = {"bpm": self.bpm, "steps": steps, "steps_per_beat": self.steps_per_beat,
               "beats_per_bar": self.beats_per_bar, "loops": 1}
        if self.clock:
            out["clock"] = self.clock
        if self.pattern is not None:
            out["pattern"] = self.pattern
        out["sections"] = [{"name": s.name, "start": s.start, "steps": s.steps} for s in self.sections]

        fx = dict(self._fx)
        fx_auto = {p: self._timeline("fx", p) for (t, p) in self._gestures if t == "fx"}
        if fx_auto:
            fx["automation"] = {p: [list(x) for x in pts] for p, pts in sorted(fx_auto.items())}
        if fx:
            out["fx"] = fx

        tracks = {}
        used = set(self._notes) | set(self._sounds) | {t for t, _ in self._gestures if t != "fx"}
        for t in sorted(used):
            tr = dict(self._extra.get(t, {}))
            notes = sorted(self._notes.get(t, []), key=lambda n: (n[0], str(n[1])))
            for step, _, _, _ in notes:
                if step >= steps:
                    raise ScoreError(f"track {t}: a note starts at step {step:g}, after the song ends at {steps}")
            tr["notes"] = [[s, p, l, v] for s, p, l, v in notes]
            if t in self._sounds:
                tr["sound"] = dict(self._sounds[t])
            auto = {p: [list(x) for x in self._timeline(t, p)] for (tt, p) in sorted(self._gestures, key=str) if tt == t}
            if auto:
                tr["automation"] = auto
            tracks[str(t)] = tr
        out["track"] = tracks
        return out

    def toml(self):
        return to_toml(self.song())

    def write(self, path):
        text = self.toml()
        songmod.build(songmod.tomllib.loads(text))   # fail here, not at play time
        with open(path, "w") as f:
            f.write(text)

    def report(self):
        """Sections with bar numbers and times, the length, and the voice estimate."""
        data = self.song()
        lines = []
        for s in self.sections:
            b0 = s.start // self.bar_steps + 1
            t0, t1 = self.seconds(s.start), self.seconds(s.start + s.steps)
            lines.append(f"{s.name:20s} bars {b0:4d}-{b0 + s.bars - 1:<4d} {int(t0 // 60)}:{t0 % 60:04.1f} - "
                         f"{int(t1 // 60)}:{t1 % 60:04.1f}")
        total = self.seconds(self.steps)
        lines.append(f"length {int(total // 60)}:{total % 60:04.1f} ({self.steps} steps, {self.steps // self.bar_steps} bars)")
        peak, over = songmod.voice_load(data)
        lines.append(f"voices: up to {peak} of {songmod.VOICES}" + (
            f"; over the limit at {len(over)} points, first at bar {int(over[0][0] // self.bar_steps) + 1}" if over else ""))
        if songmod.feedback_peak(data) > songmod.FEEDBACK_LIMIT:
            lines.append(f"warning: delay_feedback reaches {songmod.feedback_peak(data):g} (limit {songmod.FEEDBACK_LIMIT})")
        return "\n".join(lines)


# ---------------------------------------------------------------- TOML

def _num(x):
    if isinstance(x, bool):
        return "true" if x else "false"
    if isinstance(x, int):
        return str(x)
    r = round(float(x), 4)
    return str(int(r)) if r == int(r) else repr(r)


def _val(x):
    if isinstance(x, str):
        return '"' + x.replace("\\", "\\\\").replace('"', '\\"') + '"'
    if isinstance(x, (list, tuple)):
        return "[" + ", ".join(_val(i) for i in x) + "]"
    if isinstance(x, dict):
        return "{" + ", ".join(f"{k} = {_val(v)}" for k, v in x.items()) + "}"
    return _num(x)


def _rows(name, items, per_line):
    """A long list, a few items per line."""
    lines = [f"{name} = ["]
    for i in range(0, len(items), per_line):
        lines.append("  " + ", ".join(_val(x) for x in items[i:i + per_line]) + ",")
    lines.append("]")
    return lines


def to_toml(data):
    """Write a song dict as TOML. Covers what a song file contains, not all of TOML."""
    lines = ["# Generated by score.py: edit the composition's source, not this file."]
    for k, v in data.items():
        if k == "sections":
            lines += _rows("sections", v, 1)
        elif not isinstance(v, dict):
            lines.append(f"{k} = {_val(v)}")
    if "fx" in data:
        fx = dict(data["fx"])
        auto = fx.pop("automation", None)
        lines += ["", "[fx]"] + [f"{k} = {_val(v)}" for k, v in fx.items()]
        if auto:
            lines += ["", "[fx.automation]"]
            for k, pts in auto.items():
                lines += _rows(k, pts, 6)
    for key, tr in data.get("track", {}).items():
        lines += ["", f"[track.{key}]"]
        for k, v in tr.items():
            if k == "notes":
                lines += _rows("notes", v, 4)
            elif not isinstance(v, dict):
                lines.append(f"{k} = {_val(v)}")
        for sub in ("vibrato", "sound"):
            if sub in tr:
                lines += ["", f"[track.{key}.{sub}]"] + [f"{k} = {_val(v)}" for k, v in tr[sub].items()]
        if "automation" in tr:
            lines += ["", f"[track.{key}.automation]"]
            for k, pts in tr["automation"].items():
                lines += _rows(k, pts, 6)
    return "\n".join(lines) + "\n"
