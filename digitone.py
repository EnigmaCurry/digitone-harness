#!/usr/bin/env python3
"""Digitone harness. Standard library only.

  digitone.py info                   show how Linux sees the Digitone
  digitone.py params                 list parameter names and CC numbers
  digitone.py play SONG.toml         play a song file (see README.md)
  digitone.py stems SONG.toml DIR    record each track on its own into DIR
  digitone.py export SONG.toml OUT.mid   write the song as a MIDI file, one channel per track
  digitone.py tempo BPM              set the Digitone's tempo (by MIDI clock)
  digitone.py note [--note C4]       play one note on a track
  digitone.py set NAME VALUE         set one sound parameter (0-127)
  digitone.py probe NAME             record a note at two values of a
                                     parameter and compare the sound
  digitone.py record OUT.wav         record the Digitone's USB audio
  digitone.py monitor                print MIDI coming from the Digitone

`play` and `note` take --record OUT.wav to capture what was played.
While `play`, `stems` and `note` run, the Digitone's sound is routed to the
computer's default output so you can hear it (--no-listen turns that off).
Recording needs the Digitone in USB AUDIO/MIDI mode.
"""
import argparse
import array
import atexit
import ctypes
import errno
import json
import math
import os
import re
import select
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import wave

import params
import analyze as analysis
import song


def die_with_parent():
    """Run in a child process before it starts: have the kernel stop it when
    this program dies, however that happens, so that a recording or a route to
    the speakers is never left running."""
    ctypes.CDLL(None).prctl(1, signal.SIGTERM)  # 1 = PR_SET_PDEATHSIG


def find_card():
    """Return the ALSA card number of the Digitone, or None."""
    with open("/proc/asound/cards") as f:
        for line in f:
            m = re.match(r"\s*(\d+)\s+\[.*Digitone", line)
            if m:
                return int(m.group(1))
    return None


def has_audio(card):
    return os.path.exists(f"/proc/asound/card{card}/stream0")


class Midi:
    def __init__(self):
        card = find_card()
        if card is None:
            sys.exit("Digitone not found. Is it plugged in and switched on?")
        self.card = card
        try:
            self.fd = os.open(f"/dev/snd/midiC{card}D0", os.O_RDWR | os.O_NONBLOCK)
        except OSError as e:
            if e.errno != errno.EBUSY:
                raise
            sys.exit("The Digitone's MIDI port is in use by another program, probably another\n"
                     "digitone.py. Only one can use it at a time: wait for it to finish.")

    def send(self, *data):
        os.write(self.fd, bytes(data))

    def note_on(self, ch, note, vel=100):
        self.send(0x90 | (ch - 1), note, vel)

    def note_off(self, ch, note):
        self.send(0x80 | (ch - 1), note, 0)

    def cc(self, ch, num, val):
        self.send(0xB0 | (ch - 1), num, max(0, min(127, int(val))))

    def nrpn(self, ch, name, value):
        """Set a parameter by NRPN. value: 0 to 127, fractions allowed."""
        self.send(*song.nrpn_message(ch - 1, params.NRPN[name], song.fine(value)))

    def read(self, timeout):
        if select.select([self.fd], [], [], timeout)[0]:
            return os.read(self.fd, 4096)
        return b""


class Recorder:
    """Records the Digitone's stereo USB audio through PipeWire."""

    def __init__(self, path, card):
        if not has_audio(card):
            sys.exit(
                "The Digitone has no audio stream: it is in Overbridge mode.\n"
                "On the Digitone: SETTINGS > SYSTEM > USB CONFIG > USB AUDIO/MIDI"
            )
        if not shutil.which("pw-record"):
            sys.exit("pw-record not found (PipeWire is required to record).")
        self.path = path
        self.started = time.monotonic()
        self.proc = subprocess.Popen(
            ["pw-record", "--target", pipewire_source(), "--rate", "48000",
             "--channels", "2", "--format", "s16", path],
            stderr=subprocess.PIPE, preexec_fn=die_with_parent,
        )
        time.sleep(0.5)  # let the stream start before any notes play
        if self.proc.poll() is not None:
            sys.exit("pw-record failed: " + self.proc.stderr.read().decode())

    def stop(self, tail=1.5):
        """Keep recording for `tail` seconds (release and effects), then stop."""
        time.sleep(tail)
        self.proc.terminate()
        self.proc.wait()
        return analyze(self.path)


