#!/usr/bin/env python3
"""Design a kit, the four track sounds and the effects, with an LLM, and
approve each sound by ear. barseq.py then writes music for the kit.

  kit.py new NAME "description" [--roles "1=lead,2=bass,3=pad,4=drums"] [--bpm 110]
  kit.py run NAME                    the interactive loop: hear each track, approve or redesign it
  kit.py status NAME                 the kit's sounds, and which are approved
  kit.py list                        the kits
  kit.py from-song SONG.toml NAME    a kit from a song's sounds and effects (all approved)

The steps of the loop, one command each:

  kit.py design NAME [--track N | --fx] ["note"]   design the kit (again), or one part of it
  kit.py play NAME [--track N] [--loop N] [--record WAV]
  kit.py approve NAME N              approve track N

The first design writes everything in one answer, so the sounds are made to
fit together. A redesign of one track shows the LLM the rest of the kit.
Each track comes with a role line (what it is and how it sounds, which is all
barseq tells its LLM about the track) and a 2-bar demo phrase to audition it.

Everything is kept in kits/NAME/: kit.json (the state), kit.toml (the kit,
rewritten at every change; it is also a song, so `digitone.py play
kits/NAME/kit.toml` plays the demos together) and logs/. Use the kit with
`barseq.py new SEQ "idea" --kit NAME`.

Backends as in barseq.py: --backend claude (default), opencode or http --url.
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

import barseq
import llm
import params
import patches
import score
import song

ROOT = os.path.dirname(os.path.abspath(__file__))
PROMPT = os.path.join(ROOT, "prompts", "kit", "kit.md")
ATTEMPTS = 3
DEMO_STEPS = 32
FEEDBACK_LIMIT = 56
DEFAULT_ROLES = barseq.DEFAULT_ROLES
KitError = llm.LLMError


# ---------------------------------------------------------------- state

def kdir(name):
    return os.path.join(ROOT, "kits", name)


def load(name):
    try:
        with open(os.path.join(kdir(name), "kit.json")) as f:
            return json.load(f)
    except FileNotFoundError:
        sys.exit(f"no kit called {name!r} (make one with `kit.py new {name} \"description\"`)")


def save(name, st):
    path = os.path.join(kdir(name), "kit.json")
    with open(path + ".tmp", "w") as f:
        json.dump(st, f, indent=1)
        f.write("\n")
    os.replace(path + ".tmp", path)
    write_kit(name, st)


def kit_path(ref):
    """A kit's kit.toml, from its name or a path."""
    if os.path.isfile(ref):
        return ref
    path = os.path.join(kdir(ref), "kit.toml")
    if os.path.isfile(path):
        return path
    names = ", ".join(list_kits()) or "none yet"
    raise FileNotFoundError(f"no kit {ref!r} (kits: {names})")


def list_kits():
    d = os.path.join(ROOT, "kits")
    return sorted(k for k in os.listdir(d) if os.path.isfile(os.path.join(d, k, "kit.toml"))) if os.path.isdir(d) else []


# ---------------------------------------------------------------- checking an answer

def whole(v, where):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 <= v <= 127:
        raise KitError(f"{where}: {v!r} must be a number from 0 to 127")
    return int(round(v))


