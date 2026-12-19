#!/usr/bin/env python3
"""Compose a long song in stages, each stage a separate run of Claude Code.

From an idea to a finished song in one command:

  compose.py make "a tidal sluice at night, slow and heavy" [--minutes 4-6] [--name NAME]

or step by step:

  compose.py new NAME --brief prompts/briefs/ambient-techno.md [--minutes 10-20]
  compose.py run NAME [--once] [--until STAGE] [--no-hardware] [--listen] [--auto-approve]
  compose.py status NAME
  compose.py approve NAME                  after listening at a listening point
  compose.py revise NAME STAGE "notes"     run a stage again with your notes
  compose.py build NAME                    sections -> song.toml, with checks
  compose.py preview NAME [--section S | --bars A:B | --audition | --boundary S] [--listen]
  compose.py at NAME 3:13 4:29             where times of an outline fall in the arrangement

The stages are: concept, palette, one per section, transitions, review. Each
runs `claude -p` with a fresh context, so everything a later stage needs is in
the composition's files (compositions/NAME/). After each stage the driver
checks the result itself (does it build, is it within 8 voices, ...), records
a preview on the Digitone and measures it, and has a second agent review the
section. A stage that fails its checks is run again with the reasons.

The agents cannot hear. The driver stops at listening points (after the
palette, and after the second section) and waits for `approve` or `revise`.

By default the agents are Claude Code. `--backend opencode` runs them with
opencode instead, on whatever model opencode is set up to use (or on
`--model PROVIDER/MODEL`):

  compose.py make "idea" --backend opencode

The choice is remembered per composition; `--backend claude` switches back.

A score under a narration: `new --outline FILE.md` gives the piece a scoring
outline whose times it must keep (see cues.py), and `--narration FILE` the
voice recording it will sit under. The sections then follow the outline's
rows, and every preview is measured against the outline and the voice.
"""
import argparse
import json
import os
import re
import runpy
import shutil
import subprocess
import sys
import time

import analyze as analysis
import cues as cuesheet
import narration
import score
import song

ROOT = os.path.dirname(os.path.abspath(__file__))
PROMPTS = os.path.join(ROOT, "prompts", "compose")
MAX_ATTEMPTS = 3            # runs of one stage before the driver gives up on it
STAGE_TIMEOUT = 60 * 60     # seconds for one run of Claude Code
LISTEN_AFTER = ("palette", "section:2")
TOOLS = ["Read", "Write", "Edit", "Glob", "Grep",
         "Bash(./compose.py:*)", "Bash(./digitone.py:*)", "Bash(python3:*)", "Bash(ls:*)"]


class Failed(Exception):
    pass


def cdir(name):
    return os.path.join(ROOT, "compositions", name)


def rel(path):
    return os.path.relpath(path, ROOT)


def load_json(path, default=None):
    try:
        with open(path) as f:
            return json.load(f)
    except OSError:
        return default
    except ValueError as e:
        raise Failed(f"{rel(path)} is not valid JSON: {e}")


def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=1)
        f.write("\n")


# ---------------------------------------------------------------- arrangement and build

def arrangement(name):
    """The plan the concept stage writes: tempo and the list of sections."""
    path = os.path.join(cdir(name), "arrangement.json")
    arr = load_json(path)
    if arr is None:
        raise Failed(f"{rel(path)} does not exist")
    try:
        bpm, secs = arr["bpm"], arr["sections"]
        assert isinstance(bpm, (int, float)) and 40 <= bpm <= 200, "`bpm` must be a number from 40 to 200"
        assert isinstance(secs, list) and secs, "`sections` must be a list"
        seen = set()
        for i, s in enumerate(secs, 1):
            assert isinstance(s.get("name"), str) and s["name"].replace("-", "").replace("_", "").isalnum(), \
                f"section {i}: `name` must be a short word (letters, digits, - and _)"
            assert s["name"] not in seen, f"two sections are called {s['name']!r}"
            seen.add(s["name"])
            assert isinstance(s.get("bars"), int) and s["bars"] >= 1, f"section {s['name']}: `bars` must be a whole number"
            assert isinstance(s.get("energy"), (int, float)) and 0 <= s["energy"] <= 10, \
                f"section {s['name']}: `energy` must be from 0 to 10"
    except (KeyError, AssertionError, AttributeError) as e:
        raise Failed(f"{rel(path)}: {e}")
    return arr


def section_file(name, index, sec):
    return os.path.join(cdir(name), "sections", f"{index:02d}_{sec['name']}.py")


def run_file(path, func):
    """Load a composition source file and return one function from it."""
    sys.modules.pop("common", None)   # section files may `import common`: always the current one
    try:
        ns = runpy.run_path(path)
    except Exception as e:
        raise Failed(f"{rel(path)}: {type(e).__name__}: {e}")
    if not callable(ns.get(func)):
        raise Failed(f"{rel(path)} has no function `{func}`")
    return ns[func]


def make_score(name, only=None):
    """Build the Score from common.py and the section files that exist.

    only: a function `compose(sec, s)` to use as the single section (an
    audition), instead of the arrangement's sections.
    """
    arr = arrangement(name)
    d = cdir(name)
    sys.path.insert(0, d)
    try:
        s = score.Score(bpm=arr["bpm"], steps_per_beat=arr.get("steps_per_beat", 4),
                        beats_per_bar=arr.get("beats_per_bar", 4), seed=arr.get("seed", 0),
                        pattern=arr.get("pattern"))
        common = os.path.join(d, "common.py")
        if os.path.exists(common):
            run_file(common, "setup")(s)
        written = []
        try:
            if only:
                path, bars = only
                run_file(path, "compose")(s.section("audition", bars), s)
            else:
                for i, sec in enumerate(arr["sections"], 1):
                    section = s.section(sec["name"], sec["bars"])
                    path = section_file(name, i, sec)
                    if os.path.exists(path):
                        run_file(path, "compose")(section, s)
                        written.append(sec["name"])
            s.tail(arr.get("tail_bars", 4))
            data = s.song()
        except (score.ScoreError, song.SongError) as e:
            raise Failed(str(e))
        except Failed:
            raise
        except Exception as e:
            raise Failed(f"{type(e).__name__}: {e}")
    finally:
        sys.path.remove(d)
    return s, data, written