class Clock:
    """Sends MIDI clock to the Digitone from a background thread.

    The Digitone takes its tempo from incoming clock (measured: no Start
    message is needed, so its own sequencer stays stopped) and keeps that tempo
    afterwards. Its delay time and LFO speeds are counted in that tempo.
    """

    # Measured: after the clock starts or changes tempo, echoes are irregular
    # for a few seconds. Four seconds was always enough.
    LEAD = 4.0

    def __init__(self, midi, bpm):
        self.bpm, self.thread = bpm, None
        if bpm:
            self.halt = threading.Event()
            self.thread = threading.Thread(target=self.run, args=(midi, 60 / bpm / 24), daemon=True)
            self.thread.start()

    def run(self, midi, tick):
        due = time.monotonic()
        while not self.halt.wait(max(0, due - time.monotonic())):
            midi.send(0xF8)
            due += tick

    def stop(self):
        if self.thread:
            self.halt.set()
            self.thread.join()
            self.thread = None


def start_clock(midi, data, setup):
    """Start the song's clock, if it asks for one, and wait for the Digitone
    to settle on the tempo. Sends `setup` first when it does, and returns what
    is left of `setup` to send."""
    clock = Clock(midi, song.clock_bpm(data))
    if clock.thread:
        print(f"clock: {clock.bpm:g} bpm, starting in {Clock.LEAD:g} s", file=sys.stderr)
        for msg in setup:
            midi.send(*msg)
        setup = []
        try:
            time.sleep(Clock.LEAD)
        except KeyboardInterrupt:
            clock.stop()
            sys.exit("stopped")
    return clock, setup


class Monitor:
    """Lets you hear the Digitone through the computer while it plays.

    Over USB the Digitone's sound only reaches the computer as an input, so
    nothing is heard unless it is routed to an output. This routes it to the
    default output for as long as the object lives.
    """

    def __init__(self, card, enabled=True):
        self.proc = None
        if enabled and has_audio(card) and shutil.which("pw-loopback"):
            self.proc = subprocess.Popen(
                ["pw-loopback", "--name", "digitone-monitor", "--capture", pipewire_source()],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, preexec_fn=die_with_parent,
            )
            atexit.register(self.stop)
            time.sleep(0.3)  # let the route come up before the first note

    def stop(self, tail=0.0):
        """Keep listening for `tail` seconds (release and effects), then stop."""
        if self.proc:
            time.sleep(tail)
            self.proc.terminate()
            self.proc.wait()
            self.proc = None


def pipewire_source():
    out = subprocess.run(["pw-cli", "ls", "Node"], capture_output=True, text=True).stdout
    names = re.findall(r'node\.name = "(alsa_input[^"]*Digitone[^"]*)"', out)
    if not names:
        sys.exit("No PipeWire capture node for the Digitone was found.")
    return names[0]


def analyze(path):
    """Return level and brightness stats for a 16-bit WAV file.

    Brightness is the zero-crossing rate of the left channel in crossings per
    second: a rough stand-in for spectral content that needs no FFT.
    """
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2:
            sys.exit(f"{path}: expected 16-bit audio")
        rate, frames, chans = w.getframerate(), w.getnframes(), w.getnchannels()
        samples = array.array("h", w.readframes(frames))
    if not samples:
        return {"seconds": 0.0, "peak_db": -math.inf, "rms_db": -math.inf, "zero_cross": 0.0}
    db = lambda x: 20 * math.log10(x) if x > 0 else -math.inf
    left = samples[::chans]
    crossings = sum(1 for a, b in zip(left, left[1:]) if (a < 0) != (b < 0))
    return {
        "seconds": frames / rate,
        "peak_db": db(max(abs(s) for s in samples) / 32768),
        "rms_db": db(math.sqrt(sum(s * s for s in samples) / len(samples)) / 32768),
        "zero_cross": crossings / (frames / rate),
    }


def show(label, s):
    print(f"{label}: {s['seconds']:.2f}s, peak {s['peak_db']:.1f} dBFS, "
          f"rms {s['rms_db']:.1f} dBFS, {s['zero_cross']:.0f} zero crossings/s")


