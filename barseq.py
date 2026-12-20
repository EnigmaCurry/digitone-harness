#!/usr/bin/env python3
"""Write a sequence one bar at a time: an LLM writes a bar, you hear it on the
Digitone, and you approve it or have it written again, with or without a note
on what to change. After N approvals the sequence is N bars long.

  barseq.py new NAME "idea" [--bars 8] [--bpm 110] [--sounds SONG.toml] [--roles "1=lead,2=bass"]
  barseq.py run NAME                 the interactive loop: write, listen, approve or redo
  barseq.py status NAME              the bars so far and the bar waiting for a verdict

The steps of the loop, one command each (for scripts, or for working without the loop):

  barseq.py gen NAME ["steer"]       write the next bar (again, if one is waiting)
  barseq.py play NAME [--lead-in 1 | --loop 4 | --all | --bars A:B]
  barseq.py approve NAME             keep the waiting bar
  barseq.py undo NAME                take the last kept bar back, to redo it

Everything is kept in sequences/NAME/: seq.json (the idea, the sounds and the
bars), song.toml (the kept bars, rewritten at each approval, for `digitone.py
play` and `export`) and logs/ (every prompt and answer).

Backends: `claude` (default: Claude Code with no tools), `opencode` (its
configured model, or --model PROVIDER/MODEL), or `http` (any OpenAI-compatible
/v1/chat/completions server, such as llama.cpp: --url http://HOST:PORT/v1, or
$BARSEQ_URL; $OPENAI_API_KEY is sent if set). The choice is remembered.
"""
import argparse
import json
import os
import re
import shlex
import string
import subprocess
import sys
import tempfile
import time
import tomllib
import urllib.error
import urllib.request

import params
import score
import song

ROOT = os.path.dirname(os.path.abspath(__file__))
PROMPT = os.path.join(ROOT, "prompts", "barseq", "bar.md")
ATTEMPTS = 3            # answers asked for before giving up on one bar
TIMEOUT = 10 * 60       # seconds for one answer
HISTORY = 8             # earlier bars shown to the LLM in full
BACKENDS = ("claude", "opencode", "http")
DEFAULT_ROLES = {"1": "lead", "2": "bass", "3": "chords or pad", "4": "percussion"}
AUTOMATION_NAMES = ("filter_freq", "filter_reso", "volume", "pan", "drive", "a_level", "b_level",
                    "harmonics", "feedback", "mix", "amp_release", "delay_send", "reverb_send")
STEP_NAMES = {1: "quarter", 2: "8th", 3: "8th-triplet", 4: "16th", 6: "16th-triplet", 8: "32nd"}
NOTE_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


class BarError(Exception):
    pass


# ---------------------------------------------------------------- state

def sdir(name):
    return os.path.join(ROOT, "sequences", name)


def load(name):
    path = os.path.join(sdir(name), "seq.json")
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        sys.exit(f"no sequence called {name!r} (make one with `barseq.py new {name} \"idea\"`)")


def save(name, st):
    path = os.path.join(sdir(name), "seq.json")
    with open(path + ".tmp", "w") as f:
        json.dump(st, f, indent=1)
        f.write("\n")
    os.replace(path + ".tmp", path)


def per_bar(st):
    return st["steps_per_beat"] * st["beats_per_bar"]


def track_comments(text):
    """The comment line just above each `[track.N]` of a song file: what the
    track is, in the song's own words ("# Lead: a glassy bell-like voice.")."""
    out = {}
    for m in re.finditer(r"^#\s*(.+)\n\[track\.(\d+)\]", text, re.M):
        out[m.group(2)] = re.split(r"(?<=\.)\s", m.group(1).strip())[0]   # the first sentence
    return out


def header_from(path):
    """Tempo, effects and track sounds of a song file: everything but its notes."""
    with open(path) as f:
        text = f.read()
    data = tomllib.loads(text)
    head = {k: data[k] for k in ("bpm", "clock", "steps_per_beat", "beats_per_bar", "pattern",
                                 "pattern_channel") if k in data}
    if "fx" in data:
        head["fx"] = {k: v for k, v in data["fx"].items() if k != "automation"}
    tracks = {}
    for key, tr in data.get("track", {}).items():
        keep = {k: tr[k] for k in ("channel", "transpose", "sound", "vibrato") if k in tr}
        if keep:
            tracks[key] = keep
    head["track"] = tracks
    return head, track_comments(text)


