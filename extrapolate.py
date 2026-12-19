#!/usr/bin/env python3
"""Extrapolate a song's stems: write new accompaniment to each track on its own.

A finished song has up to four tracks. Each one becomes the seed of a blind
trial: an agent is given that track alone, without the other three, and writes
new parts for the three tracks it leaves free. Four seeds give twelve new
stems beside the four original ones, all the same length, at the same tempo
and through the same effects, to be combined freely in a DAW.

  extrapolate.py make SONG.toml [--name NAME] [--generations N] [--seeds 1,3]
  extrapolate.py status NAME
  extrapolate.py stems NAME                record the stems that are not recorded yet
  extrapolate.py revise NAME ID "notes"    run a trial again with your notes

and, mostly for the agents:

  extrapolate.py build NAME ID                         seed + accompaniment -> trial.toml, with checks
  extrapolate.py preview NAME ID [--bars A:B] [--only N,N] [--listen]

`make` is `new` followed by `run`, and carries on where it stopped.

Stems are named by where they come from. `1` to `4` are the song's own
tracks. The trial seeded by track 2 is trial `2`, and its new stems are
`2.1`, `2.3` and `2.4`: the last number is the Digitone track a stem plays
on. With `--generations 2` every new stem is a seed in turn: trial `2.3`
gives `2.3.1`, `2.3.2` and `2.3.4`, written to stem `2.3` alone.

Everything is kept in extrapolations/NAME/: `trials/ID/` is one trial's
workspace, `stems/` the recordings with an index, `mixes/` each seed played
together with its three new tracks.

Blind means: the agent of a trial is told what it may read and why, and under
Claude Code the song, the composition it came from, the recordings and the
other trials are denied to its file tools. It is not a sandbox (the agent can
run Python). `--key` gives every trial one thing in common: the pitch classes
the whole song uses.

The agents are Claude Code, or opencode with `--backend opencode`, as in
compose.py.
"""
import argparse
import json
import os
import re
import runpy
import shutil
import statistics
import subprocess
import sys
import time

import compose
import params
import score
import song
from compose import Failed, load_json, read, save_json

ROOT = os.path.dirname(os.path.abspath(__file__))
PROMPT = os.path.join(ROOT, "prompts", "extrapolate", "accompany.md")
MAX_ATTEMPTS = 3
TOOLS = ["Read", "Write", "Edit", "Glob", "Grep", "Bash(./extrapolate.py:*)", "Bash(./digitone.py params)",
         "Bash(./digitone.py analyze:*)", "Bash(python3:*)", "Bash(ls:*)"]
TRACKS = ("1", "2", "3", "4")
# What a trial's agent may not read, besides the rest of this extrapolation.
HIDDEN = ("songs", "compositions", "recordings", "examples", ".claude", ".git")
NAMES = ("C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B")


def rel(path):
    return os.path.relpath(path, ROOT)


def edir(name):
    return os.path.join(ROOT, "extrapolations", name)


def tdir(name, tid):
    return os.path.join(edir(name), "trials", tid)


def state(name):
    st = load_json(os.path.join(edir(name), "state.json"))
    if st is None:
        raise Failed(f"no extrapolation {name!r}: start one with `extrapolate.py make SONG.toml`")
    return st


def save_state(name, st):
    save_json(os.path.join(edir(name), "state.json"), st)


# ---------------------------------------------------------------- stems and their names

def generation(sid):
    """0 for the song's own tracks, 1 for stems written to one of those, ..."""
    return sid.count(".")


def track_of(sid):
    return sid.rsplit(".", 1)[-1]


def free_tracks(tid):
    """The tracks a trial writes: all but its seed's."""
    return [t for t in TRACKS if t != track_of(tid)]


def parent_file(name, sid):
    """The song file a stem is a track of: the source, or the trial that wrote it."""
    if generation(sid) == 0:
        return os.path.join(edir(name), "source.toml")
    return os.path.join(tdir(name, sid.rsplit(".", 1)[0]), "trial.toml")


def check_id(name, tid):
    if not re.fullmatch(r"[1-4](\.[1-4])*", tid) or any(a == b for a, b in zip(tid.split("."), tid.split(".")[1:])):
        raise Failed(f"{tid!r} is not a stem: stems are named like 2 or 2.3 (see `extrapolate.py status {name}`)")
    if generation(tid) and state(name)["trials"].get(tid.rsplit(".", 1)[0]) != "passed":
        raise Failed(f"stem {tid} does not exist yet: trial {tid.rsplit('.', 1)[0]} has not passed")


def originals(name):
    data = song.load(os.path.join(edir(name), "source.toml"))
    return [k for k in TRACKS if data.get("track", {}).get(k, {}).get("notes")]