def check_track(key, t):
    """One track's design, cleaned up. Raises KitError."""
    if not isinstance(t, dict):
        raise KitError(f"track {key}: must be an object with role, sound, demo")
    role = str(t.get("role", "")).strip()
    if not role:
        raise KitError(f"track {key}: give it a `role` line")
    sound = t.get("sound") or {}
    if not isinstance(sound, dict):
        raise KitError(f"track {key}: `sound` must be an object of parameter -> value")
    clean = {}
    for name, v in sound.items():
        if name not in params.TRACK:
            raise KitError(f"track {key}: unknown sound parameter {name!r}")
        clean[name] = whole(v, f"track {key}.sound.{name}")
    if clean.get("filter_type", 1) != 1:
        raise KitError(f"track {key}: filter_type must be 1 (0 and 2 shut the sound off)")
    transpose = t.get("transpose", 0)
    if isinstance(transpose, bool) or not isinstance(transpose, int) or not -48 <= transpose <= 48:
        raise KitError(f"track {key}: transpose must be a whole number of semitones, -48 to 48")
    demo = t.get("demo")
    if not isinstance(demo, list) or not demo:
        raise KitError(f"track {key}: give it a `demo` phrase of notes")
    notes = []
    for note in demo:
        if not isinstance(note, list) or len(note) not in (3, 4):
            raise KitError(f"track {key}: demo note {note!r} should be [step, pitch, length, velocity]")
        step, pitch, length = note[:3]
        vel = note[3] if len(note) == 4 else 100
        for what, v in (("step", step), ("length", length), ("velocity", vel)):
            if isinstance(v, bool) or not isinstance(v, (int, float)):
                raise KitError(f"track {key}: demo note {note!r}: {what} must be a number")
        if not 0 <= step < DEMO_STEPS or not 0 < length <= DEMO_STEPS or not 1 <= vel <= 127:
            raise KitError(f"track {key}: demo note {note!r}: step 0 to {DEMO_STEPS - 1}, length above 0, "
                           f"velocity 1 to 127")
        try:
            for p in (pitch if isinstance(pitch, list) else [pitch]):
                song.parse_pitch(p)
        except song.SongError as e:
            raise KitError(f"track {key}: {e}")
        notes.append([step, pitch, length, int(vel)])
    return {"role": role[:200], "sound": clean, "transpose": transpose,
            "demo": sorted(notes, key=lambda n: n[0]), "comment": str(t.get("comment", "")).strip()[:400]}


def check_fx(fx):
    if not isinstance(fx, dict):
        raise KitError("`fx` must be an object of parameter -> value")
    clean = {}
    for name, v in fx.items():
        if name not in params.FX:
            raise KitError(f"unknown effect parameter {name!r}")
        clean[name] = whole(v, f"fx.{name}")
    if clean.get("delay_feedback", 0) > FEEDBACK_LIMIT:
        raise KitError(f"delay_feedback {clean['delay_feedback']} is above {FEEDBACK_LIMIT}: the echoes would "
                       f"build up instead of fading")
    return clean


def check_answer(answer, want_fx, want_tracks):
    """The parts of an answer that were asked for: (fx or None, {key: track})."""
    if not isinstance(answer, dict):
        raise KitError("the answer is not a JSON object")
    fx = check_fx(answer["fx"]) if want_fx and "fx" in answer else None
    if want_fx and fx is None:
        raise KitError("the answer has no `fx`")
    tracks = answer.get("tracks") or {}
    if not isinstance(tracks, dict):
        raise KitError("`tracks` must be an object: track number -> design")
    out = {}
    for key in want_tracks:
        if key not in tracks:
            raise KitError(f"the answer has no design for track {key}")
        out[key] = check_track(key, tracks[key])
    return fx, out


# ---------------------------------------------------------------- the kit as a song

def kit_song(st, only=None, loops=1, demos=True):
    """The kit as a song dict: its sounds, effects and (by default) the demos.
    only: the track keys to include."""
    data = {"bpm": st["bpm"], "steps": DEMO_STEPS, "loops": loops, "clock": True}
    if st.get("fx") is not None:
        data["fx"] = dict(st["fx"])
    tracks = {}
    for key, t in sorted(st.get("tracks", {}).items(), key=lambda kv: int(kv[0])):
        if only and key not in only:
            continue
        tr = {"role": t["role"]}
        if t.get("transpose"):
            tr["transpose"] = t["transpose"]
        tr["notes"] = [list(n) for n in t["demo"]] if demos else []
        tr["sound"] = dict(t["sound"])
        tracks[key] = tr
    data["track"] = tracks
    return data