def cmd_info(args):
    card = find_card()
    if card is None:
        sys.exit("Digitone not found.")
    print(f"ALSA card {card}, MIDI device /dev/snd/midiC{card}D0")
    if has_audio(card):
        print(f"USB audio: available ({pipewire_source()})")
    else:
        print("USB audio: not available (Overbridge mode). To enable it, on the")
        print("Digitone: SETTINGS > SYSTEM > USB CONFIG > USB AUDIO/MIDI")


def cmd_params(args):
    for title, table in (("Track parameters (track channel)", params.TRACK),
                         ("FX parameters (FX channel)", params.FX)):
        print(title)
        for name, num in table.items():
            print(f"  {name:20s} CC {num}")


ROOT = os.path.dirname(os.path.abspath(__file__))


def kit_file(ref):
    """A kit's kit.toml, from its name (kits/NAME/) or a path."""
    if os.path.isfile(ref):
        return ref
    path = os.path.join(ROOT, "kits", ref, "kit.toml")
    if os.path.isfile(path):
        return path
    d = os.path.join(ROOT, "kits")
    names = sorted(k for k in os.listdir(d) if os.path.isfile(os.path.join(d, k, "kit.toml"))) if os.path.isdir(d) else []
    raise song.SongError(f"no kit {ref!r} (kits: {', '.join(names) or 'none'})")


def load_song(args):
    """The song, with the sounds of --kit if one is given."""
    data = song.load(args.song)
    if getattr(args, "kit", None):
        data, notes = song.with_kit(data, song.load(kit_file(args.kit)))
        print(f"sounds and effects from kit {args.kit}", file=sys.stderr)
        for line in notes:
            print(f"  {line}", file=sys.stderr)
    return data


def cmd_play(args):
    try:
        data = load_song(args)
        setup, events, duration = song.build(data)
        song.clock_bpm(data)
        song.pattern_message(data)
    except (song.SongError, OSError) as e:
        sys.exit(f"{args.song}: {e}")
    peak, overloads = song.voice_load(data)
    if overloads:
        where = ", ".join(f"step {s:g}" for s, _ in overloads[:6])
        more = f" and {len(overloads) - 6} more" if len(overloads) > 6 else ""
        print(f"warning: up to {peak} voices at once, but the Digitone has {song.VOICES}. "
              f"Notes will be cut off at {where}{more}.", file=sys.stderr)
    else:
        print(f"voices: up to {peak} of {song.VOICES} at once", file=sys.stderr)
    if song.feedback_peak(data) > song.FEEDBACK_LIMIT:
        print(f"warning: delay_feedback reaches {song.feedback_peak(data):g}. Above about "
              f"{song.FEEDBACK_LIMIT} the echoes can grow instead of fading, up to full volume.", file=sys.stderr)
    first_step = 0
    if args.bars or args.section:
        try:
            first_step, last_step = song.step_range(data, args.bars, args.section, args.lead_in)
        except song.SongError as e:
            sys.exit(f"{args.song}: {e}")
        t0, t1 = first_step * song.step_seconds(data), last_step * song.step_seconds(data)
        chase, events = song.window(events, t0, t1)
        setup, duration = setup + chase, t1 - t0
        per_bar = song.bar_steps(data)
        print(f"playing bars {first_step // per_bar + 1} to {(last_step - 1) // per_bar + 1} "
              f"({duration:.0f} s)", file=sys.stderr)
    if args.check:
        print(f"ok: {duration / 60:.1f} minutes, {len(setup)} setup messages, {len(events)} events")
        return
    if args.dry_run:
        print(song.describe(setup, events, duration))
        if song.clock_bpm(data):
            print(f"clock: {song.clock_bpm(data):g} bpm")
        return
    midi = Midi()
    listen = Monitor(midi.card, not args.no_listen)
    select_pattern(midi, data)
    clock, setup = start_clock(midi, data, setup)
    rec = Recorder(args.record, midi.card) if args.record else None
    tail = args.tail
    for msg in setup:
        midi.send(*msg)
    start = time.monotonic() + 0.05  # let the sound settle before the first note
    try:
        song.play(midi, [], events, duration, start=start)
    except KeyboardInterrupt:
        print("stopped")
        tail = 0.0
    if rec:
        show(args.record, rec.stop(tail))
        tail = 0.0
        # What `analyze` needs to find the bars in the recording.
        per_bar = song.bar_steps(data)
        with open(args.record + ".json", "w") as f:
            json.dump({"song": args.song, "bpm": data.get("bpm", 120),
                       "steps_per_beat": data.get("steps_per_beat", 4),
                       "beats_per_bar": data.get("beats_per_bar", 4),
                       # measured: the recording starts about 70 ms after pw-record is launched
                       "song_start": round(start - rec.started - 0.07, 3),
                       "first_bar": first_step // per_bar + 1,
                       "bars": math.ceil(duration / song.step_seconds(data) / per_bar),
                       "sections": song.sections(data)}, f, indent=1)
    listen.stop(tail)
    clock.stop()  # after the tail: the echoes keep time with the clock