def check(name, s, data, written):
    """The hard checks. Returns (problems, notes): problems fail a stage."""
    problems, notes = [], []
    try:
        _, events, duration = song.build(data)
    except song.SongError as e:
        return [f"the song does not build: {e}"], notes
    bar = s.bar_steps
    peak, over = song.voice_load(data)
    if over:
        bars = sorted({int(st // bar) + 1 for st, _ in over})
        problems.append(f"up to {peak} voices at once, but the Digitone has {song.VOICES}: notes are cut off in bars "
                        + ", ".join(map(str, bars[:16])) + (" ..." if len(bars) > 16 else ""))
    else:
        notes.append(f"voices: up to {peak} of {song.VOICES}")
    if song.feedback_peak(data) > song.FEEDBACK_LIMIT:
        problems.append(f"delay_feedback reaches {song.feedback_peak(data):g}; above {song.FEEDBACK_LIMIT} the echoes "
                        "grow instead of fading")
    step = song.step_seconds(data)
    for sec in s.sections:
        if sec.name not in written:
            continue
        t0, t1 = sec.start * step, (sec.start + sec.steps) * step
        ons = sum(1 for t, order, _ in events if order == song.ON and t0 <= t < t1)
        if not ons:
            problems.append(f"section {sec.name} is written but plays no notes")
    for key, tr in data["track"].items():
        ends = {}
        for st, pitch, length, _ in tr["notes"]:       # in time order
            hit = [p for p in (pitch if isinstance(pitch, list) else [pitch]) if ends.get(p, -1) > st + 1e-9]
            if hit:
                problems.append(f"track {key}: a note is struck again at step {st:g} (bar {int(st // bar) + 1}) "
                                "while the same pitch is still held; the first note's release then cuts the second short")
                break
            for p in pitch if isinstance(pitch, list) else [pitch]:
                ends[p] = st + length
    notes.append(f"{duration / 60:.1f} minutes, {len(events)} events, {len(events) / duration:.0f} messages/s")
    return problems, notes


def cmd_build(args):
    s, data, written = make_score(args.name)
    path = os.path.join(cdir(args.name), "song.toml")
    with open(path, "w") as f:
        f.write(score.to_toml(data))
    problems, notes = check(args.name, s, data, written)
    print(s.report())
    arr = arrangement(args.name)
    missing = [sec["name"] for sec in arr["sections"] if sec["name"] not in written]
    print(f"sections written: {len(written)} of {len(arr['sections'])}" + (f" (empty: {', '.join(missing)})" if missing else ""))
    for n in notes:
        print(n)
    for p in problems:
        print("PROBLEM:", p)
    print(f"wrote {rel(path)}")
    return 1 if problems else 0


# ---------------------------------------------------------------- a score under a narration

UNDERLAY_DB = -12    # how far a recording of the music is turned down when it is mixed under the voice
UNDER_VOICE = 6      # dB the music must then stay below the voice, in the speech band
HEARD_WITHIN = 22    # ...and it must not lie further below than this, or nobody hears it
HEARD_FROM = 2       # rows of at least this energy must be heard (energy 1 may be silence)
ENERGY_STEP = 3      # two rows whose planned energy differs by this much must differ in level the same way
ENERGY_LEAST = 4     # seconds a row must last to be compared like that


def sheet(name):
    """The cue sheet of a piece that is written to an outline; None for any other piece."""
    return load_json(os.path.join(cdir(name), "cues.json"))


def voice(name):
    """The measurements of the narration a piece sits under, or None."""
    return load_json(os.path.join(cdir(name), "narration.json"))


def underlay(name):
    return load_json(os.path.join(cdir(name), "state.json"), {}).get("underlay_db", UNDERLAY_DB)


def span_text(c):
    return f"{cuesheet.clock(c['start'])}-{cuesheet.clock(c['end'])}"


def energy_text(e):
    return f"{e[0]:g}" if e[0] == e[1] else f"{e[0]:g} to {e[1]:g}"


def cue_table(name, t0, t1):
    """The outline's rows between two times, with where each starts in the arrangement."""
    arr, v = arrangement(name), voice(name)
    out = ["| time | starts at | energy | emotion | what the voice says"
           + (" | voice |" if v else " |"), "|---|---|---|---|---|" + ("---|" if v else "")]
    for c in cuesheet.in_span(sheet(name), t0, t1, least=0):
        w = cuesheet.locate(arr, c["start"])
        said = ""
        if v:
            share, level = narration.span(v, c["start"], c["end"])
            said = f" {'speaks' if share >= 0.5 else 'partly silent' if share >= 0.1 else 'silent'} |"
        out.append(f"| {span_text(c)} | {w['section']} bar {w['section_bar']} step {w['bar_step']:g} "
                   f"(song bar {w['bar']}) | {energy_text(c['energy'])} | {c['emotion']} | {c['content']} |{said}")
    if v:
        gaps = silences(v, t0, t1)
        out.append("")
        out.append("The voice is silent for two seconds or more at: "
                   + (", ".join(f"{cuesheet.clock(a)}-{cuesheet.clock(b)}" for a, b in gaps) if gaps else "nowhere in this stretch")
                   + ". Everywhere else it is speaking.")
    return "\n".join(out)


def silences(v, t0, t1, least=2.0):
    """Stretches of at least `least` seconds between two times in which the voice says nothing."""
    w, out, start = v["window"], [], None
    for i in range(int(t0 / w), min(len(v["levels"]), int(t1 / w))):
        quiet = v["levels"][i] < v["speaking_above"]
        if quiet and start is None:
            start = i * w
        if not quiet and start is not None:
            out.append((start, i * w))
            start = None
    if start is not None:
        out.append((start, min(t1, len(v["levels"]) * w)))
    return [(a, b) for a, b in out if b - a >= least]


def cue_report(name, wav):
    """Measure a recording against the outline, and against the voice when there is one.

    Returns text. Lines that begin "PROBLEM:" fail the stage that made the
    recording. Also writes the recording mixed under the voice, beside it."""
    info = analysis.sidecar(wav)
    if not info:
        return ""
    arr, v, gain = arrangement(name), voice(name), underlay(name)
    bar = cuesheet.bar_seconds(arr)
    t0 = (info["first_bar"] - 1) * bar
    t1 = t0 + info["bars"] * bar
    at = t0 - info["song_start"]                       # the time in the piece of the file's first sample
    try:
        full, band = narration.levels(wav, band=False), narration.levels(wav)
    except narration.NarrationError as e:
        raise Failed(str(e))

    def part(levels, c):
        a = int((c["start"] - at) / narration.WINDOW)
        return narration.mean(levels[max(0, a):max(a + 1, int((c["end"] - at) / narration.WINDOW))])

    rows, problems = [], []
    out = [f"Against the outline ({cuesheet.clock(t0)} to {cuesheet.clock(t1)} of the recording it is written to). "
           "`music` is the level of everything, `speech band` of 300 Hz to 3.4 kHz, both as recorded."]
    if v:
        out.append(f"`under voice` is how far the music's speech band lies below the voice's once the music is "
                   f"turned by {gain:g} dB, as it will be mixed. Wherever the voice speaks it must be at least "
                   f"{UNDER_VOICE} dB (or the words are covered) and at most {HEARD_WITHIN} dB (or the music is not "
                   f"heard; rows of energy below {HEARD_FROM} may be silent).")
    out.append(f"{'time':>11s}  {'song bar':>8s}  {'energy':>8s}  {'music':>6s}  {'speech band':>11s}"
               + (f"  {'voice':>6s}  {'under voice':>11s}" if v else ""))
    for c in cuesheet.in_span(sheet(name), max(t0, at), t1):
        level, speech = part(full, c), part(band, c)
        line = (f"{span_text(c):>11s}  {cuesheet.locate(arr, c['start'])['bar']:8d}  {energy_text(c['energy']):>8s}  "
                f"{level:6.1f}  {speech:11.1f}")
        if v:
            share, said = narration.span(v, c["start"], c["end"])
            if share >= 0.3:
                under = said - (speech + gain)
                line += f"  {said:6.1f}  {under:11.1f}"
                if under < UNDER_VOICE:
                    problems.append(f"at {span_text(c)} the music is {under:.1f} dB under the voice in the speech band; "
                                    f"it must be at least {UNDER_VOICE}. Make it quieter there, or move its energy "
                                    "below 300 Hz or above 3.4 kHz")
                if under > HEARD_WITHIN and max(c["energy"]) >= HEARD_FROM:
                    problems.append(f"at {span_text(c)} the music is {under:.1f} dB under the voice in the speech band: "
                                    f"more than {HEARD_WITHIN}, so it is not heard. A listener on ordinary speakers "
                                    "hears what is between 300 Hz and 3.4 kHz. Put pitched material there (harmony, "
                                    "a figure, a line), not only a louder bass")
            else:
                line += f"  {'silent':>6s}  {'':>11s}"
        out.append(line)
        rows.append((c, level))
    for i, (a, la) in enumerate(rows):
        for b, lb in rows[i + 1:]:
            ea, eb = sum(a["energy"]) / 2, sum(b["energy"]) / 2
            if abs(ea - eb) < ENERGY_STEP or min(a["end"] - a["start"], b["end"] - b["start"]) < ENERGY_LEAST:
                continue
            hi, lo, lhi, llo = (a, b, la, lb) if ea > eb else (b, a, lb, la)
            if lhi < llo + 1:
                problems.append(f"the outline gives {span_text(hi)} energy {energy_text(hi['energy'])} and "
                                f"{span_text(lo)} energy {energy_text(lo['energy'])}, but the first measures "
                                f"{lhi:.1f} dBFS and the second {llo:.1f}: the louder row must be the one with more energy")
    out += [f"PROBLEM: {p}" for p in problems[:8]]
    src = os.path.join(cdir(name), "narration.wav")
    if v and os.path.exists(src):
        mixed = wav[:-4] + ".mix.wav"
        try:
            narration.mix(wav, src, mixed, at, gain)
            out.append(f"mixed under the voice, for a listener: {rel(mixed)}")
        except narration.NarrationError as e:
            out.append(f"(no mix with the voice: {e})")
    return "\n".join(out)


def underscore_text(name):
    """The part of every stage's prompt that says the piece is tied to an outline."""
    sh, v = sheet(name), voice(name)
    if not sh:
        return ""
    text = read(os.path.join(PROMPTS, "underscore.md"))
    said = ""
    if v:
        said = read(os.path.join(PROMPTS, "underscore-voice.md"))
    values = {"voice": said, "name": name, "dir": rel(cdir(name)),
              "length": cuesheet.clock(sh["seconds"]), "seconds": f"{sh['seconds']:g}",
              "underlay": f"{underlay(name):g}", "under_voice": str(UNDER_VOICE),
              "heard_within": str(HEARD_WITHIN), "heard_from": str(HEARD_FROM),
              "speech_db": f"{v['speech_db']:g}" if v else "", "max_section": str(cuesheet.MAX_SECTION),
              "energy_step": str(ENERGY_STEP)}
    for _ in range(2):
        for k, val in values.items():
            text = text.replace("{" + k + "}", val)
    return text + "\n"


def cmd_at(args):
    arr = arrangement(args.name)
    for t in args.times:
        w = cuesheet.locate(arr, cuesheet.seconds(t))
        print(f"{t}: section {w['index']} `{w['section']}`, bar {w['section_bar']} of it, step {w['bar_step']:g} "
              f"of that bar (sec.bar({w['section_bar']}) + {w['bar_step']:g} = step {w['step']:g}); song bar {w['bar']}")


# ---------------------------------------------------------------- previews

def hardware(name):
    return load_json(os.path.join(cdir(name), "state.json"), {}).get("hardware", True)


def record(name, toml, label, extra, listen):
    """Play part of a song on the Digitone, record and measure it. Returns the report text."""
    return record_to(os.path.join(cdir(name), "previews"), toml, label, extra, listen)


def record_to(out, toml, label, extra, listen):
    """The same, with the recording and its measurements kept in the folder `out`."""
    os.makedirs(out, exist_ok=True)
    wav = os.path.join(out, f"{label}.wav")
    cmd = [os.path.join(ROOT, "digitone.py"), "play", toml, "--record", wav, "--tail", "5"] + extra
    if not listen:
        cmd.append("--no-listen")
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
    if r.returncode:
        raise Failed(f"could not record {label}: {(r.stderr or r.stdout).strip().splitlines()[-1]}")
    text = analysis.report(analysis.measure(wav))
    with open(os.path.join(out, f"{label}.txt"), "w") as f:
        f.write(text + "\n")
    return text


def preview(name, section=None, bars=None, audition=False, boundary=None, listen=False, lead_in=2):
    if not hardware(name):
        raise Failed("this composition runs without hardware: there is nothing to record")
    d = cdir(name)
    if audition:
        path = os.path.join(d, "audition.py")
        if not os.path.exists(path):
            raise Failed(f"{rel(path)} does not exist")
        bars_n = load_json(os.path.join(d, "arrangement.json"), {}).get("audition_bars", 16)
        s, data, _ = make_score(name, only=(path, bars_n))
        toml = os.path.join(d, "previews", "audition.toml")
        os.makedirs(os.path.dirname(toml), exist_ok=True)
        with open(toml, "w") as f:
            f.write(score.to_toml(data))
        return record(name, toml, "audition", [], listen)
    s, data, written = make_score(name)
    toml = os.path.join(d, "song.toml")
    with open(toml, "w") as f:
        f.write(score.to_toml(data))
    if boundary:
        secs = {x.name: x for x in s.sections}
        if boundary not in secs or secs[boundary].start == 0:
            raise Failed(f"--boundary takes the name of a section after the first; got {boundary!r}")
        b = secs[boundary].start // s.bar_steps + 1          # first bar of that section
        last = min(b + 7, (secs[boundary].start + secs[boundary].steps) // s.bar_steps)
        label, extra = f"into-{boundary}", ["--bars", f"{max(1, b - 8)}:{last}", "--lead-in", str(lead_in)]
    elif section:
        label, extra = section.replace(":", "-"), ["--section", section, "--lead-in", str(lead_in)]
    elif bars:
        label, extra = "bars-" + bars.replace(":", "-"), ["--bars", bars, "--lead-in", str(lead_in)]
    else:
        label, extra = "full", []
    text = record(name, toml, label, extra, listen)
    if sheet(name):
        against = cue_report(name, os.path.join(d, "previews", f"{label}.wav"))
        with open(os.path.join(d, "previews", f"{label}.txt"), "a") as f:
            f.write("\n" + against + "\n")
        text += "\n\n" + against
    return text


def cmd_preview(args):
    print(preview(args.name, args.section, args.bars, args.audition, args.boundary, args.listen, args.lead_in))


# ---------------------------------------------------------------- stages

def stages(name):
    out = ["concept", "palette"]
    if os.path.exists(os.path.join(cdir(name), "arrangement.json")):
        out += [f"section:{i}" for i in range(1, len(arrangement(name)["sections"]) + 1)]
        out += ["transitions", "review"]
    return out


def read(path):
    with open(path) as f:
        return f.read()


TEMPLATES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prompts", "templates")
TEMPLATE = "bitwig"   # the mixing session new work is written for


def template_text(which):
    """The composer's reference for a mixing session: a name in prompts/templates/, or a file. "" for none."""
    if not which or which == "none":
        return ""
    path = which if os.path.isfile(which) else os.path.join(TEMPLATES, f"{which}.md")
    if not os.path.isfile(path):
        have = sorted(f[:-3] for f in os.listdir(TEMPLATES) if f.endswith(".md"))
        raise Failed(f"no template {which!r}: use a file, `none`, or one of: {', '.join(have)}")
    return read(path).strip() + "\n"


def prompt_for(name, stage, feedback):
    d, st = cdir(name), load_json(os.path.join(cdir(name), "state.json"), {})
    kind, _, num = stage.partition(":")
    values = {
        "name": name, "dir": rel(d),
        "minutes": st.get("minutes", "10-20"),
        "hardware": ("The Digitone is connected. Record previews with `./compose.py preview`."
                     if st.get("hardware", True) else
                     "The Digitone is NOT available in this run: `./compose.py preview` will refuse. "
                     "Work from the score and say plainly that nothing was recorded."),
        "brief": read(os.path.join(d, "brief.md")),
        "template": ("## Where the piece is mixed\n\nThe finished piece is recorded track by track and mixed in a "
                     "session that is already set up. This is its reference for composers. It says which track "
                     "plays which role; the piece itself is still yours to decide.\n\n"
                     + demote(template_text(st["template"])) + "\n") if st.get("template") else "",
        "underscore": underscore_text(name),
        "cues": "",
        "feedback": ("\n## This stage is being run again\n\nThe last attempt did not pass. Fix these, and keep "
                     "what was good:\n\n" + feedback + "\n") if feedback else "",
    }
    if kind == "section":
        arr = arrangement(name)
        i = int(num)
        sec = arr["sections"][i - 1]
        values |= {"index": str(i), "count": str(len(arr["sections"])), "section": sec["name"],
                   "bars": str(sec["bars"]), "file": rel(section_file(name, i, sec)),
                   "previous": arr["sections"][i - 2]["name"] if i > 1 else "(none: this is the opening)",
                   "next": arr["sections"][i]["name"] if i < len(arr["sections"]) else "(none: this is the ending)"}
        if sheet(name):
            t0, t1 = cuesheet.section_times(arr)[i - 1]
            values["cues"] = ("## What this section sits under\n\nThis section runs from "
                              f"{cuesheet.clock(t0)} to {cuesheet.clock(t1)} of the recording ({t0:.1f} to {t1:.1f} s). "
                              "These are the outline's rows in it. Each one is a thing the music must do at that "
                              "time, at that energy; the steps are where the row begins.\n\n"
                              + cue_table(name, t0, t1) + "\n")
    if kind == "concept" and sheet(name):
        kind = "concept-cues"
        values["outline"] = read(os.path.join(d, "outline.md"))
        values["starts"] = ", ".join(cuesheet.clock(t) for t in cuesheet.starts(sheet(name)))
        values["max_section"] = str(cuesheet.MAX_SECTION)
    text = read(os.path.join(PROMPTS, "process.md")) + "\n\n" + read(os.path.join(PROMPTS, f"{kind}.md"))
    for k, v in values.items():
        text = text.replace("{" + k + "}", v)
    return text


def demote(text):
    """A document's headings one level down, so that it sits under a heading of its own."""
    return re.sub(r"^(#+ )", r"#\1", text, flags=re.M)


BACKENDS = ("claude", "opencode")


def set_backend(name, args):
    """Remember which program runs a composition's agents, when the command line says."""
    kind = getattr(args, "backend", None)
    if not kind:
        return
    spath = os.path.join(cdir(name), "state.json")
    st = load_json(spath)
    if kind == "claude":
        st.pop("backend", None)
    else:
        st["backend"] = kind
    save_json(spath, st)


def claude(name, label, prompt, model=None):
    """One run of an agent on a stage's prompt, with whichever backend the
    composition uses. Returns the agent's final message."""
    logs = os.path.join(cdir(name), "logs")
    os.makedirs(logs, exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    with open(os.path.join(logs, f"{stamp}-{label}.prompt.md"), "w") as f:
        f.write(prompt)
    backend = (load_json(os.path.join(cdir(name), "state.json"), {}) or {}).get("backend")
    if backend == "opencode":
        return opencode(name, label, prompt, model, logs, stamp)
    return claude_code(name, label, prompt, model, logs, stamp)


def opencode(name, label, prompt, model, logs, stamp, agent="compose"):
    """One headless run of opencode in the repository.

    It runs as the agent defined in .opencode/agents/compose.md, which may
    write only under compositions/ and run only the harness's own commands;
    --auto approves what that agent does not deny, so nothing waits for an
    answer. The model, endpoint and key are opencode's own configuration."""
    cmd = ["opencode", "run", "--agent", agent, "--auto", "--format", "json", "--archived",
           "--title", f"{name}: {label}"]
    if model:
        cmd += ["--model", model]
    print(f"[{time.strftime('%H:%M:%S')}] {label}: running opencode{' with ' + model if model else ''}...", flush=True)
    t = time.time()
    try:
        # The prompt goes in on standard input: as an argument, one that began with "-" would be read as a flag.
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=ROOT, timeout=STAGE_TIMEOUT)
    except FileNotFoundError:
        raise Failed(f"{label}: opencode is not installed (or not on PATH)")
    except subprocess.TimeoutExpired:
        raise Failed(f"{label}: opencode did not finish in {STAGE_TIMEOUT // 60} minutes")
    with open(os.path.join(logs, f"{stamp}-{label}.jsonl"), "w") as f:
        f.write(r.stdout or r.stderr)
    # The output is one JSON event per line. The answer is the text after the last step began.
    text, tokens, cost, tools, errors = [], 0, 0.0, 0, []
    for line in r.stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if not isinstance(e, dict):
            continue
        part = e.get("part") or {}
        kind = e.get("type")
        if kind == "step_start":
            text = []
        elif kind == "text":
            text.append(part.get("text") or "")
        elif kind == "tool_use":
            tools += 1
        elif kind == "step_finish":
            tk = part.get("tokens") or {}
            tokens += sum(tk.get(k) or 0 for k in ("input", "output", "reasoning"))
            cost += part.get("cost") or 0
        elif kind == "error":
            errors.append(json.dumps(e.get("error") or e)[:400])
    if errors:
        raise Failed(f"{label}: opencode reported an error: {errors[-1]}")
    if r.returncode or not tools and not "".join(text).strip():
        raise Failed(f"{label}: opencode failed: {(r.stderr or r.stdout).strip()[-400:] or 'no output'}")
    print(f"[{time.strftime('%H:%M:%S')}] {label}: finished in {(time.time() - t) / 60:.1f} min, "
          f"{tools} tool calls, {tokens} tokens" + (f", ${cost:.2f}" if cost else ""), flush=True)
    return "\n".join(text).strip()


def claude_code(name, label, prompt, model, logs, stamp, deny=(), tools=TOOLS):
    """One headless run of Claude Code in the repository. `deny`: permission
    rules for what this run may not do, such as "Read(./songs/**)"."""
    cmd = ["claude", "-p", prompt, "--permission-mode", "acceptEdits", "--output-format", "json",
           "--allowedTools", *tools]
    if deny:
        cmd += ["--disallowedTools", *deny]
    if model:
        cmd += ["--model", model]
    print(f"[{time.strftime('%H:%M:%S')}] {label}: running Claude Code...", flush=True)
    t = time.time()
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT, timeout=STAGE_TIMEOUT)
    except subprocess.TimeoutExpired:
        raise Failed(f"{label}: Claude Code did not finish in {STAGE_TIMEOUT // 60} minutes")
    with open(os.path.join(logs, f"{stamp}-{label}.json"), "w") as f:
        f.write(r.stdout or r.stderr)
    try:
        out = json.loads(r.stdout)
        result, cost = out.get("result", ""), out.get("total_cost_usd")
    except ValueError:
        raise Failed(f"{label}: Claude Code failed: {(r.stderr or r.stdout).strip()[-400:]}")
    if out.get("is_error"):
        raise Failed(f"{label}: Claude Code reported an error: {str(result)[-400:]}")
    print(f"[{time.strftime('%H:%M:%S')}] {label}: finished in {(time.time() - t) / 60:.1f} min"
          + (f", ${cost:.2f}" if cost else ""), flush=True)
    return result


def need(name, *files):
    missing = [f for f in files if not os.path.exists(os.path.join(cdir(name), f))
               or not read(os.path.join(cdir(name), f)).strip()]
    return [f"{f} is missing or empty" for f in missing]


def gate(name, stage, args):
    """Check what a stage produced. Returns a list of problems (empty: passed)."""
    d, st = cdir(name), load_json(os.path.join(cdir(name), "state.json"), {})
    kind, _, num = stage.partition(":")
    if kind == "concept":
        problems = need(name, "concept.md", "arrangement.md", "arrangement.json")
        if problems:
            return problems
        arr = arrangement(name)
        if sheet(name):
            if len(arr["sections"]) > 48:
                problems.append(f"{len(arr['sections'])} sections: use at most 48")
            return problems + cuesheet.problems(arr, sheet(name))
        bars = sum(s["bars"] for s in arr["sections"]) + arr.get("tail_bars", 4)
        minutes = bars * arr.get("beats_per_bar", 4) * 60 / arr["bpm"] / 60
        lo, hi = (float(x) for x in st.get("minutes", "10-20").split("-"))
        if not lo <= minutes <= hi:
            problems.append(f"the arrangement is {minutes:.1f} minutes long; the brief asks for {lo:g} to {hi:g}")
        if not 2 <= len(arr["sections"]) <= 16:
            problems.append(f"{len(arr['sections'])} sections: use between 2 and 16")
        return problems

    if kind == "palette":
        problems = need(name, "instruments.md", "motifs.md", "common.py", "audition.py")
        if problems:
            return problems
        s, data, written = make_score(name, only=(os.path.join(d, "audition.py"),
                                                  arrangement(name).get("audition_bars", 16)))
        problems, _ = check(name, s, data, ["audition"])
        if not problems and st.get("hardware", True):
            text = preview(name, audition=True, listen=args.listen)
            line = next(l for l in text.splitlines() if l.startswith("problems:"))
            if "clipping" in line or "flat-topped" in line:
                problems.append("the audition recording has " + line)
        return problems

    s, data, written = make_score(name)
    with open(os.path.join(d, "song.toml"), "w") as f:
        f.write(score.to_toml(data))
    problems, _ = check(name, s, data, written)
    if sheet(name):      # a later stage may change the arrangement, but not away from the outline
        problems += cuesheet.problems(arrangement(name), sheet(name))

    if kind == "section":
        sec = arrangement(name)["sections"][int(num) - 1]
        if sec["name"] not in written:
            return [f"{rel(section_file(name, int(num), sec))} was not written"]
        problems += need(name, "continuity.md")
        if problems:
            return problems
        measured = ""
        if st.get("hardware", True):
            measured = preview(name, section=sec["name"], listen=args.listen)
            problems += [l[9:] for l in measured.splitlines() if l.startswith("PROBLEM: ")]
            if problems:
                return problems      # measured faults go back to the composer without a review
        verdict = critic(name, int(num), sec, measured, args)
        if verdict["verdict"] != "pass":
            problems += [f"reviewer: {x}" for x in verdict["issues"]] or ["the reviewer asked for a revision"]
        return problems

    if kind == "transitions":
        return problems + need(name, "transitions.md")

    if kind == "review":
        problems += need(name, "listening-guide.md", "retrospective.md")
        missing = [x["name"] for x in arrangement(name)["sections"] if x["name"] not in written]
        if missing:
            problems.append("sections not written: " + ", ".join(missing))
        return problems
    raise Failed(f"unknown stage {stage}")


def critic(name, index, sec, measured, args):
    """A second agent, with a fresh context, reviews one section."""
    d = cdir(name)
    path = os.path.join(d, "reviews", f"{index:02d}_{sec['name']}.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path):
        os.remove(path)
    text = read(os.path.join(PROMPTS, "critic.md"))
    for k, v in {"dir": rel(d), "name": name, "section": sec["name"], "index": str(index),
                 "file": rel(section_file(name, index, sec)), "review": rel(path),
                 "measured": measured or "(no recording: the Digitone is not available in this run)",
                 "cues": ("\n## The outline\n\nThe piece is a score under a recording, and this section must "
                          "keep the times of that recording's outline. The rows that fall in this section:\n\n"
                          + cue_table(name, *cuesheet.section_times(arrangement(name))[index - 1])
                          + "\n\nSend the section back if a row's change of energy or character does not "
                          "happen in the score at the bar and step given for it (within a beat or two, unless "
                          "the composer says why it anticipates or lags), or if a moment the outline or "
                          "`motifs.md` ties to a time is missing. The table under \"Against the outline\" in the "
                          "measurements shows what the recording did in each row.\n") if sheet(name) else "",
                 }.items():
        text = text.replace("{" + k + "}", v)
    claude(name, f"review-{index:02d}", text, args.model)
    verdict = load_json(path)
    if not isinstance(verdict, dict) or verdict.get("verdict") not in ("pass", "revise") \
            or not isinstance(verdict.get("issues", []), list):
        return {"verdict": "pass", "issues": [], "note": "the reviewer wrote no usable verdict"}
    return {"verdict": verdict["verdict"], "issues": [str(x) for x in verdict.get("issues", [])]}


def before(name, stage, args):
    """Recordings the stage's agent will want, made before it starts."""
    if not hardware(name):
        return
    if stage == "transitions":
        for sec in arrangement(name)["sections"][1:]:
            print(f"recording the transition into {sec['name']}...", flush=True)
            preview(name, boundary=sec["name"], listen=args.listen)
    if stage == "review":
        print("recording the whole song...", flush=True)
        preview(name, listen=args.listen)


def cmd_run(args):
    name, d = args.name, cdir(args.name)
    spath = os.path.join(d, "state.json")
    st = load_json(spath)
    if st is None:
        sys.exit(f"no composition {name!r}: start one with `compose.py new`")
    set_backend(name, args)
    st = load_json(spath)
    if args.no_hardware:
        st["hardware"] = False
        save_json(spath, st)
    if st.get("awaiting") and args.auto_approve:
        print(f"approving without listening: {st.pop('awaiting')}")
        save_json(spath, st)
    if st.get("awaiting") and not args.stage:
        sys.exit(f"Waiting for you to listen: {st['awaiting']}\n"
                 f"Then `./compose.py approve {name}`, or `./compose.py revise {name} STAGE \"notes\"`.")
    while True:
        todo = [s for s in stages(name) if st["done"].get(s) != "passed"]
        stage = args.stage or (todo[0] if todo else None)
        if stage is None:
            print(f"{name} is complete: {rel(os.path.join(d, 'song.toml'))}")
            return
        if stage not in stages(name):
            sys.exit(f"no stage {stage!r}; the stages are: {', '.join(stages(name))}")
        feedback = st.get("feedback", {}).pop(stage, "")
        passed = False
        for attempt in range(1, MAX_ATTEMPTS + 1):
            before(name, stage, args)
            claude(name, stage.replace(":", "-") + (f"-try{attempt}" if attempt > 1 else ""),
                   prompt_for(name, stage, feedback), args.model)
            problems = gate(name, stage, args)
            if not problems:
                passed = True
                break
            feedback = "\n".join(f"- {p}" for p in problems)
            print(f"{stage}: attempt {attempt} did not pass:\n{feedback}", flush=True)
        st["done"][stage] = "passed" if passed else "failed"
        save_json(spath, st)
        if not passed:
            st.setdefault("feedback", {})[stage] = feedback
            save_json(spath, st)
            sys.exit(f"{stage} failed {MAX_ATTEMPTS} times. Look at {rel(d)}, then run again or use `revise`.")
        print(f"{stage}: passed", flush=True)
        if stage in LISTEN_AFTER and st.get("hardware", True) and args.auto_approve:
            st.setdefault("unheard", []).append(stage)
            save_json(spath, st)
            print(f"listening point after {stage} passed over (--auto-approve): nobody has listened")
        elif stage in LISTEN_AFTER and st.get("hardware", True):
            what = "previews/audition.wav" if stage == "palette" else "the section recordings in previews/"
            if stage != "palette" and voice(name):
                what += " (NAME.mix.wav is the section under the voice)"
            st["awaiting"] = f"{rel(d)}/{what} (after {stage})"
            save_json(spath, st)
            print(f"\nListening point. Listen to {st['awaiting']}.\n"
                  f"Then `./compose.py approve {name}`, or `./compose.py revise {name} {stage} \"what to change\"`.")
            return
        if args.once or args.stage or stage == args.until:
            return


def create(name, brief, minutes, hardware, idea=None, template=None, outline=None, voice_file=None, underlay_db=None):
    """Make the folder for a new composition. `brief` is the text of its brief.

    outline: a scoring outline whose times the piece must keep (see cues.py).
    voice_file: the recording it is written under, any file ffmpeg reads."""
    d = cdir(name)
    if os.path.exists(d):
        sys.exit(f"{rel(d)} already exists")
    cue_sheet = None
    if outline:
        try:
            cue_sheet = cuesheet.parse(read(outline))
        except (OSError, cuesheet.CueError) as e:
            sys.exit(f"{outline}: {e}")
        minutes = f"{cue_sheet['seconds'] / 60:.2f}-{cue_sheet['seconds'] / 60:.2f}"
    elif voice_file:
        sys.exit("--narration needs --outline: the times the piece keeps come from the outline")
    lo, _, hi = minutes.partition("-")
    try:
        assert 0 < float(lo) <= float(hi)
    except (ValueError, AssertionError):
        sys.exit("--minutes takes a range like 10-20")
    for sub in ("sections", "previews", "reviews", "logs"):
        os.makedirs(os.path.join(d, sub))
    with open(os.path.join(d, "brief.md"), "w") as f:
        f.write(brief)
    state = {"minutes": minutes, "hardware": hardware, "done": {}}
    if idea:
        state["idea"] = idea
    if template_text(template):
        state["template"] = template
    if cue_sheet:
        shutil.copy(outline, os.path.join(d, "outline.md"))
        save_json(os.path.join(d, "cues.json"), cue_sheet)
        state["underlay_db"] = UNDERLAY_DB if underlay_db is None else underlay_db
    if voice_file:
        wav = os.path.join(d, "narration.wav")
        try:
            narration.extract(voice_file, wav)
            save_json(os.path.join(d, "narration.json"), narration.measure(wav))
        except narration.NarrationError as e:
            shutil.rmtree(d)
            sys.exit(f"{voice_file}: {e}")
    save_json(os.path.join(d, "state.json"), state)


def cmd_new(args):
    if not os.path.exists(args.brief):
        sys.exit(f"{args.brief}: no such file")
    create(args.name, read(args.brief), args.minutes, not args.no_hardware, template=args.template,
           outline=args.outline, voice_file=args.narration, underlay_db=args.underlay)
    set_backend(args.name, args)
    print(f"created {rel(cdir(args.name))}. Next: ./compose.py run {args.name}")


def slug(text, words=5):
    """'Slack Water!' -> 'slack-water': a name for a folder and a song file."""
    parts = re.findall(r"[a-z0-9]+", text.lower())[:words]
    return "-".join(parts)[:40].strip("-")


def rename(old, new):
    """Give a composition another name, and fix the mentions of the old one in its files."""
    os.rename(cdir(old), cdir(new))
    for folder, _, files in os.walk(cdir(new)):
        if os.path.basename(folder) in ("logs", "previews", "__pycache__"):
            continue
        for f in files:
            if f.endswith((".md", ".py", ".json")):
                path = os.path.join(folder, f)
                text = read(path)
                fixed = re.sub(rf"(compositions/|compose\.py \w+ ){re.escape(old)}\b", rf"\g<1>{new}", text)
                if fixed != text:
                    with open(path, "w") as out:
                        out.write(fixed)


def finish(name, listen=False):
    """Record the finished song and put it with the others: songs/NAME.toml
    and recordings/NAME.wav."""
    d = cdir(name)
    s, data, written = make_score(name)
    arr = arrangement(name)
    missing = [x["name"] for x in arr["sections"] if x["name"] not in written]
    if missing:
        raise Failed("not finished: no source for " + ", ".join(missing))
    problems, notes = check(name, s, data, written)
    text = score.to_toml(data)
    with open(os.path.join(d, "song.toml"), "w") as f:
        f.write(text)
    title = arr.get("title", name)
    os.makedirs(os.path.join(ROOT, "songs"), exist_ok=True)
    out = os.path.join(ROOT, "songs", f"{name}.toml")
    with open(out, "w") as f:
        f.write(f"# {title}. Generated from {rel(d)}/ by `./compose.py finish {name}`:\n"
                "# edit the source there and run that again; do not edit this file.\n"
                + text.split("\n", 1)[1])
    print(f"\n{title}")
    print(s.report())
    for p in problems:
        print("PROBLEM:", p)
    print(f"song:      {rel(out)}")
    if hardware(name):
        print("recording the finished song...", flush=True)
        measured = preview(name, listen=listen)
        os.makedirs(os.path.join(ROOT, "recordings"), exist_ok=True)
        wav = os.path.join(ROOT, "recordings", f"{name}.wav")
        shutil.copy(os.path.join(d, "previews", "full.wav"), wav)
        shutil.copy(os.path.join(d, "previews", "full.wav.json"), wav + ".json")
        lines = measured.splitlines()
        print("\n".join(lines[:2]))
        if "" in lines:
            print("\n".join(lines[lines.index("") + 1:]))
        print(f"recording: {rel(wav)}")
    else:
        print("recording: none (this composition ran without the Digitone)")
    st = load_json(os.path.join(d, "state.json"), {})
    if st.get("unheard") or not st.get("hardware", True):
        print("Nobody has listened to this piece. Start with "
              f"{rel(d)}/retrospective.md: it lists what only a listener can settle.")
    print(f"guide:     {rel(d)}/listening-guide.md")


def cmd_finish(args):
    finish(args.name, args.listen)


def cmd_make(args):
    """From an idea to a finished song, unattended."""
    idea = " ".join(args.idea.split())
    if not idea:
        sys.exit("give the idea as text, in quotes")
    name = args.name
    if not name:   # carry on with an unfinished composition that has the same idea
        root = os.path.join(ROOT, "compositions")
        for n in sorted(os.listdir(root)) if os.path.isdir(root) else []:
            if load_json(os.path.join(root, n, "state.json"), {}).get("idea") == idea:
                name = n
                print(f"carrying on with {rel(cdir(n))}")
                break
        else:
            name = "new-" + (slug(idea) or "song")
    if not os.path.exists(cdir(name)):
        if not os.path.exists(args.brief):
            sys.exit(f"{args.brief}: no such file")
        create(name, "# The idea\n\n" + idea + "\n\nThis is what the piece is about. The notes below are about "
               "craft in general; where they pull another way, the idea wins.\n\n" + read(args.brief),
               args.minutes, not args.no_hardware, idea, args.template)
        print(f"created {rel(cdir(name))}")
    run = argparse.Namespace(name=name, once=False, stage=None, until=None, no_hardware=args.no_hardware,
                             listen=args.listen, auto_approve=True, model=args.model,
                             backend=getattr(args, "backend", None))
    if load_json(os.path.join(cdir(name), "state.json"))["done"].get("concept") != "passed":
        run.until = "concept"
        cmd_run(run)
        run.until = None
        titled = slug(arrangement(name).get("title", ""))
        if not args.name and titled and titled != name and not os.path.exists(cdir(titled)):
            rename(name, titled)
            print(f"the piece is called {arrangement(titled)['title']!r}: now in {rel(cdir(titled))}")
            run.name = name = titled
    cmd_run(run)
    finish(name, args.listen)


def cmd_status(args):
    st = load_json(os.path.join(cdir(args.name), "state.json"))
    if st is None:
        sys.exit(f"no composition {args.name!r}")
    for s in stages(args.name):
        print(f"{s:14s} {st['done'].get(s, 'to do')}")
    if "arrangement.json" not in os.listdir(cdir(args.name)):
        print("(the section stages appear once the concept is written)")
    print("hardware:", "yes" if st.get("hardware", True) else "no")
    if sheet(args.name):
        print(f"written to an outline of {cuesheet.clock(sheet(args.name)['seconds'])}"
              + (f", under a voice (music mixed at {underlay(args.name):g} dB)" if voice(args.name) else ""))
    if st.get("awaiting"):
        print("waiting for you to listen:", st["awaiting"])


def cmd_approve(args):
    spath = os.path.join(cdir(args.name), "state.json")
    st = load_json(spath)
    if not st or not st.get("awaiting"):
        sys.exit("nothing is waiting for approval")
    st.pop("awaiting")
    save_json(spath, st)
    print(f"approved. Next: ./compose.py run {args.name}")


def cmd_revise(args):
    spath = os.path.join(cdir(args.name), "state.json")
    st = load_json(spath)
    if st is None or args.stage not in stages(args.name):
        sys.exit(f"no stage {args.stage!r}; the stages are: {', '.join(stages(args.name)) if st else '(no composition)'}")
    st.pop("awaiting", None)
    st["done"].pop(args.stage, None)
    st.setdefault("feedback", {})[args.stage] = "- from the person who listened: " + args.notes
    save_json(spath, st)
    print(f"{args.stage} will run again with your notes. Next: ./compose.py run {args.name}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def backend_options(s):
        s.add_argument("--backend", choices=BACKENDS,
                       help="which program runs the agents: Claude Code (default) or opencode. "
                            "Remembered for the composition")

    def template_option(s):
        s.add_argument("--template", default=TEMPLATE,
                       help="the mixing session to compose for: a name in prompts/templates/, a file, or `none` "
                            f"(default {TEMPLATE}: track roles for bitwig/Digitone Harness.bwtemplate.zip)")
    s = sub.add_parser("make", help="from an idea to a finished song, unattended")
    s.add_argument("idea", help="what the piece should be, in a sentence or a paragraph")
    s.add_argument("--minutes", default="4-6", help="range the finished song must fall in (default 4-6)")
    s.add_argument("--name", help="folder and file name (default: from the title the piece is given)")
    s.add_argument("--brief", default=os.path.join(ROOT, "prompts", "briefs", "craft.md"),
                   help="craft notes to go with the idea (default prompts/briefs/craft.md)")
    s.add_argument("--no-hardware", action="store_true", help="compose from the score alone; record nothing")
    template_option(s)
    s.add_argument("--listen", action="store_true", help="play recordings through the computer as they are made")
    s.add_argument("--model", help="model for this run (opencode: PROVIDER/MODEL). "
                                   "Default: whatever the backend is set up to use")
    backend_options(s)
    s.set_defaults(fn=cmd_make)
    s = sub.add_parser("finish", help="record a completed composition and copy it to songs/ and recordings/")
    s.add_argument("name")
    s.add_argument("--listen", action="store_true")
    s.set_defaults(fn=cmd_finish)
    s = sub.add_parser("new")
    s.add_argument("name")
    s.add_argument("--brief", required=True)
    s.add_argument("--minutes", default="10-20", help="range the finished song must fall in (default 10-20)")
    template_option(s)
    s.add_argument("--no-hardware", action="store_true")
    s.add_argument("--outline", metavar="FILE.md",
                   help="a scoring outline whose times the piece must keep (see cues.py); replaces --minutes")
    s.add_argument("--narration", metavar="FILE",
                   help="with --outline: the recording the piece sits under (audio or video, read with ffmpeg)")
    s.add_argument("--underlay", type=float, metavar="DB",
                   help=f"with --narration: the gain of the music when mixed under the voice (default {UNDERLAY_DB})")
    backend_options(s)
    s.set_defaults(fn=cmd_new)
    s = sub.add_parser("run")
    s.add_argument("name")
    s.add_argument("--once", action="store_true", help="run one stage and stop")
    s.add_argument("--stage", help="run this stage (again), whatever its state")
    s.add_argument("--until", help="stop after this stage passes")
    s.add_argument("--no-hardware", action="store_true", help="from now on, do not use the Digitone")
    s.add_argument("--listen", action="store_true", help="play recordings through the computer as they are made")
    s.add_argument("--auto-approve", action="store_true",
                   help="do not stop at listening points (the result is then unheard until the end)")
    s.add_argument("--model", help="model for this run (opencode: PROVIDER/MODEL). "
                                   "Default: whatever the backend is set up to use")
    backend_options(s)
    s.set_defaults(fn=cmd_run)
    for cmd, fn in (("status", cmd_status), ("approve", cmd_approve), ("build", cmd_build)):
        s = sub.add_parser(cmd)
        s.add_argument("name")
        s.set_defaults(fn=fn)
    s = sub.add_parser("revise")
    s.add_argument("name")
    s.add_argument("stage")
    s.add_argument("notes")
    s.set_defaults(fn=cmd_revise)
    s = sub.add_parser("at", help="where times of the outline fall in the arrangement")
    s.add_argument("name")
    s.add_argument("times", nargs="+", metavar="M:SS")
    s.set_defaults(fn=cmd_at)
    s = sub.add_parser("preview")
    s.add_argument("name")
    s.add_argument("--section", help="a section name, or FIRST:LAST")
    s.add_argument("--bars", metavar="A:B")
    s.add_argument("--audition", action="store_true", help="play audition.py")
    s.add_argument("--boundary", metavar="SECTION", help="the 8 bars before and after the start of a section")
    s.add_argument("--lead-in", type=int, default=2)
    s.add_argument("--listen", action="store_true", help="also play it through the computer")
    s.set_defaults(fn=cmd_preview)
    args = ap.parse_args()
    try:
        sys.exit(args.fn(args) or 0)
    except Failed as e:
        sys.exit(f"compose.py: {e}")


if __name__ == "__main__":
    main()