def write_kit(name, st):
    if not st.get("tracks"):
        return None
    path = os.path.join(kdir(name), "kit.toml")
    data = kit_song(st)
    text = score.to_toml(data)
    done = [k for k in sorted(st["tracks"], key=int) if k in st.get("approved", [])]
    head = [f"# Kit {name}: {st['description']}",
            f"# Made by kit.py; tracks approved: {', '.join(done) or 'none yet'}.",
            "# A kit is also a song: `digitone.py play` on this file plays each track's demo together.",
            "# Use it with: barseq.py new SEQ \"idea\" --kit " + name]
    text = text.replace("# Generated by score.py: edit the composition's source, not this file.", "\n".join(head))
    song.build(tomllib.loads(text))
    with open(path, "w") as f:
        f.write(text)
    return path


def show_track(st, key):
    t = st["tracks"].get(key)
    mark = "approved" if key in st.get("approved", []) else "waiting"
    if not t:
        return f"  track {key}: not designed yet"
    lines = [f"  track {key} ({mark}): {t['role']}"]
    lines.append("    sound: " + ", ".join(f"{k}={v}" for k, v in t["sound"].items())
                 + (f"; transpose {t['transpose']:+d}" if t.get("transpose") else ""))
    lines.append("    demo:  " + " ".join(
        f"{n[0]:g}:{'+'.join(n[1]) if isinstance(n[1], list) else n[1]}" for n in t["demo"][:16])
                 + (" ..." if len(t["demo"]) > 16 else ""))
    if t.get("comment"):
        lines.append(f"    \"{t['comment']}\"")
    return "\n".join(lines)


def show(st):
    out = [f"  fx: " + (", ".join(f"{k}={v}" for k, v in st["fx"].items()) if st.get("fx") is not None else "not designed yet")]
    out += [show_track(st, k) for k in st["roles"]]
    if st.get("comment"):
        out.append(f"  \"{st['comment']}\"")
    return "\n".join(out)


# ---------------------------------------------------------------- the prompt

def design_json(t):
    return json.dumps({k: t[k] for k in ("role", "sound", "transpose", "demo") if k in t}, separators=(",", ":"))


def prompt(st, want_fx, want_tracks, steer=""):
    roles = "\n".join(f"- Track {k}: {r}" for k, r in st["roles"].items())
    current = []
    if st.get("fx") is not None and not want_fx:
        current.append(f"Effects: {json.dumps(st['fx'], separators=(',', ':'))}")
    for k in st["roles"]:
        t = st.get("tracks", {}).get(k)
        if t and k not in want_tracks:
            mark = "approved by the listener" if k in st.get("approved", []) else "not yet approved"
            current.append(f"Track {k} ({mark}): {design_json(t)}")
    current = "\n".join(current) or "Nothing yet: design the whole kit."
    direction, parts = [], []
    if want_fx:
        parts.append("`fx`")
    if want_tracks:
        parts.append("`tracks` with " + ", ".join(f"track {k}" for k in want_tracks))
    asked = (["the effects"] if want_fx else []) + [f"track {k}" for k in want_tracks]
    direction.append(f"Design {', '.join(asked)}. Make it fit with the rest of the kit: leave room for "
                     f"each sound in register, brightness, envelope and stereo position.")
    # What is there now is being replaced, so it counts as turned down too.
    rejected = []
    for k in want_tracks:
        old = st.get("rejected", {}).get(k, []) + ([st["tracks"][k]] if k in st.get("tracks", {}) else [])
        rejected += [(f"track {k}", design_json(t), t.get("steer")) for t in old[-2:]]
    if want_fx:
        old = st.get("rejected", {}).get("fx", [])
        if st.get("fx") is not None:
            old = old + [{"fx": st["fx"], "steer": st.get("fx_steer", "")}]
        rejected += [("the effects", json.dumps(f["fx"], separators=(",", ":")), f.get("steer")) for f in old[-2:]]
    if rejected:
        direction.append("These designs were turned down by the listener. Make something different:")
        direction += [f"- {what}: {d}" + (f"  (note given: {s})" if s else "") for what, d, s in rejected]
    if steer:
        direction.append(f"What the listener asks for: {steer}")
    return string.Template(open(PROMPT).read()).substitute(
        description=st["description"], bpm=f"{st['bpm']:g}", roles=roles, current=current,
        direction="\n".join(direction), parts=" and ".join(parts),
        init=json.dumps(params.INIT, separators=(",", ":")),
        fx_init=json.dumps(params.FX_INIT, separators=(",", ":")),
        kick=json.dumps(patches.KICK, separators=(",", ":")), hat=json.dumps(patches.HAT, separators=(",", ":")))


