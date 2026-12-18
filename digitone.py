#!/usr/bin/env python3
"""Digitone harness proof of concept. Standard library only.

  digitone.py info                 show how Linux sees the Digitone
  digitone.py note [--note 60]     play one note on a track
  digitone.py demo                 arpeggio with a filter sweep (CC automation)
  digitone.py monitor              print MIDI coming from the Digitone
                                   (turn a knob to learn its CC number)
  digitone.py record out.wav       record the Digitone's USB audio, then
                                   print level stats (needs USB AUDIO/MIDI mode)

Add --record out.wav to `note` or `demo` to capture what was played.
"""
import argparse
import array
import math
import os
import re
import select
import shutil
import subprocess
import sys
import time
import wave

# Digitone (original) CC numbers. Taken from memory of the manual's MIDI
# appendix: confirm with `monitor` before relying on them.
CC_FILTER_FREQ = 23
CC_FILTER_RESO = 24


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
        self.fd = os.open(f"/dev/snd/midiC{card}D0", os.O_RDWR | os.O_NONBLOCK)

    def send(self, *data):
        os.write(self.fd, bytes(data))

    def note_on(self, ch, note, vel=100):
        self.send(0x90 | (ch - 1), note, vel)

    def note_off(self, ch, note):
        self.send(0x80 | (ch - 1), note, 0)

    def cc(self, ch, num, val):
        self.send(0xB0 | (ch - 1), num, max(0, min(127, int(val))))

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
        self.proc = subprocess.Popen(
            ["pw-record", "--target", pipewire_source(), "--rate", "48000",
             "--channels", "2", "--format", "s16", path],
            stderr=subprocess.PIPE,
        )
        time.sleep(0.5)  # let the stream start before any notes play
        if self.proc.poll() is not None:
            sys.exit("pw-record failed: " + self.proc.stderr.read().decode())

    def stop(self, tail=1.5):
        time.sleep(tail)  # catch the release and effects tail
        self.proc.terminate()
        self.proc.wait()
        analyze(self.path)


def pipewire_source():
    out = subprocess.run(["pw-cli", "ls", "Node"], capture_output=True, text=True).stdout
    names = re.findall(r'node\.name = "(alsa_input[^"]*Digitone[^"]*)"', out)
    if not names:
        sys.exit("No PipeWire capture node for the Digitone was found.")
    return names[0]


def analyze(path):
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2:
            sys.exit(f"{path}: expected 16-bit audio")
        rate, frames = w.getframerate(), w.getnframes()
        samples = array.array("h", w.readframes(frames))
    if not samples:
        print(f"{path}: empty recording")
        return
    peak = max(abs(s) for s in samples) / 32768
    rms = math.sqrt(sum(s * s for s in samples) / len(samples)) / 32768
    db = lambda x: f"{20 * math.log10(x):.1f} dBFS" if x > 0 else "silent"
    print(f"{path}: {frames / rate:.2f}s, peak {db(peak)}, rms {db(rms)}")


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


def cmd_note(args):
    midi = Midi()
    rec = Recorder(args.record, midi.card) if args.record else None
    midi.note_on(args.channel, args.note, args.velocity)
    time.sleep(args.length)
    midi.note_off(args.channel, args.note)
    if rec:
        rec.stop()


def cmd_demo(args):
    midi = Midi()
    rec = Recorder(args.record, midi.card) if args.record else None
    ch = args.channel
    notes = [48, 55, 60, 63, 67, 72, 67, 63]  # C minor arpeggio
    step = 60 / args.bpm / 2  # eighth notes
    total = len(notes) * 2
    try:
        for i in range(total):
            # Filter closes over the first bar and opens over the second.
            midi.cc(ch, CC_FILTER_FREQ, 127 - 97 * math.sin(math.pi * i / (total - 1)))
            note = notes[i % len(notes)]
            midi.note_on(ch, note, 110 if i % 4 == 0 else 85)
            time.sleep(step * 0.8)
            midi.note_off(ch, note)
            time.sleep(step * 0.2)
    finally:
        midi.cc(ch, CC_FILTER_FREQ, 127)  # leave the filter open
    if rec:
        rec.stop()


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
    rec.stop(tail=args.seconds)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("info").set_defaults(fn=cmd_info)

    s = sub.add_parser("note")
    s.add_argument("--channel", type=int, default=1, help="MIDI channel = track (default 1)")
    s.add_argument("--note", type=int, default=60)
    s.add_argument("--velocity", type=int, default=100)
    s.add_argument("--length", type=float, default=1.0, help="seconds")
    s.add_argument("--record", metavar="WAV")
    s.set_defaults(fn=cmd_note)

    s = sub.add_parser("demo")
    s.add_argument("--channel", type=int, default=1)
    s.add_argument("--bpm", type=float, default=120)
    s.add_argument("--record", metavar="WAV")
    s.set_defaults(fn=cmd_demo)

    sub.add_parser("monitor").set_defaults(fn=cmd_monitor)

    s = sub.add_parser("record")
    s.add_argument("path")
    s.add_argument("--seconds", type=float, default=5.0)
    s.set_defaults(fn=cmd_record)

    args = p.parse_args()
    sys.stdout.reconfigure(line_buffering=True)
    args.fn(args)


if __name__ == "__main__":
    main()