def parse_roles(text):
    """'1=lead, 2=bass' -> {'1': 'lead', '2': 'bass'}"""
    out = {}
    for part in text.split(","):
        key, eq, role = part.partition("=")
        if not eq or not key.strip().isdigit() or not 1 <= int(key) <= 16:
            sys.exit(f"--roles: {part.strip()!r} should be TRACK=ROLE, like 2=bass")
        out[str(int(key))] = role.strip()
    return out


# ---------------------------------------------------------------- bars

def check_bar(st, bar):
    """Check one bar as the LLM wrote it; return it cleaned up. Raises BarError."""
    if not isinstance(bar, dict):
        raise BarError("the answer is not a JSON object")
    n = per_bar(st)
    tracks = st["roles"]
    out = {"notes": {}, "automation": {}, "comment": str(bar.get("comment", "")).strip()[:200]}
    notes = bar.get("notes", {})
    if not isinstance(notes, dict):
        raise BarError("`notes` must be an object with a list of notes per track")
    for key, ns in notes.items():
        key = str(key)
        if key not in tracks:
            raise BarError(f"there is no track {key}: use {', '.join(tracks)}")
        if not isinstance(ns, list):
            raise BarError(f"track {key}: notes must be a list")
        clean = []
        for note in ns:
            if not isinstance(note, list) or len(note) not in (3, 4):
                raise BarError(f"track {key}: {note!r} should be [step, pitch, length, velocity]")
            step, pitch, length = note[:3]
            vel = note[3] if len(note) == 4 else 100
            for what, v in (("step", step), ("length", length), ("velocity", vel)):
                if isinstance(v, bool) or not isinstance(v, (int, float)):
                    raise BarError(f"track {key}: {note!r}: {what} must be a number")
            if not 0 <= step < n:
                raise BarError(f"track {key}: {note!r}: step must be from 0 to {n - 1} (a bar is {n} steps)")
            if not 0 < length <= 4 * n:
                raise BarError(f"track {key}: {note!r}: length must be above 0 and at most {4 * n} steps")
            if not 1 <= vel <= 127:
                raise BarError(f"track {key}: {note!r}: velocity must be from 1 to 127")
            try:
                for p in (pitch if isinstance(pitch, list) else [pitch]):
                    song.parse_pitch(p)
            except song.SongError as e:
                raise BarError(f"track {key}: {e}")
            if isinstance(pitch, list) and not pitch:
                raise BarError(f"track {key}: {note!r}: an empty chord")
            clean.append([step, pitch, length, int(vel)])
        if clean:
            out["notes"][key] = sorted(clean, key=lambda x: x[0])
    auto = bar.get("automation") or {}
    if not isinstance(auto, dict):
        raise BarError("`automation` must be an object: track -> parameter -> [[step, value], ...]")
    for key, table in auto.items():
        key = str(key)
        if key not in tracks:
            raise BarError(f"automation: there is no track {key}")
        if not isinstance(table, dict):
            raise BarError(f"automation of track {key} must be an object of parameter -> points")
        for name, pts in table.items():
            if name not in params.TRACK:
                raise BarError(f"automation: unknown parameter {name!r} (use names like {', '.join(AUTOMATION_NAMES[:5])})")
            try:
                pts = song.breakpoints(pts, f"automation.{key}.{name}", 0, 127)
            except song.SongError as e:
                raise BarError(str(e))
            if not pts or not all(0 <= s <= n for s, _ in pts):
                raise BarError(f"automation.{key}.{name}: steps must be from 0 to {n}")
            out["automation"].setdefault(key, {})[name] = [[s, v] for s, v in pts]
    if not out["notes"] and not out["automation"]:
        raise BarError("the bar is empty: no notes on any track")
    return out