# ---------------------------------------------------------------- designing

def ask(st, text, name, label):
    return llm.ask(st, text, os.path.join(kdir(name), "logs"), label, title=f"kit {name}")


def design(name, st, want_fx, want_tracks, steer=""):
    """Design the effects and/or these tracks; each replaces what was there,
    which counts as turned down. Unusable answers go back with the problem."""
    base = prompt(st, want_fx, want_tracks, steer)
    label = "-".join((["fx"] if want_fx else []) + [f"t{k}" for k in want_tracks]) or "kit"
    text, t0 = base, time.time()
    for attempt in range(1, ATTEMPTS + 1):
        answer = ask(st, text, name, label)
        try:
            fx, tracks = check_answer(llm.parse_answer(answer), want_fx, want_tracks)
            trial = dict(st, fx=fx if want_fx else st.get("fx"), tracks={**st.get("tracks", {}), **tracks})
            data = kit_song(trial)
            song.build(data)
            peak, over = song.voice_load(data)
            if over and attempt < ATTEMPTS:
                raise KitError(f"the demos together need up to {peak} voices (counting releases), but the "
                               f"Digitone has {song.VOICES}: shorten releases or demo notes, or use smaller chords")
        except (KitError, song.SongError) as e:
            print(f"  attempt {attempt}: {e}", file=sys.stderr)
            text = (base + f"\n\n## Your last answer could not be used\n\n{answer.strip()[:6000]}\n\n"
                    f"The problem: {e}\nAnswer again, with only the JSON object.")
            continue
        rej = st.setdefault("rejected", {})
        if want_fx:
            if st.get("fx") is not None:
                rej.setdefault("fx", []).append({"fx": st["fx"], "steer": st.get("fx_steer", "")})
            st["fx"], st["fx_steer"] = fx, steer
        for k, t in tracks.items():
            if k in st.get("tracks", {}):
                rej.setdefault(k, []).append(st["tracks"][k])
            t["steer"] = steer
            st.setdefault("tracks", {})[k] = t
            if k in st.get("approved", []):
                st["approved"].remove(k)
        answer_comment = ""
        try:
            answer_comment = str(llm.parse_answer(answer).get("comment", "")).strip()[:300]
        except KitError:
            pass
        if answer_comment and (want_fx or len(want_tracks) == len(st["roles"])):
            st["comment"] = answer_comment
        save(name, st)
        print(f"  designed in {time.time() - t0:.0f} s", file=sys.stderr)
        return
    raise KitError(f"no usable design after {ATTEMPTS} answers (see kits/{name}/logs/)")


def approve(name, st, key):
    if key not in st.get("tracks", {}):
        raise KitError(f"track {key} is not designed yet")
    st.setdefault("approved", [])
    if key not in st["approved"]:
        st["approved"].append(key)
    st.setdefault("rejected", {}).pop(key, None)
    save(name, st)


def pending(st):
    """Tracks not yet approved, in order."""
    return [k for k in st["roles"] if k not in st.get("approved", [])]


# ---------------------------------------------------------------- listening

def play(player, st, key=None, loops=1, record=None):
    """Play one track's demo (key) or all of them together."""
    data = kit_song(st, only=[key] if key else None, loops=loops)
    label = (f"track {key} " if key else "all tracks ") + (f"x{loops} " if loops > 1 else "")
    player.play(data, label, record=record)


# ---------------------------------------------------------------- commands