# A sync click: a short, dry, high note played a fixed time before each pass of
# `stems --sync`. Each stem is cut by where its click is heard in the
# recording, not by the computer's clock, so stems recorded in different runs
# start at the same instant of the song.
SYNC_GAP = 2.0     # seconds from the click to the first step of the pass
SYNC_LEAD = 0.5    # seconds of each stem before that first step
SYNC_NOTE = 96     # C7
SYNC_SOUND = params.INIT | {"amp_decay": 10, "amp_sustain": 0, "amp_release": 5, "phase_reset": 1}
SYNC_FLOOR = 200   # a click quieter than this (of 32768) is not trusted; measured: it peaks near 2100


def find_click(samples, rate, expected, window=0.4):
    """Index of the sample at which a click starts, near `expected` seconds
    into one channel of a recording, or None if there is no click there."""
    lo = max(0, int((expected - window) * rate))
    seg = samples[lo:int((expected + window) * rate)]
    peak = max((abs(x) for x in seg), default=0)
    if peak < SYNC_FLOOR:
        return None
    return lo + next(i for i, x in enumerate(seg) if abs(x) >= peak // 4)


def sync_click(midi, ch):
    """Play the click on a track (0-15). Returns the time it was sent."""
    for name, v in SYNC_SOUND.items():
        midi.send(*song.set_message(ch, params.TRACK, name, v, name))
    time.sleep(0.2)
    at = time.monotonic()
    midi.send(0x90 | ch, SYNC_NOTE, 127)
    time.sleep(0.05)
    midi.send(0x80 | ch, SYNC_NOTE, 0)
    time.sleep(0.25)   # let it die away before the song's own sound replaces it
    return at


def stem_tracks(data, events, only=None):
    """[(track key, its events)] for the tracks that play notes; `only` picks some of them.
    A track's events are its own plus the effects automation, which every pass needs."""
    fx_ch = data.get("fx", {}).get("channel", 9) - 1
    out = []
    for key, track in sorted(data.get("track", {}).items()):
        ch = track.get("channel", int(key)) - 1
        own = [e for e in events if e[2][0] & 0x0F == ch or (e[2][0] & 0x0F == fx_ch and e[1] == song.CC)]
        if any(e[1] == song.ON for e in own) and (only is None or key in only):
            out.append((key, own))
    return out


def cmd_stems(args):
    """Record each track on its own, in one continuous recording cut into
    slots, so that the stems line up with each other sample for sample."""
    try:
        data = load_song(args)
        setup, events, duration = song.build(data)
        song.clock_bpm(data)
        song.pattern_message(data)
    except (song.SongError, OSError) as e:
        sys.exit(f"{args.song}: {e}")
    only = set(args.tracks.split(",")) if args.tracks else None
    tracks = stem_tracks(data, events, only)
    if only and only - {k for k, _ in tracks}:
        sys.exit(f"{args.song}: no notes on track {', '.join(sorted(only - {k for k, _ in tracks}))}")
    if not tracks:
        sys.exit(f"{args.song}: no track has any notes")
    if args.sync and any("sound" not in t for t in data["track"].values()):
        sys.exit(f"{args.song}: --sync plays its click on a track and then sets the song's sounds again, "
                 "so every track needs a `sound` table")
    slot = duration + args.tail + (SYNC_GAP + 0.5 if args.sync else 0)
    print(f"{len(tracks)} stems, {slot:.0f} s each: about {len(tracks) * slot / 60:.1f} minutes")

    os.makedirs(args.outdir, exist_ok=True)
    midi = Midi()
    listen = Monitor(midi.card, not args.no_listen)
    select_pattern(midi, data)
    every_pass = list(setup)
    clock, setup = start_clock(midi, data, setup)
    click_ch = data["track"][tracks[0][0]].get("channel", int(tracks[0][0])) - 1
    clicks = []    # seconds into the recording at which each click was sent, roughly
    with tempfile.TemporaryDirectory() as tmp:
        whole = os.path.join(tmp, "stems.wav")
        rec = Recorder(whole, midi.card)
        base = time.monotonic() + 0.05
        try:
            for i, (key, own) in enumerate(tracks):
                print(f"track {key}...")
                if args.sync:
                    at = sync_click(midi, click_ch)
                    clicks.append(at - rec.started - 0.07)
                    song.play(midi, every_pass, own, duration, start=at + SYNC_GAP)
                    time.sleep(max(0, at + SYNC_GAP + duration + args.tail - time.monotonic()))
                else:
                    # Sounds and effects are set once; every pass plays through them.
                    song.play(midi, setup if i == 0 else [], own, duration, start=base + i * slot)
        except KeyboardInterrupt:
            rec.proc.terminate()
            listen.stop()
            sys.exit("stopped: no stems written")
        rec.stop(0.3 if args.sync else max(0, base + len(tracks) * slot - time.monotonic()))
        listen.stop()
        clock.stop()

        with wave.open(whole, "rb") as w:
            fmt, rate = w.getparams(), w.getframerate()
            frames = w.readframes(w.getnframes())
    size = fmt.sampwidth * fmt.nchannels
    for i, (key, _) in enumerate(tracks):
        if args.sync:
            # From SYNC_LEAD before the first step, counted from where the click is heard.
            lo = max(0, int((clicks[i] - 0.5) * rate))
            near = array.array("h", frames[lo * size:int((clicks[i] + 0.5) * rate) * size])[::fmt.nchannels]
            found = find_click(near, rate, clicks[i] - lo / rate)
            if found is None:
                print(f"warning: no sync click found for track {key}: cut by the clock instead, "
                      "so this stem may be some milliseconds off", file=sys.stderr)
                found = round(clicks[i] * rate) - lo
            first = lo + found + round((SYNC_GAP - SYNC_LEAD) * rate)
            a, b = first * size, (first + round((SYNC_LEAD + duration + args.tail) * rate)) * size
        else:
            # Slot i of the recording. Each stem keeps the same short lead-in.
            a, b = round(i * slot * rate) * size, round((i + 1) * slot * rate) * size
        path = os.path.join(args.outdir, f"track-{key}.wav")
        with wave.open(path, "wb") as out:
            out.setparams(fmt)
            out.writeframes(frames[a:b].ljust(b - a, b"\0"))
        show(path, analyze(path))


def cmd_export(args):
    try:
        data = load_song(args)
        if args.bend and not args.notes_only:
            sys.exit("--bend goes with --notes-only (without it pitch bend is already in the file)")
        blob = song.midi_file(data, args.notes_only, args.fx, os.path.splitext(os.path.basename(args.song))[0],
                              bend=args.bend)
    except (song.SongError, OSError) as e:
        sys.exit(f"{args.song}: {e}")
    with open(args.out, "wb") as f:
        f.write(blob)
    n = int.from_bytes(blob[10:12], "big") - 1
    print(f"{args.out}: {n} tracks, {len(blob) / 1024:.0f} kB, {data.get('bpm', 120):g} bpm"
          + (", notes and pitch bend" if args.bend else ", notes only" if args.notes_only
             else ", with sounds, pitch bend and automation"))


PATTERN_WAIT = 1.0  # seconds for the Digitone to change pattern before it is sent a sound


def select_pattern(midi, data):
    """Switch the Digitone to the song's `pattern`, if it names one."""
    msg = song.pattern_message(data)
    if msg:
        midi.send(*msg)
        time.sleep(PATTERN_WAIT)


def cmd_pattern(args):
    """Select a pattern on the Digitone by program change."""
    try:
        msg = song.pattern_message({"pattern": int(args.pattern) if args.pattern.isdigit() else args.pattern,
                                    "pattern_channel": args.channel})
    except song.SongError as e:
        sys.exit(str(e))
    Midi().send(*msg)
    print(f"Sent program change {msg[1]} on channel {args.channel}. The Digitone follows it only if "
          "PROG CH RECEIVE is on (SETTINGS > MIDI CONFIG > SYNC).")


def cmd_analyze(args):
    """Measure a recording bar by bar."""
    try:
        m = analysis.measure(args.wav, bpm=args.bpm, offset=args.offset, group=args.group)
    except (OSError, ValueError, wave.Error) as e:
        sys.exit(str(e))
    print(analysis.report(m))


def cmd_tempo(args):
    """Set the Digitone's tempo by sending it clock for a few seconds."""
    clock = Clock(Midi(), args.bpm)
    time.sleep(Clock.LEAD)
    clock.stop()
    print(f"The Digitone's tempo is now {args.bpm:g} bpm. It keeps it until it is changed.")


def cmd_note(args):
    midi = Midi()
    note = song.parse_pitch(args.note)
    listen = Monitor(midi.card, not args.no_listen)
    rec = Recorder(args.record, midi.card) if args.record else None
    midi.note_on(args.channel, note, args.velocity)
    time.sleep(args.length)
    midi.note_off(args.channel, note)
    if rec:
        show(args.record, rec.stop())
        listen.stop()
    else:
        listen.stop(1.5)


def track_cc(name):
    if name not in params.TRACK:
        sys.exit(f"unknown parameter {name!r} (run `digitone.py params` for the list)")
    return params.TRACK[name]


def cmd_set(args):
    Midi().cc(args.channel, track_cc(args.name), args.value)


def cmd_probe(args):
    """Play the same note at two values of one parameter and compare."""
    num = track_cc(args.name)
    midi = Midi()
    note = song.parse_pitch(args.note)
    with tempfile.TemporaryDirectory() as tmp:
        for val in (args.lo, args.hi):
            midi.cc(args.channel, num, val)
            time.sleep(0.1)
            rec = Recorder(os.path.join(tmp, "probe.wav"), midi.card)
            midi.note_on(args.channel, note, 100)
            time.sleep(1.0)
            midi.note_off(args.channel, note)
            show(f"{args.name}={val}", rec.stop())
    print(f"{args.name} is left at {args.hi} on the Digitone.")


def cmd_monitor(args):
    midi = Midi()
    print("Listening. Turn a knob or play a key on the Digitone. Ctrl-C stops.")
    try:
        while True:
            data = midi.read(1.0)
            # Skip clock (F8) and active sensing (FE) so the output is readable.
            data = bytes(b for b in data if b not in (0xF8, 0xFE))
            i = 0
            while i < len(data):
                st = data[i]
                if st & 0xF0 == 0xB0 and i + 2 < len(data):
                    print(f"ch {(st & 15) + 1}  CC {data[i + 1]:3d} = {data[i + 2]}")
                    i += 3
                elif st & 0xF0 in (0x80, 0x90) and i + 2 < len(data):
                    kind = "on " if st & 0xF0 == 0x90 and data[i + 2] else "off"
                    print(f"ch {(st & 15) + 1}  note {kind} {data[i + 1]} vel {data[i + 2]}")
                    i += 3
                else:
                    print(f"raw {data[i:].hex(' ')}")
                    break
    except KeyboardInterrupt:
        pass


def cmd_record(args):
    card = find_card()
    if card is None:
        sys.exit("Digitone not found.")
    rec = Recorder(args.path, card)
    print(f"Recording {args.seconds}s...")
    show(args.path, rec.stop(tail=args.seconds))


def main():
    # Closing the terminal or a kill should exit the normal way, releasing notes.
    for sig in (signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, lambda *_: sys.exit(1))
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    channel = dict(type=int, default=1, help="MIDI channel = track number (default 1)")
    no_listen = dict(action="store_true",
                     help="do not route the Digitone's sound to the computer's default output")

    sub.add_parser("info").set_defaults(fn=cmd_info)
    sub.add_parser("params").set_defaults(fn=cmd_params)

    s = sub.add_parser("play")
    s.add_argument("song")
    s.add_argument("--record", metavar="WAV")
    s.add_argument("--tail", type=float, default=2.0,
                   help="seconds to keep listening and recording after the song ends")
    s.add_argument("--dry-run", action="store_true", help="print the MIDI events instead of sending them")
    s.add_argument("--check", action="store_true",
                   help="check the song and print its warnings and length; send and print nothing else")
    s.add_argument("--bars", metavar="A:B", help="play only these bars (counted from 1, both included)")
    s.add_argument("--section", metavar="NAME", help="play only this section, or FIRST:LAST for a run of them")
    s.add_argument("--lead-in", type=int, default=0, metavar="BARS",
                   help="with --bars or --section: start this many bars earlier")
    s.add_argument("--no-listen", **no_listen)
    s.add_argument("--kit", metavar="KIT",
                   help="play the notes with a kit's sounds and effects (kits/KIT/, or a kit.toml)")
    s.set_defaults(fn=cmd_play)

    s = sub.add_parser("analyze")
    s.add_argument("wav")
    s.add_argument("--bpm", type=float, help="tempo, if the recording has no .json beside it")
    s.add_argument("--offset", type=float, help="seconds into the file at which the song starts")
    s.add_argument("--group", type=int, help="bars per row (default: 1, 4 or 8 by length)")
    s.set_defaults(fn=cmd_analyze)

    s = sub.add_parser("stems")
    s.add_argument("song")
    s.add_argument("outdir", help="folder to write track-N.wav files into")
    s.add_argument("--tail", type=float, default=4.0,
                   help="seconds of silence to leave after each pass for echoes and reverb to die away")
    s.add_argument("--tracks", metavar="N,N", help="record only these tracks (default: every track with notes)")
    s.add_argument("--sync", action="store_true",
                   help="play a click before each pass and cut each stem by it, so that stems from "
                        "different runs line up with each other (every track needs a `sound` table)")
    s.add_argument("--no-listen", **no_listen)
    s.add_argument("--kit", metavar="KIT",
                   help="play the notes with a kit's sounds and effects (kits/KIT/, or a kit.toml)")
    s.set_defaults(fn=cmd_stems)

    s = sub.add_parser("export")
    s.add_argument("song")
    s.add_argument("out", help="MIDI file to write, for example out.mid")
    s.add_argument("--notes-only", action="store_true",
                   help="only the notes and their velocities: no sounds, pitch bend or automation")
    s.add_argument("--bend", action="store_true",
                   help="with --notes-only: keep the pitch bend (and vibrato) too")
    s.add_argument("--fx", action="store_true", help="add a track for the effects channel")
    s.add_argument("--kit", metavar="KIT",
                   help="play the notes with a kit's sounds and effects (kits/KIT/, or a kit.toml)")
    s.set_defaults(fn=cmd_export)

    s = sub.add_parser("pattern")
    s.add_argument("pattern", help="A01 to H16, or 1 to 128")
    s.add_argument("--channel", type=int, default=10, help="the Digitone's PROG CH IN CH (default 10)")
    s.set_defaults(fn=cmd_pattern)

    s = sub.add_parser("tempo")
    s.add_argument("bpm", type=float)
    s.set_defaults(fn=cmd_tempo)

    s = sub.add_parser("note")
    s.add_argument("--channel", **channel)
    s.add_argument("--note", default="C4", help="note name or MIDI number (C4 = 60)")
    s.add_argument("--velocity", type=int, default=100)
    s.add_argument("--length", type=float, default=1.0, help="seconds")
    s.add_argument("--record", metavar="WAV")
    s.add_argument("--no-listen", **no_listen)
    s.set_defaults(fn=cmd_note)

    s = sub.add_parser("set")
    s.add_argument("name")
    s.add_argument("value", type=int)
    s.add_argument("--channel", **channel)
    s.set_defaults(fn=cmd_set)

    s = sub.add_parser("probe")
    s.add_argument("name")
    s.add_argument("--lo", type=int, default=0)
    s.add_argument("--hi", type=int, default=127)
    s.add_argument("--note", default="C3")
    s.add_argument("--channel", **channel)
    s.set_defaults(fn=cmd_probe)

    sub.add_parser("monitor").set_defaults(fn=cmd_monitor)

    s = sub.add_parser("record")
    s.add_argument("path")
    s.add_argument("--seconds", type=float, default=5.0)
    s.set_defaults(fn=cmd_record)

    args = p.parse_args()
    sys.stdout.reconfigure(line_buffering=True)
    try:
        args.fn(args)
    except song.SongError as e:
        sys.exit(str(e))


if __name__ == "__main__":
    main()