def parse_answer(text):
    """The JSON object in an LLM's answer, which may come with a code fence or
    words around it."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.S)
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end < start:
        raise BarError("the answer has no JSON object in it")
    try:
        return json.loads(text[start:end + 1])
    except ValueError as e:
        raise BarError(f"the answer is not valid JSON: {e}")


def assemble(st, bars, loops=1):
    """A song dict, as `song.build` takes it, of these bars one after another."""
    n = per_bar(st)
    head = st.get("header", {})
    data = {"bpm": st["bpm"], "steps": n * len(bars), "steps_per_beat": st["steps_per_beat"],
            "beats_per_bar": st["beats_per_bar"], "loops": loops}
    for k in ("clock", "pattern", "pattern_channel"):
        if k in head:
            data[k] = head[k]
    if head.get("fx"):
        data["fx"] = dict(head["fx"])
    tracks = {}
    for key in st["roles"]:
        tr = json.loads(json.dumps(head.get("track", {}).get(key, {})))
        notes, auto = [], {}
        for i, bar in enumerate(bars):
            off = i * n
            notes += [[s + off, p, l, v] for s, p, l, v in bar["notes"].get(key, [])]
            for name, pts in bar.get("automation", {}).get(key, {}).items():
                # A point on the bar line belongs to this bar: keep it just
                # before the next bar's first point, so a jump goes the right way.
                auto.setdefault(name, []).extend([round(min(s, n - 0.01) + off, 3), v] for s, v in pts)
        tr["notes"] = notes
        if auto:
            tr["automation"] = auto
        tracks[key] = tr
    data["track"] = tracks
    return data


def write_song(name, st):
    """song.toml: the kept bars, ready for `digitone.py play` or `export`."""
    path = os.path.join(sdir(name), "song.toml")
    if not st["bars"]:
        if os.path.exists(path):
            os.remove(path)
        return None
    text = score.to_toml(assemble(st, st["bars"]))
    text = text.replace("# Generated by score.py: edit the composition's source, not this file.",
                        f"# Generated by barseq.py from sequences/{name}/seq.json: {len(st['bars'])} bars.")
    song.build(tomllib.loads(text))
    with open(path, "w") as f:
        f.write(text)
    return path


def pitch_name(p):
    n = song.parse_pitch(p)
    return f"{NOTE_NAMES[n % 12]}{n // 12 - 1}"


def grid(st, bar, indent="  "):
    """A bar as a step grid, one row per track: the note at each onset, '-'
    while it is held, '.' when nothing sounds."""
    n = per_bar(st)
    rows = {}
    for key in st["roles"]:
        cells = ["." for _ in range(n)]
        for s, p, l, v in bar["notes"].get(key, []):
            i = int(s)
            if isinstance(p, list):
                label = pitch_name(p[0]) + (f"+{len(p) - 1}" if len(p) > 1 else "")
            else:
                label = pitch_name(p)
            cells[i] = label
            for j in range(i + 1, min(n, int(s + l + 0.999))):
                if cells[j] == ".":
                    cells[j] = "-"
        rows[key] = cells
    width = max([3] + [len(c) for cells in rows.values() for c in cells]) + 1
    lines = []
    beat = "".join(("|" if i % st["steps_per_beat"] == 0 else " ") + " " * (width - 1) for i in range(n))
    lines.append(f"{indent}{'':12s}{beat}")
    for key, role in st["roles"].items():
        row = "".join(c.ljust(width) for c in rows[key])
        short = re.split(r"[:,.;(]", role)[0].strip()[:9]
        lines.append(f"{indent}{key} {short:9s} {row.rstrip()}")
        for name, pts in bar.get("automation", {}).get(key, {}).items():
            desc = " ".join(f"{s:g}:{v:g}" for s, v in pts)
            lines.append(f"{indent}{'':12s}~ {name} {desc}")
    if bar.get("comment"):
        lines.append(f"{indent}\"{bar['comment']}\"")
    return "\n".join(lines)


# ---------------------------------------------------------------- the prompt

def compact(bar):
    """A bar as one line of JSON, without the comment."""
    out = {"notes": bar["notes"]}
    if bar.get("automation"):
        out["automation"] = bar["automation"]
    return json.dumps(out, separators=(",", ":"))


def prompt(st, steer=""):
    n = per_bar(st)
    head = st.get("header", {}).get("track", {})
    tracks = []
    for key, role in st["roles"].items():
        line = f"- Track {key}: {role}"
        if head.get(key, {}).get("transpose"):
            line += f" (sounds {head[key]['transpose']:+d} semitones from the written pitch)"
        tracks.append(line)
    bars = st["bars"]
    if not bars:
        history = "None yet: this is the first bar. Set up the key, groove and sound of the piece."
    else:
        shown = bars[-HISTORY:]
        first = len(bars) - len(shown) + 1
        history = (f"{len(bars) - len(shown)} earlier bars are not shown.\n\n" if first > 1 else "")
        history += "\n".join(f"Bar {first + i}: {compact(b)}" + (f"  ({b['comment']})" if b.get("comment") else "")
                             for i, b in enumerate(shown))
    direction = []
    target = st.get("target")
    number = len(bars) + 1
    if target:
        if number == target:
            direction.append(f"This is the last bar of {target}: bring the sequence to an end, or "
                             f"back round to the start so that it loops.")
        else:
            direction.append(f"Bar {number} of {target}.")
    rejected = st.get("rejected", [])[-2:]
    if rejected:
        direction.append("These attempts at this bar were turned down. Write something different:")
        direction += [f"- {compact(b)}" + (f"  (note given: {b['steer']})" if b.get("steer") else "")
                      for b in rejected]
    if steer:
        direction.append(f"What the listener asks for in this bar: {steer}")
    if not direction:
        direction.append("Continue the piece.")
    return string.Template(open(PROMPT).read()).substitute(
        idea=st["idea"], bpm=f"{st['bpm']:g}", beats_per_bar=st["beats_per_bar"],
        steps_per_beat=st["steps_per_beat"], bar_steps=n, last_step=n - 1,
        step_name=STEP_NAMES.get(st["steps_per_beat"], f"1/{st['steps_per_beat']} beat"),
        bar_number=number, of_target=f" of {target}" if target else "",
        tracks="\n".join(tracks), history=history, direction="\n".join(direction),
        automation_names=", ".join(AUTOMATION_NAMES))


# ---------------------------------------------------------------- asking the LLM

def ask(st, text, name, label):
    """One answer from the sequence's backend, as text."""
    logs = os.path.join(sdir(name), "logs")
    os.makedirs(logs, exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    with open(os.path.join(logs, f"{stamp}-{label}.prompt.md"), "w") as f:
        f.write(text)
    backend, model = st.get("backend", "claude"), st.get("model")
    if backend == "http":
        answer = ask_http(st, text, model)
    elif backend == "opencode":
        import compose
        try:
            answer = compose.opencode(name, label, text, model, logs, stamp, agent="barseq")
        except compose.Failed as e:
            raise BarError(str(e))
    else:
        answer = ask_claude(text, model)
    with open(os.path.join(logs, f"{stamp}-{label}.answer.txt"), "w") as f:
        f.write(answer)
    return answer


def ask_claude(text, model):
    cmd = ["claude", "-p", "--tools", "", "--output-format", "json"]
    if model:
        cmd += ["--model", model]
    try:
        r = subprocess.run(cmd, input=text, capture_output=True, text=True, cwd=ROOT, timeout=TIMEOUT)
    except FileNotFoundError:
        raise BarError("claude is not installed (or not on PATH)")
    except subprocess.TimeoutExpired:
        raise BarError(f"Claude Code did not answer in {TIMEOUT // 60} minutes")
    try:
        out = json.loads(r.stdout)
    except ValueError:
        raise BarError(f"Claude Code failed: {(r.stderr or r.stdout).strip()[-400:]}")
    if out.get("is_error"):
        raise BarError(f"Claude Code reported an error: {str(out.get('result'))[-400:]}")
    return out.get("result", "")


def ask_http(st, text, model):
    url = (st.get("url") or os.environ.get("BARSEQ_URL") or "").rstrip("/")
    if not url:
        raise BarError("the http backend needs --url http://HOST:PORT/v1 (or $BARSEQ_URL)")
    body = {"messages": [{"role": "user", "content": text}], "temperature": 0.9}
    if model:
        body["model"] = model
    headers = {"Content-Type": "application/json"}
    if os.environ.get("OPENAI_API_KEY"):
        headers["Authorization"] = f"Bearer {os.environ['OPENAI_API_KEY']}"
    req = urllib.request.Request(url + "/chat/completions", data=json.dumps(body).encode(), headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            out = json.load(r)
    except (urllib.error.URLError, OSError, ValueError) as e:
        raise BarError(f"{url}: {e}")
    try:
        return out["choices"][0]["message"]["content"] or ""
    except (KeyError, IndexError, TypeError):
        raise BarError(f"{url}: unexpected answer {json.dumps(out)[:300]}")


def generate(name, st, steer=""):
    """Write the next bar; it becomes the bar waiting for a verdict. Each
    unusable answer is sent back with what was wrong, up to ATTEMPTS times."""
    # Asking again turns the waiting bar down, once there is a new one.
    old = st.get("candidate")
    base = prompt(dict(st, rejected=st.get("rejected", []) + [old]) if old else st, steer)
    text, label = base, f"bar{len(st['bars']) + 1:03d}"
    t = time.time()
    for attempt in range(1, ATTEMPTS + 1):
        answer = ask(st, text, name, label)
        try:
            bar = check_bar(st, parse_answer(answer))
            data = assemble(st, st["bars"][-1:] + [bar])
            song.build(data)
            peak, over = song.voice_load(data)
            if over and attempt < ATTEMPTS:
                first = over[0][0] - (per_bar(st) if len(st["bars"]) else 0)
                raise BarError(f"up to {peak} notes sound at once (counting releases), first at step "
                               f"{max(0, first):g}, but the Digitone has {song.VOICES} voices: use fewer "
                               f"or shorter notes, smaller chords, or fewer overlapping tracks")
        except (BarError, song.SongError) as e:
            print(f"  attempt {attempt}: {e}", file=sys.stderr)
            text = (base + f"\n\n## Your last answer could not be used\n\n{answer.strip()[:3000]}\n\n"
                    f"The problem: {e}\nAnswer again, with only the JSON object.")
            continue
        peak, over = song.voice_load(assemble(st, [bar]))
        if over:
            print(f"  warning: up to {peak} voices at once; the Digitone has {song.VOICES}", file=sys.stderr)
        bar["steer"] = steer
        if old:
            st.setdefault("rejected", []).append(old)
        st["candidate"] = bar
        save(name, st)
        print(f"  written in {time.time() - t:.0f} s", file=sys.stderr)
        return bar
    raise BarError(f"no usable bar after {ATTEMPTS} answers (see sequences/{name}/logs/)")


def approve(name, st):
    bar = st.get("candidate")
    if not bar:
        raise BarError("no bar is waiting: write one first")
    bar["approved"] = time.strftime("%Y-%m-%d %H:%M:%S")
    st["bars"].append(bar)
    st["candidate"], st["rejected"] = None, []
    save(name, st)
    write_song(name, st)
    return len(st["bars"])


def undo(name, st):
    if not st["bars"]:
        raise BarError("no bars have been kept yet")
    bar = st["bars"].pop()
    bar.pop("approved", None)
    st["candidate"], st["rejected"] = bar, []
    save(name, st)
    write_song(name, st)
    return bar


# ---------------------------------------------------------------- listening

class Player:
    """The Digitone, opened at the first audition and kept open, so that a
    song with a clock waits for the tempo to settle only once."""

    def __init__(self, listen=True, dry=False):
        self.listen, self.dry = listen, dry
        self.midi = self.monitor = self.clock = None

    def play(self, data, label=""):
        setup, events, duration = song.build(data)
        print(f"  playing {label}({duration:.1f} s, Ctrl-C stops)", file=sys.stderr)
        if self.dry:
            print(song.describe(setup, events, duration))
            return
        import digitone
        if self.midi is None:
            self.midi = digitone.Midi()      # exits with a message if there is no Digitone
            self.monitor = digitone.Monitor(self.midi.card, self.listen)
            digitone.select_pattern(self.midi, data)
            self.clock, setup = digitone.start_clock(self.midi, data, setup)
        try:
            song.play(self.midi, setup, events, duration)
        except KeyboardInterrupt:
            print("  stopped", file=sys.stderr)

    def close(self):
        if self.midi is None:
            return
        if self.monitor:
            self.monitor.stop(1.0)
        if self.clock:
            self.clock.stop()
        os.close(self.midi.fd)
        self.midi = None


def audition(player, st, mode="lead", lead_in=1, loops=4, bars=None):
    """Play the waiting bar: after `lead_in` kept bars ("lead"), alone `loops`
    times ("loop"), at the end of everything kept ("all"); or kept bars A:B."""
    cand, kept = st.get("candidate"), st["bars"]
    if bars:
        a, _, b = bars.partition(":")
        a, b = int(a or 1), int(b or len(kept))
        if not 1 <= a <= b <= len(kept):
            raise BarError(f"bars {bars}: there are {len(kept)} kept bars")
        return player.play(assemble(st, kept[a - 1:b]), f"bars {a} to {b} ")
    if not cand:
        if not kept:
            raise BarError("nothing to play yet")
        return player.play(assemble(st, kept), f"all {len(kept)} bars ")
    number = len(kept) + 1
    if mode == "loop":
        return player.play(assemble(st, [cand], loops=loops), f"bar {number} x{loops} ")
    if mode == "all":
        return player.play(assemble(st, kept + [cand]), f"bars 1 to {number} ")
    before = kept[-lead_in:] if lead_in else []
    label = f"bars {number - len(before)} to {number} " if before else f"bar {number} "
    return player.play(assemble(st, before + [cand]), label)


# ---------------------------------------------------------------- commands

def cmd_new(args):
    d = sdir(args.name)
    if os.path.exists(os.path.join(d, "seq.json")):
        sys.exit(f"sequences/{args.name} already exists")
    try:
        head, comments = header_from(args.sounds) if args.sounds else ({"track": {}}, {})
    except FileNotFoundError:
        songs = ", ".join(sorted(f for f in os.listdir(os.path.join(ROOT, "songs")) if f.endswith(".toml")))
        sys.exit(f"--sounds: no such file {args.sounds} (songs/ has {songs}). Leave --sounds out to "
                 f"keep the sounds loaded on the Digitone.")
    except (OSError, tomllib.TOMLDecodeError) as e:
        sys.exit(f"--sounds {args.sounds}: {e}")
    if args.roles:
        roles = parse_roles(args.roles)
    elif head["track"]:
        roles = {k: comments.get(k, f"track {k}") for k in sorted(head["track"], key=int)}
    else:
        roles = dict(DEFAULT_ROLES)
    st = {"idea": args.idea, "target": args.bars, "roles": roles, "header": head,
          "bpm": args.bpm or head.get("bpm", 120),
          "steps_per_beat": head.get("steps_per_beat", 4), "beats_per_bar": head.get("beats_per_bar", 4),
          "bars": [], "candidate": None, "rejected": [], "backend": args.backend or "claude"}
    for k in ("model", "url"):
        if getattr(args, k):
            st[k] = getattr(args, k)
    if args.clock:
        st["header"]["clock"] = True
    os.makedirs(d, exist_ok=True)
    save(args.name, st)
    print(f"sequences/{args.name}: {st['target'] or 'open-ended'} bars at {st['bpm']:g} bpm, "
          f"written by {st['backend']}")
    for k, r in roles.items():
        print(f"  track {k}: {r}")
    if not args.roles:
        where = f"the comments in {args.sounds}" if head["track"] else "the defaults"
        print(f"(roles from {where}; --roles \"1=lead,2=bass,...\" sets them)")
    print(f"next: ./barseq.py run {args.name}")


def set_backend(st, args):
    for k in ("backend", "model", "url"):
        if getattr(args, k, None):
            st[k] = getattr(args, k)


def cmd_status(args):
    st = load(args.name)
    print(f"{args.name}: {st['idea']}")
    print(f"{len(st['bars'])} of {st.get('target') or '?'} bars kept, {st['bpm']:g} bpm, "
          f"written by {st.get('backend', 'claude')}{' / ' + st['model'] if st.get('model') else ''}")
    for i, bar in enumerate(st["bars"]):
        print(f"\nbar {i + 1}" + (f"  (note: {bar['steer']})" if bar.get("steer") else ""))
        print(grid(st, bar))
    if st.get("candidate"):
        print(f"\nwaiting: bar {len(st['bars']) + 1}, {len(st.get('rejected', []))} turned down before it")
        print(grid(st, st["candidate"]))


def cmd_gen(args):
    st = load(args.name)
    set_backend(st, args)
    try:
        bar = generate(args.name, st, args.steer or "")
    except BarError as e:
        sys.exit(str(e))
    print(f"bar {len(st['bars']) + 1}:")
    print(grid(st, bar))


def cmd_approve(args):
    st = load(args.name)
    try:
        n = approve(args.name, st)
    except BarError as e:
        sys.exit(str(e))
    print(f"kept bar {n}; sequences/{args.name}/song.toml is {n} bars")


def cmd_undo(args):
    st = load(args.name)
    try:
        undo(args.name, st)
    except BarError as e:
        sys.exit(str(e))
    print(f"bar {len(st['bars']) + 1} is waiting again; {len(st['bars'])} bars kept")


def cmd_play(args):
    st = load(args.name)
    player = Player(not args.no_listen, args.dry_run)
    mode = "loop" if args.loop else "all" if args.all else "lead"
    try:
        audition(player, st, mode, args.lead_in, args.loop or 4, args.bars)
    except (BarError, song.SongError) as e:
        sys.exit(str(e))
    finally:
        player.close()


KEYS = """  enter  play again (with the bar before it)      l  loop this bar alone
  a      approve: keep it and write the next      w  play everything with this bar at the end
  r      write it again (asks for a note)         e  edit it by hand ($EDITOR)
  u      undo: take back the last kept bar        i  change the idea of the piece
  s      show the bars so far                     q  quit (all is saved; `run` resumes)"""


def edit_bar(st, bar):
    """Open the bar in $EDITOR as JSON; return the edited bar, checked."""
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump({k: bar[k] for k in ("notes", "automation", "comment") if k in bar}, f, indent=1)
        path = f.name
    try:
        editor = os.environ.get("VISUAL") or os.environ.get("EDITOR") or "vi"
        subprocess.run(shlex.split(editor) + [path])
        with open(path) as f:
            new = check_bar(st, json.load(f))
        song.build(assemble(st, [new]))
    except (ValueError, song.SongError) as e:
        raise BarError(f"not kept: {e}")
    finally:
        os.remove(path)
    new["steer"] = (bar.get("steer", "") + " (edited by hand)").strip()
    return new


def cmd_run(args):
    st = load(args.name)
    set_backend(st, args)
    if args.bars:
        st["target"] = args.bars
    save(args.name, st)
    player = Player(not args.no_listen, args.dry_run)
    print(f"{args.name}: {st['idea']}")
    print(f"{len(st['bars'])} of {st.get('target') or '?'} bars kept. Keys:\n{KEYS}")
    try:
        run_loop(args, st, player)
    except (KeyboardInterrupt, EOFError):
        print()
    finally:
        player.close()
    path = os.path.join("sequences", args.name, "song.toml")
    if st["bars"]:
        print(f"{len(st['bars'])} bars kept in {path}; play it with ./digitone.py play {path}")


def run_loop(args, st, player):
    name = args.name

    def listen(mode="lead"):
        try:
            audition(player, st, mode, args.lead_in)
        except (BarError, song.SongError) as e:
            print(f"  {e}")

    def write(steer=""):
        print(f"\nwriting bar {len(st['bars']) + 1}" + (f" ({steer})" if steer else "") + "...")
        try:
            bar = generate(name, st, steer)
        except BarError as e:
            print(f"  {e}")
            return False
        print(grid(st, bar))
        if not args.no_autoplay:
            listen()
        return True

    while True:
        if not st.get("candidate"):
            if st.get("target") and len(st["bars"]) >= st["target"]:
                print(f"\nall {st['target']} bars kept.")
                return
            if not write() and input("  [enter] try again, q quit: ").strip().lower() == "q":
                return
            continue
        number = len(st["bars"]) + 1
        key = input(f"bar {number}> ").strip()
        cmd, _, rest = key.partition(" ")
        cmd = cmd.lower()
        if cmd in ("", "p"):
            listen()
        elif cmd == "l":
            listen("loop")
        elif cmd == "w":
            listen("all")
        elif cmd == "a":
            n = approve(name, st)
            print(f"  kept bar {n}")
        elif cmd == "r":
            steer = rest.strip() or input("  note for the rewrite (enter for none): ").strip()
            write(steer)
        elif cmd == "e":
            try:
                st["candidate"] = edit_bar(st, st["candidate"])
                save(name, st)
                print(grid(st, st["candidate"]))
                listen()
            except BarError as e:
                print(f"  {e}")
        elif cmd == "u":
            try:
                undo(name, st)
                print(f"  bar {len(st['bars']) + 1} is waiting again (the new bar {number} is dropped)")
                print(grid(st, st["candidate"]))
            except BarError as e:
                print(f"  {e}")
        elif cmd == "i":
            print(f"  now: {st['idea']}")
            idea = rest.strip() or input("  new idea (enter keeps it): ").strip()
            if idea:
                st["idea"] = idea
                save(name, st)
        elif cmd == "s":
            for i, bar in enumerate(st["bars"]):
                print(f"bar {i + 1}")
                print(grid(st, bar))
            print(f"bar {number} (waiting)")
            print(grid(st, st["candidate"]))
        elif cmd == "q":
            return
        else:
            print(KEYS)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def backend_args(s):
        s.add_argument("--backend", choices=BACKENDS, help="what writes the bars (remembered)")
        s.add_argument("--model", help="model name for the backend (remembered)")
        s.add_argument("--url", help="http backend: the server's base URL, like http://HOST:8012/v1 (remembered)")

    def play_args(s):
        s.add_argument("--lead-in", type=int, default=1, metavar="BARS",
                       help="kept bars played before the waiting one (default 1)")
        s.add_argument("--no-listen", action="store_true",
                       help="do not route the Digitone's sound to the computer's output")
        s.add_argument("--dry-run", action="store_true", help="print the MIDI events instead of playing")

    s = sub.add_parser("new", help="start a sequence")
    s.add_argument("name")
    s.add_argument("idea", help="what the piece is: style, key, mood, what each track does")
    s.add_argument("--bars", type=int, help="how many bars to keep before `run` stops (default: until you quit)")
    s.add_argument("--bpm", type=float, help="tempo (default: the --sounds song's, or 120)")
    s.add_argument("--sounds", metavar="SONG.toml",
                   help="take the tempo, effects and track sounds from this song (its notes are ignored)")
    s.add_argument("--roles", help='what each track plays: "1=lead,2=bass,3=pad,4=drums" (default: '
                                   'from the --sounds song, or those four)')
    s.add_argument("--clock", action="store_true", help="send MIDI clock at the tempo (for the delay)")
    backend_args(s)
    s.set_defaults(fn=cmd_new)

    s = sub.add_parser("run", help="the interactive loop")
    s.add_argument("name")
    s.add_argument("--bars", type=int, help="stop after this many kept bars (changes the target)")
    s.add_argument("--no-autoplay", action="store_true", help="do not play each new bar as soon as it is written")
    backend_args(s)
    play_args(s)
    s.set_defaults(fn=cmd_run)

    s = sub.add_parser("status", help="the bars so far")
    s.add_argument("name")
    s.set_defaults(fn=cmd_status)

    s = sub.add_parser("gen", help="write the next bar (again)")
    s.add_argument("name")
    s.add_argument("steer", nargs="?", help="what to do in this bar")
    backend_args(s)
    s.set_defaults(fn=cmd_gen)

    s = sub.add_parser("play", help="play the waiting bar, or kept bars")
    s.add_argument("name")
    s.add_argument("--loop", type=int, metavar="N", help="the waiting bar alone, N times")
    s.add_argument("--all", action="store_true", help="every kept bar, then the waiting one")
    s.add_argument("--bars", metavar="A:B", help="kept bars A to B (counted from 1)")
    play_args(s)
    s.set_defaults(fn=cmd_play)

    s = sub.add_parser("approve", help="keep the waiting bar")
    s.add_argument("name")
    s.set_defaults(fn=cmd_approve)

    s = sub.add_parser("undo", help="take back the last kept bar")
    s.add_argument("name")
    s.set_defaults(fn=cmd_undo)

    args = p.parse_args()
    if getattr(args, "name", None) and not re.fullmatch(r"[\w.-]+", args.name):
        sys.exit("a name may use letters, digits, '.', '-' and '_'")
    sys.stdout.reconfigure(line_buffering=True)
    try:
        import readline  # noqa: F401  (line editing for the prompts)
    except ImportError:
        pass
    args.fn(args)


if __name__ == "__main__":
    main()