def cmd_new(args):
    d = kdir(args.name)
    if os.path.exists(os.path.join(d, "kit.json")):
        sys.exit(f"kits/{args.name} already exists")
    roles = barseq.parse_roles(args.roles) if args.roles else dict(DEFAULT_ROLES)
    st = {"description": args.description, "roles": roles, "bpm": args.bpm, "fx": None, "tracks": {},
          "approved": [], "rejected": {}, "backend": args.backend or "claude"}
    for k in ("model", "url"):
        if getattr(args, k):
            st[k] = getattr(args, k)
    os.makedirs(d, exist_ok=True)
    save(args.name, st)
    print(f"kits/{args.name}: {', '.join(f'{k}={r}' for k, r in roles.items())}, demos at {args.bpm:g} bpm, "
          f"designed by {st['backend']}")
    print(f"next: ./kit.py run {args.name}")


def set_backend(st, args):
    for k in ("backend", "model", "url"):
        if getattr(args, k, None):
            st[k] = getattr(args, k)


def cmd_status(args):
    st = load(args.name)
    print(f"{args.name}: {st['description']}")
    print(f"approved: {', '.join(st.get('approved', [])) or 'none'} of {', '.join(st['roles'])}")
    print(show(st))


def cmd_list(args):
    for k in list_kits():
        try:
            with open(os.path.join(kdir(k), "kit.json")) as f:
                st = json.load(f)
            done = len(st.get("approved", []))
            print(f"{k:20s} {done}/{len(st['roles'])} approved  {st['description']}")
        except (OSError, ValueError):
            print(f"{k:20s} (kit.toml only)")


def parts(args, st):
    if args.fx:
        return True, []
    if args.track:
        if str(args.track) not in st["roles"]:
            sys.exit(f"there is no track {args.track}: the kit has {', '.join(st['roles'])}")
        return False, [str(args.track)]
    return st.get("fx") is None or not st.get("tracks"), pending(st) or list(st["roles"])


def cmd_design(args):
    st = load(args.name)
    set_backend(st, args)
    want_fx, want_tracks = parts(args, st)
    try:
        design(args.name, st, want_fx, want_tracks, args.note or "")
    except KitError as e:
        sys.exit(str(e))
    print(show(st))


def cmd_approve(args):
    st = load(args.name)
    try:
        approve(args.name, st, str(args.track))
    except KitError as e:
        sys.exit(str(e))
    left = pending(st)
    print(f"track {args.track} approved; " + (f"waiting: {', '.join(left)}" if left else "the kit is done"))


def cmd_play(args):
    st = load(args.name)
    if not st.get("tracks"):
        sys.exit("nothing designed yet")
    player = barseq.Player(not args.no_listen, args.dry_run)
    try:
        play(player, st, str(args.track) if args.track else None, args.loop or 1, args.record)
    finally:
        player.close()


def cmd_from_song(args):
    d = kdir(args.name)
    if os.path.exists(os.path.join(d, "kit.json")):
        sys.exit(f"kits/{args.name} already exists")
    try:
        with open(args.song) as f:
            text = f.read()
        data = tomllib.loads(text)
    except (OSError, tomllib.TOMLDecodeError) as e:
        sys.exit(f"{args.song}: {e}")
    comments = barseq.track_comments(text)
    roles, tracks = {}, {}
    for key, tr in sorted(data.get("track", {}).items(), key=lambda kv: int(kv[0])):
        if "sound" not in tr:
            continue
        demo = [n for n in tr.get("notes", []) if n[0] < DEMO_STEPS][:64]
        demo = [[n[0], n[1], min(n[2], DEMO_STEPS), n[3] if len(n) > 3 else 100] for n in demo] or [[0, "C4", 4, 100]]
        roles[key] = tr.get("role") or comments.get(key, f"track {key}")
        tracks[key] = {"role": roles[key], "sound": dict(tr["sound"]), "transpose": tr.get("transpose", 0),
                       "demo": demo, "comment": f"from {args.song}"}
    if not tracks:
        sys.exit(f"{args.song} has no track with a `sound` table")
    fx = {k: v for k, v in data.get("fx", {}).items() if k not in ("automation", "channel")} if "fx" in data else {}
    st = {"description": f"the sounds of {args.song}", "roles": roles, "bpm": data.get("bpm", 120), "fx": fx,
          "tracks": tracks, "approved": list(tracks), "rejected": {}, "backend": "claude"}
    os.makedirs(d, exist_ok=True)
    try:
        save(args.name, st)
    except song.SongError as e:
        sys.exit(f"{args.song}: {e}")
    print(f"kits/{args.name}: {len(tracks)} tracks from {args.song}")
    print(show(st))