def stems(name):
    """Every stem there is so far: the originals, and what each passed trial wrote."""
    st = state(name)
    out = originals(name)
    for tid in sorted((t for t, v in st["trials"].items() if v == "passed"), key=lambda t: (generation(t), t)):
        out += [f"{tid}.{k}" for k in free_tracks(tid)]
    return out


def pending(name, generations, seeds=None, skip=()):
    """Trials still to run, earliest generation first: one per stem younger than `generations`."""
    st = state(name)
    out = [s for s in stems(name) if generation(s) < generations and st["trials"].get(s) != "passed"
           and s not in skip and (not seeds or s.split(".")[0] in seeds)]
    return sorted(out, key=lambda s: (generation(s), s))


# ---------------------------------------------------------------- the seed

def flatten(track, steps):
    """A track's notes as they are played: `repeat`, `play` and `transpose` worked out."""
    period, ranges, shift = track.get("repeat", steps), track.get("play", [[0, steps]]), track.get("transpose", 0)
    notes = []
    for n in track.get("notes", []):
        pitch = [song.parse_pitch(p) + shift for p in (n[1] if isinstance(n[1], list) else [n[1]])]
        for start in range(0, steps, period):
            at = start + n[0]
            if at < steps and any(lo <= at < hi for lo, hi in ranges):
                notes.append([at, pitch if len(pitch) > 1 else pitch[0], n[2], n[3] if len(n) == 4 else 100])
    return sorted(notes, key=lambda n: (n[0], str(n[1])))


def usable(data, where):
    """Problems that keep a song from being extrapolated."""
    try:
        song.build(data)
    except song.SongError as e:
        return [f"{where}: {e}"]
    problems = []
    if data.get("loops", 1) != 1:
        problems.append("it loops: write the loops out, so that the song is one pass from start to end")
    if data.get("steps", 16) % song.bar_steps(data):
        problems.append("its length is not a whole number of bars")
    for key, tr in data.get("track", {}).items():
        if key not in TRACKS or tr.get("channel", int(key)) != int(key):
            problems.append(f"track {key}: the tracks must be 1 to 4, each on its own MIDI channel")
        elif tr.get("notes") and "sound" not in tr:
            problems.append(f"track {key} has no `sound` table: it plays whatever is loaded on the Digitone")
    if not any(tr.get("notes") for tr in data.get("track", {}).values()):
        problems.append("no track has any notes")
    return [f"{where}: {p}" for p in problems]


def seed(name, tid):
    """(base, track): the song settings a trial shares with its parent, and its seed track.

    The seed is read from the parent every time, so nothing a trial's agent
    writes can change it."""
    path = parent_file(name, tid)
    try:
        data = song.load(path)
    except OSError:
        raise Failed(f"{rel(path)} does not exist")
    key = track_of(tid)
    tr = data.get("track", {}).get(key)
    if not tr or not tr.get("notes"):
        raise Failed(f"{rel(path)} has no notes on track {key}")
    base = {k: v for k, v in data.items() if k not in ("track", "sections")}
    track = {"notes": flatten(tr, data["steps"])}
    track |= {k: tr[k] for k in ("vibrato", "sound", "automation") if k in tr}
    return base, track


def pitch_name(n):
    return f"{NAMES[n % 12]}{n // 12 - 1}"


def spans(bars):
    """[1, 2, 3, 7] -> '1-3, 7'"""
    out, run = [], []
    for b in sorted(bars) + [None]:
        if run and b == run[-1] + 1:
            run.append(b)
            continue
        if run:
            out.append(str(run[0]) if len(run) == 1 else f"{run[0]}-{run[-1]}")
        run = [b]
    return ", ".join(out)


def curve_line(name, pts, bar):
    values = [v for _, v in pts]
    moving = [(a[0], b[0]) for a, b in zip(pts, pts[1:]) if a[1] != b[1]]
    line = f"- `{name}`: starts at {values[0]:g}, ends at {values[-1]:g}, between {min(values):g} and {max(values):g}"
    if moving:
        line += f"; moving between bar {int(moving[0][0] // bar) + 1} and bar {int(moving[-1][1] // bar) + 1}"
    return line


def pitch_classes(notes):
    """'C 31%, G 20%, ...' by how often each pitch class is struck."""
    count = {}
    for n in notes:
        for p in n[1] if isinstance(n[1], list) else [n[1]]:
            count[p % 12] = count.get(p % 12, 0) + 1
    total = sum(count.values()) or 1
    return ", ".join(f"{NAMES[c]} {100 * k / total:.0f}%" for c, k in sorted(count.items(), key=lambda x: -x[1]))