KEYS = """  enter  play this track's demo                 t  play all tracks together
  1-4    go to that track and play it           l  loop this track's demo
  a      approve this track, go to the next     m  measure: play this track and record its level
  r      redesign this track (asks for a note)  f  redesign the effects (asks for a note)
  k      redesign every track not approved      e  edit this track by hand ($EDITOR)
  s      show the kit                           q  quit (all is saved; `run` resumes)"""


def edit_track(st, key):
    t = st["tracks"][key]
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump({k: t[k] for k in ("role", "sound", "transpose", "demo", "comment")}, f, indent=1)
        path = f.name
    try:
        editor = os.environ.get("VISUAL") or os.environ.get("EDITOR") or "vi"
        subprocess.run(shlex.split(editor) + [path])
        with open(path) as f:
            new = check_track(key, json.load(f))
        song.build(kit_song(dict(st, tracks={**st["tracks"], key: new})))
    except (ValueError, song.SongError) as e:
        raise KitError(f"not kept: {e}")
    finally:
        os.remove(path)
    new["steer"] = (t.get("steer", "") + " (edited by hand)").strip()
    return new


def cmd_run(args):
    st = load(args.name)
    set_backend(st, args)
    save(args.name, st)
    player = barseq.Player(not args.no_listen, args.dry_run)
    print(f"{args.name}: {st['description']}\nKeys:\n{KEYS}")
    try:
        run_loop(args, st, player)
    except (KeyboardInterrupt, EOFError):
        print()
    finally:
        player.close()
    if st.get("tracks"):
        print(f"kit in kits/{args.name}/kit.toml; use it with ./barseq.py new SEQ \"idea\" --kit {args.name}")


def run_loop(args, st, player):
    name = args.name

    def listen(key, loops=1, record=None):
        try:
            play(player, st, key, loops, record)
        except (KitError, song.SongError) as e:
            print(f"  {e}")

    def redo(want_fx, want_tracks, steer=""):
        what = (["effects"] if want_fx else []) + [f"track {k}" for k in want_tracks]
        print(f"\ndesigning {', '.join(what)}" + (f" ({steer})" if steer else "") + "...")
        try:
            design(name, st, want_fx, want_tracks, steer)
        except KitError as e:
            print(f"  {e}")
            return False
        return True

    if not st.get("tracks") or st.get("fx") is None:
        if not redo(st.get("fx") is None, [k for k in st["roles"] if k not in st.get("tracks", {})]):
            return
        print(show(st))
    focus = (pending(st) or list(st["roles"]))[0]
    if not args.no_autoplay and pending(st):
        print(show_track(st, focus))
        listen(focus)
    while True:
        left = pending(st)
        key = input(f"track {focus}{' (approved)' if focus not in left else ''}> ").strip()
        cmd, _, rest = key.partition(" ")
        cmd = cmd.lower()
        if cmd in ("", "p"):
            listen(focus)
        elif cmd in st["roles"]:
            focus = cmd
            print(show_track(st, focus))
            listen(focus)
        elif cmd == "t":
            listen(None)
        elif cmd == "l":
            listen(focus, 4)
        elif cmd == "m":
            os.makedirs(os.path.join(kdir(name), "previews"), exist_ok=True)
            listen(focus, 1, os.path.join(kdir(name), "previews", f"track-{focus}.wav"))
        elif cmd == "a":
            approve(name, st, focus)
            left = pending(st)
            if not left:
                print(f"  all tracks approved: the kit is done (kits/{name}/kit.toml).")
                print("  keep listening and changing it, or q to quit")
                continue
            focus = left[0]
            print(show_track(st, focus))
            if not args.no_autoplay:
                listen(focus)
        elif cmd in ("r", "f", "k"):
            steer = rest.strip() or input("  note for the redesign (enter for none): ").strip()
            if cmd == "r":
                ok = redo(False, [focus], steer)
            elif cmd == "f":
                ok = redo(True, [], steer)
            else:
                ok = redo(False, pending(st) or list(st["roles"]), steer)
            if ok:
                print(show(st) if cmd != "r" else show_track(st, focus))
                if not args.no_autoplay:
                    listen(focus if cmd == "r" else None)
        elif cmd == "e":
            try:
                st["tracks"][focus] = edit_track(st, focus)
                if focus in st.get("approved", []):
                    st["approved"].remove(focus)
                save(name, st)
                print(show_track(st, focus))
                listen(focus)
            except KitError as e:
                print(f"  {e}")
        elif cmd == "s":
            print(show(st))
        elif cmd == "q":
            return
        else:
            print(KEYS)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def backend_args(s):
        s.add_argument("--backend", choices=llm.BACKENDS, help="what designs the sounds (remembered)")
        s.add_argument("--model", help="model name for the backend (remembered)")
        s.add_argument("--url", help="http backend: the server's base URL, like http://HOST:8012/v1 (remembered)")

    def play_args(s):
        s.add_argument("--no-listen", action="store_true",
                       help="do not route the Digitone's sound to the computer's output")
        s.add_argument("--dry-run", action="store_true", help="print the MIDI events instead of playing")

    s = sub.add_parser("new", help="start a kit")
    s.add_argument("name")
    s.add_argument("description", help="what the kit is for: style, mood, what each track should sound like")
    s.add_argument("--roles", help='what each track is: "1=lead,2=bass,3=pad,4=drums" (default: those four)')
    s.add_argument("--bpm", type=float, default=120, help="tempo of the demos (default 120)")
    backend_args(s)
    s.set_defaults(fn=cmd_new)

    s = sub.add_parser("run", help="the interactive loop")
    s.add_argument("name")
    s.add_argument("--no-autoplay", action="store_true", help="do not play each new design as soon as it is made")
    backend_args(s)
    play_args(s)
    s.set_defaults(fn=cmd_run)

    s = sub.add_parser("status", help="the kit's sounds")
    s.add_argument("name")
    s.set_defaults(fn=cmd_status)

    sub.add_parser("list", help="the kits").set_defaults(fn=cmd_list)

    s = sub.add_parser("design", help="design the kit (again), or one part of it")
    s.add_argument("name")
    s.add_argument("note", nargs="?", help="what to change")
    g = s.add_mutually_exclusive_group()
    g.add_argument("--track", type=int, help="only this track")
    g.add_argument("--fx", action="store_true", help="only the effects")
    backend_args(s)
    s.set_defaults(fn=cmd_design)

    s = sub.add_parser("play", help="play the demos")
    s.add_argument("name")
    s.add_argument("--track", type=int, help="only this track")
    s.add_argument("--loop", type=int, metavar="N", help="N times")
    s.add_argument("--record", metavar="WAV", help="record it and print the level")
    play_args(s)
    s.set_defaults(fn=cmd_play)

    s = sub.add_parser("approve", help="approve a track")
    s.add_argument("name")
    s.add_argument("track", type=int)
    s.set_defaults(fn=cmd_approve)

    s = sub.add_parser("from-song", help="a kit from a song's sounds and effects")
    s.add_argument("song")
    s.add_argument("name")
    s.set_defaults(fn=cmd_from_song)

    args = p.parse_args()
    if getattr(args, "name", None) and not re.fullmatch(r"[\w.-]+", args.name):
        sys.exit("a name may use letters, digits, '.', '-' and '_'")
    sys.stdout.reconfigure(line_buffering=True)
    try:
        import readline  # noqa: F401
    except ImportError:
        pass
    args.fn(args)


if __name__ == "__main__":
    main()