def digest(base, key, track):
    """A description of the seed for an agent that cannot hear it: what it plays, where, with what sound."""
    bar, steps = song.bar_steps(base), base["steps"]
    bars, secs = steps // bar, steps * song.step_seconds(base)
    notes = track["notes"]
    flat = [(n[0], p, n[2], n[3]) for n in notes for p in (n[1] if isinstance(n[1], list) else [n[1]])]
    out = [f"# The seed: track {key}", "",
           f"{bars} bars of {bar} steps at {base.get('bpm', 120):g} bpm, {int(secs // 60)}:{secs % 60:04.1f} in all. "
           f"Steps are counted from 0, bars from 1: bar N starts at step {bar} x (N - 1).", "",
           "This file is written by `extrapolate.py`. The seed itself is in `seed.toml`.", "",
           "## Sound", "",
           "Where it differs from the plain starting sound (a sine wave):", "",
           ", ".join(f"`{k} = {v:g}`" for k, v in track.get("sound", {}).items() if params.INIT[k] != v) or "(nothing)"]
    if "vibrato" in track:
        out += ["", "Vibrato: " + ", ".join(f"{k} {v}" for k, v in track["vibrato"].items())]
    if track.get("automation"):
        out += ["", "Automated over the song:", ""]
        out += [curve_line(k, [tuple(p) for p in pts], bar) for k, pts in track["automation"].items()]

    fx = dict(base.get("fx", {}))
    auto = fx.pop("automation", {})
    out += ["", "## Effects (shared by all four tracks, and fixed)", "",
            ", ".join(f"`{k} = {v:g}`" for k, v in fx.items()) or "(the harness's starting state)"]
    if auto:
        out += ["", "Automated over the song:", ""] + [curve_line(k, [tuple(p) for p in pts], bar) for k, pts in auto.items()]

    lengths, vels = [n[2] for n in notes], [n[3] for n in notes]
    peak, _ = song.voice_load(base | {"track": {key: track}})
    out += ["", "## Notes", "",
            f"- {len(notes)} notes, from {pitch_name(min(f[1] for f in flat))} to {pitch_name(max(f[1] for f in flat))}; "
            f"at most {max(len(n[1]) if isinstance(n[1], list) else 1 for n in notes)} struck together",
            f"- pitch classes, by how often they are struck: {pitch_classes(notes)}",
            f"- lengths in steps: {min(lengths):g} to {max(lengths):g}, typically {statistics.median(lengths):g}",
            f"- velocities: {min(vels)} to {max(vels)}",
            f"- voices: the seed alone uses up to {peak} of the Digitone's {song.VOICES}"]
    onsets = {}
    for n in notes:
        onsets[n[0] % bar] = onsets.get(n[0] % bar, 0) + 1
    out.append("- where in the bar notes start (step in the bar: how many): "
               + ", ".join(f"{s:g}: {k}" for s, k in sorted(onsets.items(), key=lambda x: -x[1])[:12]))
    sounding = {b for s, _, l, _ in flat for b in range(int(s // bar), min(bars, int((s + l - 1e-9) // bar) + 1))}
    quiet = [b + 1 for b in range(bars) if b not in sounding]
    out.append("- bars in which it holds or strikes no note: " + (spans(quiet) if quiet else "none"))

    group = 4 if bars > 16 else 1
    out += ["", f"## {'Bar by bar' if group == 1 else f'In groups of {group} bars'}", "",
            "| bars | notes struck | pitches |", "|---|---:|---|"]
    for b in range(0, bars, group):
        here = [f for f in flat if b * bar <= f[0] < (b + group) * bar]
        label = str(b + 1) if group == 1 else f"{b + 1}-{min(bars, b + group)}"
        out.append(f"| {label} | {len(here)} | {' '.join(pitch_name(p) for p in sorted({f[1] for f in here}))} |")
    return "\n".join(out) + "\n"


def write_seed(name, tid):
    """Put the seed and its description in the trial's workspace."""
    base, track = seed(name, tid)
    d = tdir(name, tid)
    os.makedirs(os.path.join(d, "previews"), exist_ok=True)
    data = base | {"track": {track_of(tid): track}}
    with open(os.path.join(d, "seed.toml"), "w") as f:
        f.write("# One track of a piece, alone. Written by extrapolate.py: do not edit.\n"
                + score.to_toml(data).split("\n", 1)[1])
    with open(os.path.join(d, "seed.md"), "w") as f:
        f.write(digest(base, track_of(tid), track))


# ---------------------------------------------------------------- building a trial

def build(name, tid):
    """Put the seed and the trial's accompaniment together.

    Returns (score, song dict, problems, notes). The accompaniment may use
    only the free tracks and may not touch the effects: whatever it does to
    the seed's track or the effects is reported and left out."""
    base, track = seed(name, tid)
    key, free = track_of(tid), [int(t) for t in free_tracks(tid)]
    bar = song.bar_steps(base)
    s = score.Score(bpm=base.get("bpm", 120), steps_per_beat=base.get("steps_per_beat", 4),
                    beats_per_bar=base.get("beats_per_bar", 4), clock=False)
    sec = s.section("song", base["steps"] // bar)
    path = os.path.join(tdir(name, tid), "accompaniment.py")
    problems, written = [], os.path.exists(path)
    if written:
        try:
            ns = runpy.run_path(path)
            for fn in ("setup", "compose"):
                if not callable(ns.get(fn)):
                    raise Failed(f"{rel(path)} has no function `{fn}`")
            ns["setup"](s)
            ns["compose"](sec, s)
        except Failed:
            raise
        except Exception as e:
            raise Failed(f"{rel(path)}: {type(e).__name__}: {e}")
    if s._fx or any(t == "fx" for t, _ in s._gestures):
        problems.append("the accompaniment sets or automates the effects. They are shared with the seed and fixed: "
                        "use each track's sends instead")
        s._fx.clear()
    touched = set(s._notes) | set(s._sounds) | set(s._extra) | {t for t, _ in s._gestures if t != "fx"}
    if int(key) in touched:
        problems.append(f"the accompaniment writes to track {key}, which is the seed's: use tracks "
                        + ", ".join(map(str, free)))
    for table in (s._notes, s._sounds, s._extra):
        table.pop(int(key), None)
    for g in [g for g in s._gestures if g[0] in ("fx", int(key))]:
        del s._gestures[g]
    for t in free if written else []:
        if not s._notes.get(t):
            problems.append(f"track {t} plays no notes: each of the three free tracks must become a stem")
        elif t not in s._sounds:
            problems.append(f"track {t} has no sound: call `s.sound({t}, ...)` in `setup`, or it plays whatever "
                            "is loaded on the Digitone")
    try:
        data = s.song()
    except (score.ScoreError, song.SongError) as e:
        raise Failed(f"{rel(path)}: {e}")
    data["track"][key] = track
    data["track"] = dict(sorted(data["track"].items()))
    data = {k: v for k, v in data.items() if k != "track"} | \
        {k: v for k, v in base.items() if k in ("clock", "pattern", "pattern_channel", "fx")} | {"track": data["track"]}
    more, notes = compose.check(name, s, data, ["song"])
    return s, data, problems + more, notes


def write_trial(name, tid):
    s, data, problems, notes = build(name, tid)
    path = os.path.join(tdir(name, tid), "trial.toml")
    with open(path, "w") as f:
        f.write("# Generated by extrapolate.py from the seed and accompaniment.py: do not edit.\n"
                + score.to_toml(data).split("\n", 1)[1])
    return s, data, problems, notes, path


def cmd_build(args):
    check_id(args.name, args.id)
    s, data, problems, notes, path = write_trial(args.name, args.id)
    print(s.report().split("\nvoices:")[0])     # the score's own voice count leaves the seed out
    for t, tr in data["track"].items():
        print(f"track {t}: {len(tr['notes'])} notes" + (" (the seed)" if t == track_of(args.id) else ""))
    for n in notes:
        print(n)
    for p in problems:
        print("PROBLEM:", p)
    print(f"wrote {rel(path)}")
    return 1 if problems else 0


def preview(name, tid, bars=None, only=None, listen=False, lead_in=0):
    """Record and measure a trial, or part of it, or some of its tracks. Returns the report."""
    if not state(name).get("hardware", True):
        raise Failed("this extrapolation runs without hardware: there is nothing to record")
    s, data, problems, notes = build(name, tid)
    label, extra = "full", []
    if only:
        keep = only.split(",")
        if any(k not in data["track"] for k in keep):
            raise Failed(f"--only {only}: the trial has tracks {', '.join(data['track'])}")
        data = data | {"track": {k: v for k, v in data["track"].items() if k in keep}}
        label = "seed" if keep == [track_of(tid)] else "tracks-" + "-".join(keep)
    if bars:
        label = ("" if label == "full" else label + "-") + "bars-" + bars.replace(":", "-")
        extra = ["--bars", bars, "--lead-in", str(lead_in)]
    out = os.path.join(tdir(name, tid), "previews")
    os.makedirs(out, exist_ok=True)
    toml = os.path.join(out, f"{label}.toml")
    with open(toml, "w") as f:
        f.write(score.to_toml(data))
    return compose.record_to(out, toml, label, extra, listen)


def cmd_preview(args):
    check_id(args.name, args.id)
    print(preview(args.name, args.id, args.bars, args.only, args.listen, args.lead_in))


# ---------------------------------------------------------------- running a trial

def hidden(name, tid):
    """Paths a trial's agent must not read: the song and where it came from,
    the recordings, and everything in this extrapolation but its own workspace."""
    out = [h for h in HIDDEN if os.path.exists(os.path.join(ROOT, h))]
    root = os.path.join(ROOT, "extrapolations")
    out += [f"extrapolations/{n}" for n in sorted(os.listdir(root)) if n != name]
    out += [f"extrapolations/{name}/{n}" for n in sorted(os.listdir(edir(name))) if n != "trials"]
    out += [f"extrapolations/{name}/trials/{n}" for n in sorted(os.listdir(os.path.join(edir(name), "trials"))) if n != tid]
    return out


def deny_rules(name, tid):
    rules = []
    for p in hidden(name, tid):
        rules += [f"Read(./{p})", f"Read(./{p}/**)"]
    return rules


def prompt_for(name, tid, feedback):
    st = state(name)
    base, track = seed(name, tid)
    free = free_tracks(tid)
    bar, secs = song.bar_steps(base), base["steps"] * song.step_seconds(base)
    key = ""
    if st.get("key"):
        src = song.load(os.path.join(edir(name), "source.toml"))
        every = [n for tr in src["track"].values() for n in flatten(tr, src["steps"])]
        key = ("\n## One thing every trial is told\n\nSo that stems from different trials can share a key, each "
               "trial is given the pitch classes of the whole piece this track comes from, by how often they are "
               f"struck: {pitch_classes(every)}. Percussion counts too, so read it with the seed in hand.\n")
    values = {
        "name": name, "id": tid, "dir": rel(tdir(name, tid)), "track": track_of(tid),
        "free": f"{free[0]}, {free[1]} and {free[2]}",
        "bars": str(base["steps"] // bar), "length": f"{int(secs // 60)}:{secs % 60:02.0f}",
        "hidden": "\n".join(f"- `{p}`" for p in hidden(name, tid)),
        "key": key,
        "template": ("\n## Where the stems are mixed\n\nEvery stem is mixed in a session that is already set up, "
                     "and a stem on Digitone track N goes on track N of that session, whichever trial wrote it. So "
                     f"each of your tracks ({', '.join(free)}) takes the role its number has there: that is what lets "
                     "a stem of yours stand in for the same track of another trial. Which role each track has is "
                     "fixed; what it plays in that role is yours to decide from the seed. The seed was written "
                     f"for track {track_of(tid)}'s role, though it may have wandered from it. This is the session's "
                     "reference for composers; where it speaks of composing a whole song, read your three tracks.\n\n"
                     + compose.demote(compose.template_text(st["template"]))) if st.get("template") else "",
        "hardware": ("The Digitone is connected. Record previews with `./extrapolate.py preview`. The seed alone has "
                     f"been recorded and measured for you: `{rel(tdir(name, tid))}/previews/seed.txt`."
                     if st.get("hardware", True) else
                     "The Digitone is NOT available in this run: `./extrapolate.py preview` will refuse. "
                     "Work from the score and say plainly that nothing was recorded."),
        "feedback": ("\n## This trial is being run again\n\nThe last attempt did not pass. Your files from it are "
                     "still there. Fix these, and keep what was good:\n\n" + feedback + "\n") if feedback else "",
    }
    text = read(PROMPT)
    for k, v in values.items():
        text = text.replace("{" + k + "}", v)
    return text


def agent(name, tid, label, prompt, model=None):
    """One run of an agent on a trial, with the backend this extrapolation uses."""
    logs = os.path.join(edir(name), "logs")
    os.makedirs(logs, exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    with open(os.path.join(logs, f"{stamp}-{label}.prompt.md"), "w") as f:
        f.write(prompt)
    if state(name).get("backend") == "opencode":
        return compose.opencode(f"{name} {tid}", label, prompt, model, logs, stamp, agent="extrapolate")
    return compose.claude_code(name, label, prompt, model, logs, stamp, deny=deny_rules(name, tid), tools=TOOLS)


def described(name, tid):
    """What the trial's agent said each new track is: {track: {"role", "summary"}}, with problems."""
    path = os.path.join(tdir(name, tid), "tracks.json")
    try:
        info = load_json(path)
    except Failed as e:
        return {}, [str(e)]
    free = free_tracks(tid)
    if not isinstance(info, dict) or any(not isinstance(info.get(t), dict) or not all(
            isinstance(info[t].get(k), str) and info[t][k].strip() for k in ("role", "summary")) for t in free):
        return {}, [f"{rel(path)} must describe tracks {', '.join(free)}: "
                    '{"N": {"role": "a few words", "summary": "a sentence or two"}, ...}']
    return {t: info[t] for t in free}, []


def gate(name, tid, args):
    """Check what a trial produced. Returns a list of problems (empty: passed)."""
    d = tdir(name, tid)
    if not os.path.exists(os.path.join(d, "accompaniment.py")):
        return [f"{rel(d)}/accompaniment.py was not written"]
    try:
        s, data, problems, notes, path = write_trial(name, tid)
    except Failed as e:
        return [f"the trial does not build: {e}"]
    problems += described(name, tid)[1]
    if not os.path.exists(os.path.join(d, "notes.md")) or not read(os.path.join(d, "notes.md")).strip():
        problems.append(f"{rel(d)}/notes.md is missing or empty")
    if not problems and state(name).get("hardware", True):
        print(f"trial {tid}: recording the seed with its new tracks...", flush=True)
        line = next(l for l in preview(name, tid, listen=args.listen).splitlines() if l.startswith("problems:"))
        if "clipping" in line or "flat-topped" in line:
            problems.append("the recording of the whole trial has " + line)
    return problems


def run_trial(name, tid, args):
    """One trial, up to MAX_ATTEMPTS runs of the agent. Returns whether it passed."""
    st = state(name)
    write_seed(name, tid)
    if st.get("hardware", True) and not os.path.exists(os.path.join(tdir(name, tid), "previews", "seed.txt")):
        print(f"trial {tid}: recording the seed alone...", flush=True)
        preview(name, tid, only=track_of(tid), listen=args.listen)
    feedback = st.get("feedback", {}).pop(tid, "")
    # A run that was interrupted after its agent finished (the Digitone went away, say)
    # left a trial that may only need checking: do not pay for the agent again.
    passed = not feedback and os.path.exists(os.path.join(tdir(name, tid), "accompaniment.py")) \
        and not gate(name, tid, args)
    for attempt in range(1, MAX_ATTEMPTS + 1):
        if passed:
            break
        agent(name, tid, f"trial-{tid}" + (f"-try{attempt}" if attempt > 1 else ""),
              prompt_for(name, tid, feedback), args.model)
        problems = gate(name, tid, args)
        if not problems:
            passed = True
            break
        feedback = "\n".join(f"- {p}" for p in problems)
        print(f"trial {tid}: attempt {attempt} did not pass:\n{feedback}", flush=True)
    st = state(name)
    st["trials"][tid] = "passed" if passed else "failed"
    st.setdefault("feedback", {}).pop(tid, None)
    if not passed:
        st["feedback"][tid] = feedback
    save_state(name, st)
    full = os.path.join(tdir(name, tid), "previews", "full.wav")
    if passed and os.path.exists(full):
        os.makedirs(os.path.join(edir(name), "mixes"), exist_ok=True)
        shutil.copy(full, os.path.join(edir(name), "mixes", f"{name}-{tid}.wav"))
    print(f"trial {tid}: {'passed' if passed else f'failed {MAX_ATTEMPTS} times'}", flush=True)
    return passed


def cmd_run(args):
    name = args.name
    st = state(name)
    if getattr(args, "backend", None):
        st["backend"] = args.backend
    if args.no_hardware:
        st["hardware"] = False
    if args.key:
        st["key"] = True
    if getattr(args, "template", None):       # given on the command line: it changes for the trials still to run
        st.pop("template", None)
        if compose.template_text(args.template):
            st["template"] = args.template
    save_state(name, st)
    seeds = args.seeds.split(",") if args.seeds else None
    if seeds and set(seeds) - set(originals(name)):
        raise Failed(f"--seeds {args.seeds}: the song's tracks with notes are {', '.join(originals(name))}")
    failed = []
    while True:
        todo = pending(name, args.generations, seeds, failed)
        if not todo:
            break
        print(f"\ntrial {todo[0]}: new parts for tracks {', '.join(free_tracks(todo[0]))}, written to stem "
              f"{todo[0]} alone ({len(todo)} trial{'s' * (len(todo) > 1)} to go in the generations so far)", flush=True)
        if not run_trial(name, todo[0], args):
            failed.append(todo[0])
    if state(name).get("hardware", True) and not args.no_stems:
        record_stems(name, args.listen)
    write_index(name)
    print()
    print(summary(name))
    if failed:
        raise Failed("failed: trial " + ", ".join(failed) + f". Look at {rel(edir(name))}/trials/, then run again, "
                     f"or `./extrapolate.py revise {name} ID \"notes\"`.")


# ---------------------------------------------------------------- recording the stems

def stem_file(name, sid):
    return os.path.join(edir(name), "stems", f"{name}-{sid}.wav")


STEM_TRIES = 3     # runs of one stem before giving up: the Digitone has dropped off USB mid-recording
STEM_WAIT = 15     # seconds to let it come back


def record_stems(name, listen=False):
    """Record every stem of a passed trial that is not recorded yet.

    Each stem is its own run of `digitone.py stems --sync`, which cuts it by
    its sync click, so stems of separate runs line up as well as stems of
    one. A run that fails costs one stem, not a trial's four, and is tried
    again."""
    st = state(name)
    out = os.path.join(edir(name), "stems")
    for tid in sorted((t for t, v in st["trials"].items() if v == "passed"), key=lambda t: (generation(t), t)):
        want = {k: f"{tid}.{k}" for k in free_tracks(tid)}
        if generation(tid) == 0:
            want[tid] = tid                      # the seed is one of the song's own tracks
        for k, sid in sorted(want.items(), key=lambda x: x[1]):
            if os.path.exists(stem_file(name, sid)):
                continue
            tmp = os.path.join(out, ".recording")
            cmd = [os.path.join(ROOT, "digitone.py"), "stems", os.path.join(tdir(name, tid), "trial.toml"), tmp,
                   "--sync", "--tail", str(st.get("tail", 4)), "--tracks", k] + ([] if listen else ["--no-listen"])
            for attempt in range(1, STEM_TRIES + 1):
                shutil.rmtree(tmp, ignore_errors=True)
                os.makedirs(tmp)
                print(f"recording stem {sid}..." + (f" (try {attempt})" if attempt > 1 else ""), flush=True)
                r = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
                if not r.returncode:
                    break
                why = ((r.stderr or r.stdout).strip().splitlines() or ["no output"])[-1]
                if attempt == STEM_TRIES:
                    write_index(name)
                    raise Failed(f"could not record stem {sid}: {why}\nThe stems recorded so far are kept: "
                                 f"`./extrapolate.py stems {name}` carries on from here.")
                print(f"stem {sid} failed ({why}); trying again in {STEM_WAIT} s", flush=True)
                time.sleep(STEM_WAIT)
            for line in r.stderr.splitlines():
                if line.startswith("warning: no sync click"):
                    print(line, flush=True)
            os.replace(os.path.join(tmp, f"track-{k}.wav"), stem_file(name, sid))
            shutil.rmtree(tmp)
    write_index(name)


def cmd_stems(args):
    record_stems(args.name, args.listen)
    print(summary(args.name))


def write_index(name):
    """stems/index.md: every stem, what it was written to, and what its trial's agent says it is."""
    st = state(name)
    all_stems = stems(name)
    n = len(all_stems)
    lines = [f"# Stems of {name}", "",
             f"{n} stems, all the same length and tempo and through the same effects. Any two can be played "
             f"together: {n * (n - 1) // 2} pairs.", "",
             "A stem's name says where it comes from: `2.3` is on Digitone track 3 and was written to stem `2` "
             "alone, without the other tracks of the song. Stems written in the same trial (`2.1`, `2.3`, `2.4`) "
             "were written together and to the same seed. `mixes/` has each seed with its three new tracks.", "",
             "| stem | file | written to | role | what it is |", "|---|---|---|---|---|"]
    info = {}
    for sid in all_stems:
        if generation(sid) == 0:
            to, role, what = "(the song)", "original", f"track {sid} of the song"
        else:
            tid = sid.rsplit(".", 1)[0]
            info.setdefault(tid, described(name, tid)[0])
            d = info[tid].get(track_of(sid), {})
            to, role, what = f"`{tid}`", d.get("role", ""), " ".join(d.get("summary", "").split())
        f = stem_file(name, sid)
        lines.append(f"| `{sid}` | {os.path.basename(f) if os.path.exists(f) else '(not recorded)'} | {to} | "
                     f"{role.replace('|', '/')} | {what.replace('|', '/')} |")
    os.makedirs(os.path.join(edir(name), "stems"), exist_ok=True)
    with open(os.path.join(edir(name), "stems", "index.md"), "w") as f:
        f.write("\n".join(lines) + "\n")


def summary(name):
    st = state(name)
    all_stems = stems(name)
    done = [s for s in all_stems if os.path.exists(stem_file(name, s))]
    n = len(all_stems)
    lines = []
    for tid in sorted(st["trials"], key=lambda t: (generation(t), t)):
        lines.append(f"trial {tid:10s} {st['trials'][tid]}")
    lines.append(f"{n} stems ({len(originals(name))} of the song, {n - len(originals(name))} new), "
                 f"{n * (n - 1) // 2} pairs; {len(done)} recorded")
    lines.append(f"index: {rel(edir(name))}/stems/index.md")
    return "\n".join(lines)


# ---------------------------------------------------------------- commands

def create(name, path, hardware=True, key=False, template=None):
    try:
        data = song.load(path)
    except (OSError, song.SongError) as e:
        raise Failed(f"{path}: {e}")
    problems = usable(data, path)
    if problems:
        raise Failed("this song cannot be extrapolated:\n" + "\n".join(problems))
    d = edir(name)
    if os.path.exists(d):
        raise Failed(f"{rel(d)} already exists")
    for sub in ("trials", "stems", "logs"):
        os.makedirs(os.path.join(d, sub))
    shutil.copy(path, os.path.join(d, "source.toml"))
    st = {"song": os.path.relpath(os.path.abspath(path), ROOT), "hardware": hardware, "key": key,
          "tail": 4, "trials": {}}
    if compose.template_text(template):
        st["template"] = template
    save_state(name, st)


def cmd_new(args):
    name = args.name or compose.slug(os.path.splitext(os.path.basename(args.song))[0])
    create(name, args.song, not args.no_hardware, args.key, args.template or compose.TEMPLATE)
    print(f"created {rel(edir(name))}. Next: ./extrapolate.py run {name}")


def cmd_make(args):
    name = args.name or compose.slug(os.path.splitext(os.path.basename(args.song))[0])
    if os.path.exists(edir(name)):
        print(f"carrying on with {rel(edir(name))}")
    else:
        create(name, args.song, not args.no_hardware, args.key, args.template or compose.TEMPLATE)
        print(f"created {rel(edir(name))}")
    args.name = name
    cmd_run(args)


def cmd_status(args):
    st = state(args.name)
    print(f"song: {st['song']}; hardware: {'yes' if st.get('hardware', True) else 'no'}")
    for tid in pending(args.name, 1):
        if tid not in st["trials"]:
            print(f"trial {tid:10s} to do")
    print(summary(args.name))


def cmd_revise(args):
    name, tid = args.name, args.id
    st = state(name)
    if tid not in st["trials"]:
        raise Failed(f"no trial {tid!r} has run: the trials are {', '.join(sorted(st['trials'])) or '(none)'}")
    later = sorted(t for t in st["trials"] if t.startswith(tid + "."))
    if later:
        raise Failed(f"trial {tid}'s stems are the seeds of trial {', '.join(later)}: changing it would leave those "
                     f"written to music that is gone. Remove them first (their folders under {rel(edir(name))}/trials/ "
                     "and their entries in state.json).")
    st["trials"].pop(tid)
    st.setdefault("feedback", {})[tid] = "- from the person who listened: " + args.notes
    save_state(name, st)
    for k in free_tracks(tid):                    # their recordings are of the music being replaced
        if os.path.exists(stem_file(name, f"{tid}.{k}")):
            os.remove(stem_file(name, f"{tid}.{k}"))
    print(f"trial {tid} will run again with your notes. Next: ./extrapolate.py run {name}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def template_option(s):
        s.add_argument("--template",
                       help="the mixing session whose track roles the new parts take: a name in prompts/templates/, "
                            f"a file, or `none` (default for a new extrapolation: {compose.TEMPLATE}). Remembered")

    def run_options(s):
        s.add_argument("--generations", type=int, default=1,
                       help="1 (default): new parts to each track of the song. 2: also to each of those new parts, ...")
        s.add_argument("--seeds", metavar="N,N", help="only these tracks of the song, and what grows from them")
        s.add_argument("--key", action="store_true",
                       help="tell every trial the pitch classes the whole song uses (otherwise a trial knows only its seed)")
        template_option(s)
        s.add_argument("--no-hardware", action="store_true", help="work from the score alone; record nothing")
        s.add_argument("--no-stems", action="store_true", help="do not record the stems when the trials are done")
        s.add_argument("--listen", action="store_true", help="play recordings through the computer as they are made")
        s.add_argument("--model", help="model for this run (opencode: PROVIDER/MODEL)")
        s.add_argument("--backend", choices=compose.BACKENDS,
                       help="which program runs the agents: Claude Code (default) or opencode. Remembered")
    s = sub.add_parser("make", help="from a song to its extrapolated stems, unattended")
    s.add_argument("song")
    s.add_argument("--name", help="folder name under extrapolations/ (default: the song file's name)")
    run_options(s)
    s.set_defaults(fn=cmd_make)
    s = sub.add_parser("new")
    s.add_argument("song")
    s.add_argument("--name")
    s.add_argument("--key", action="store_true")
    template_option(s)
    s.add_argument("--no-hardware", action="store_true")
    s.set_defaults(fn=cmd_new)
    s = sub.add_parser("run")
    s.add_argument("name")
    run_options(s)
    s.set_defaults(fn=cmd_run)
    s = sub.add_parser("status")
    s.add_argument("name")
    s.set_defaults(fn=cmd_status)
    s = sub.add_parser("stems", help="record the stems that are not recorded yet")
    s.add_argument("name")
    s.add_argument("--listen", action="store_true")
    s.set_defaults(fn=cmd_stems)
    s = sub.add_parser("revise")
    s.add_argument("name")
    s.add_argument("id")
    s.add_argument("notes")
    s.set_defaults(fn=cmd_revise)
    s = sub.add_parser("build")
    s.add_argument("name")
    s.add_argument("id")
    s.set_defaults(fn=cmd_build)
    s = sub.add_parser("preview")
    s.add_argument("name")
    s.add_argument("id")
    s.add_argument("--bars", metavar="A:B")
    s.add_argument("--only", metavar="N,N", help="play only these tracks of the trial")
    s.add_argument("--lead-in", type=int, default=0)
    s.add_argument("--listen", action="store_true", help="also play it through the computer")
    s.set_defaults(fn=cmd_preview)
    args = ap.parse_args()
    try:
        sys.exit(args.fn(args) or 0)
    except Failed as e:
        sys.exit(f"extrapolate.py: {e}")


if __name__ == "__main__":
    main()
