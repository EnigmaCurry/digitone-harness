import argparse
import array
import json
import math
import os
import re
import stat
import sys
import tempfile
import unittest

import compose
import digitone
import extrapolate
import song

SONG = '''
bpm = 120
steps = 64
clock = true
sections = [{name = "secret", start = 0, steps = 64}]

[fx]
delay_feedback = 30

[fx.automation]
reverb_mix = [[0, 100], [32, 110]]

[track.1]
repeat = 16
play = [[0, 48]]
transpose = 12
notes = [[0, "C2", 2, 110], [8, "C2", 2]]

[track.1.sound]
a_level = 40

[track.1.automation]
filter_freq = [[0, 60], [32, 60], [48, 90]]

[track.2]
notes = [[0, ["C4", "Eb4"], 8], [32, "G4", 8]]

[track.2.sound]
amp_release = 20

[track.3]
notes = [[4, "C5", 1]]

[track.3.sound]
volume = 90

[track.4]
notes = [[12, "C6", 1]]

[track.4.sound]
volume = 80
'''

# What a trial's agent writes: one note per bar on each free track.
ACCOMPANIMENT = '''
FREE = {free}


def setup(s):
    for t in FREE:
        s.sound(t, volume=90)


def compose(sec, s):
    for i, t in enumerate(FREE):
        sec.repeat(t, [(i, 60 + 12 * i + t, 1)], every=16)
'''

# A stand-in for digitone.py: `stems` writes an empty file per track asked for and records how it was called.
FAKE_DIGITONE = '''#!{python}
import json, os, sys
song, out, tracks = sys.argv[2], sys.argv[3], sys.argv[sys.argv.index("--tracks") + 1].split(",")
with open({record!r}, "a") as f:
    f.write(json.dumps(sys.argv[1:]) + "\\n")
for t in tracks:
    open(os.path.join(out, "track-" + t + ".wav"), "w").close()
'''


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.saved = extrapolate.ROOT, compose.ROOT, extrapolate.agent
        extrapolate.ROOT = compose.ROOT = self.tmp.name
        self.song = os.path.join(self.tmp.name, "tide.toml")
        with open(self.song, "w") as f:
            f.write(SONG)
        self.calls, self.bad = [], set()
        extrapolate.agent = self.agent
        self.args = argparse.Namespace(song=self.song, name=None, generations=1, seeds=None, key=False,
                                       no_hardware=True, no_stems=False, listen=False, model=None, backend=None, template=None)

    def tearDown(self):
        extrapolate.ROOT, compose.ROOT, extrapolate.agent = self.saved
        self.tmp.cleanup()

    def agent(self, name, tid, label, prompt, model=None):
        """Stands in for Claude Code: writes what a trial should, or (once, for trials in `bad`) leaves a track out."""
        self.calls.append(label)
        d = extrapolate.tdir(name, tid)
        free = [int(t) for t in extrapolate.free_tracks(tid)]
        if tid in self.bad:
            self.bad.discard(tid)
            free = free[:2]
        for f, text in (("accompaniment.py", ACCOMPANIMENT.format(free=free)), ("notes.md", "n"),
                        ("tracks.json", json.dumps({t: {"role": f"role {t}", "summary": "s"}
                                                    for t in extrapolate.free_tracks(tid)}))):
            with open(os.path.join(d, f), "w") as out:
                out.write(text)
        return "done"

    def write(self, tid, text):
        os.makedirs(extrapolate.tdir("tide", tid), exist_ok=True)
        with open(os.path.join(extrapolate.tdir("tide", tid), "accompaniment.py"), "w") as f:
            f.write(text)


class NamesTest(unittest.TestCase):
    def test_a_stem_is_named_by_where_it_comes_from(self):
        self.assertEqual(extrapolate.generation("2"), 0)
        self.assertEqual(extrapolate.generation("2.3.1"), 2)
        self.assertEqual(extrapolate.track_of("2.3.1"), "1")
        self.assertEqual(extrapolate.free_tracks("2.3"), ["1", "2", "4"])
        self.assertEqual(extrapolate.spans([1, 2, 3, 7, 9, 10]), "1-3, 7, 9-10")

    def test_flatten_works_out_repeat_play_and_transpose(self):
        data = song.tomllib.loads(SONG)
        notes = extrapolate.flatten(data["track"]["1"], 64)
        self.assertEqual([n[0] for n in notes], [0, 8, 16, 24, 32, 40])     # tiled every 16, only up to step 48
        self.assertEqual(notes[0], [0, 48, 2, 110])                         # C2 up an octave
        self.assertEqual(notes[1][3], 100)
        self.assertEqual(extrapolate.flatten(data["track"]["2"], 64)[0][1], [60, 63])

    def test_songs_that_cannot_be_extrapolated(self):
        data = song.tomllib.loads(SONG)
        self.assertEqual(extrapolate.usable(data, "s"), [])
        self.assertIn("loops", extrapolate.usable(data | {"loops": 2}, "s")[0])
        self.assertIn("whole number of bars", extrapolate.usable(data | {"steps": 60}, "s")[0])
        data["track"]["3"].pop("sound")
        self.assertIn("track 3 has no `sound` table", extrapolate.usable(data, "s")[0])


class BuildTest(Base):
    def setUp(self):
        super().setUp()
        extrapolate.create("tide", self.song, hardware=False)

    def test_the_seed_is_one_track_and_says_nothing_of_the_others(self):
        extrapolate.write_seed("tide", "1")
        text = compose.read(os.path.join(extrapolate.tdir("tide", "1"), "seed.toml"))
        data = song.tomllib.loads(text)
        self.assertEqual(list(data["track"]), ["1"])
        self.assertNotIn("secret", text)                      # section names would say what the piece is about
        self.assertEqual(data["fx"]["automation"]["reverb_mix"], [[0, 100], [32, 110]])
        self.assertEqual(len(data["track"]["1"]["notes"]), 6)
        self.assertEqual(data["track"]["1"]["automation"]["filter_freq"][-1], [48, 90])
        digest = compose.read(os.path.join(extrapolate.tdir("tide", "1"), "seed.md"))
        self.assertIn("6 notes, from C3 to C3", digest)
        self.assertIn("`a_level = 40`", digest)
        self.assertIn("`filter_freq`: starts at 60, ends at 90, between 60 and 90; moving between bar 3 and bar 4", digest)
        self.assertIn("bars in which it holds or strikes no note: 4", digest)

    def test_a_trial_is_the_seed_plus_three_new_tracks(self):
        self.write("2", ACCOMPANIMENT.format(free=[1, 3, 4]))
        s, data, problems, notes = extrapolate.build("tide", "2")
        self.assertEqual(problems, [])
        self.assertEqual(list(data["track"]), ["1", "2", "3", "4"])
        source = song.tomllib.loads(SONG)
        self.assertEqual(data["track"]["2"]["notes"], [[0, [60, 63], 8, 100], [32, 67, 8, 100]])
        self.assertEqual(data["track"]["2"]["sound"], source["track"]["2"]["sound"])
        self.assertEqual(data["fx"], source["fx"])
        self.assertTrue(data["clock"])
        self.assertEqual(len(data["track"]["1"]["notes"]), 4)       # the new track 1, not the song's
        song.build(song.tomllib.loads(extrapolate.score.to_toml(data)))

    def test_the_seed_and_the_effects_cannot_be_changed(self):
        self.write("2", ACCOMPANIMENT.format(free=[1, 3]) + '    sec.note(2, 4, "C1", 1)\n'
                   '    sec.set("fx", "delay_feedback", 50)\n    s.fx(reverb_mix=0)\n    s.sound(2, volume=0)\n'
                   '    sec.note(4, 0, "C3", 1)\n')
        s, data, problems, notes = extrapolate.build("tide", "2")
        text = " ".join(problems)
        self.assertIn("sets or automates the effects", text)
        self.assertIn("writes to track 2, which is the seed's", text)
        self.assertIn("track 4 has no sound", text)
        source = song.tomllib.loads(SONG)
        self.assertEqual(len(data["track"]["2"]["notes"]), 2)
        self.assertEqual(data["track"]["2"]["sound"], source["track"]["2"]["sound"])
        self.assertEqual(data["fx"], source["fx"])

    def test_voices_are_counted_with_the_seed(self):
        self.write("2", ACCOMPANIMENT.format(free=[1, 3, 4])
                   + "    sec.note(1, 1, [70, 71, 72, 73, 74, 75, 76], 4)\n")
        problems = extrapolate.build("tide", "2")[2]
        self.assertIn("12 voices at once", " ".join(problems))

    def test_a_broken_accompaniment_fails_the_gate_with_the_reason(self):
        self.write("2", "x = (\n")
        with self.assertRaises(compose.Failed):
            extrapolate.build("tide", "2")
        self.assertIn("does not build", extrapolate.gate("tide", "2", self.args)[0])

    def test_the_prompt_is_filled_in_and_names_what_is_hidden(self):
        os.makedirs(extrapolate.tdir("tide", "1"))
        os.makedirs(os.path.join(self.tmp.name, "songs"))
        text = extrapolate.prompt_for("tide", "2", "- the bass is too loud")
        self.assertEqual(re.findall(r"\{[a-z_]+\}", text), [])
        self.assertIn("tracks 1, 3 and 4", text)
        self.assertIn("the bass is too loud", text)
        self.assertIn("NOT available", text)
        for hidden in ("`songs`", "`extrapolations/tide/source.toml`", "`extrapolations/tide/trials/1`"):
            self.assertIn(hidden, text)
        self.assertNotIn("`extrapolations/tide/trials/2`", text)
        self.assertIn("Read(./extrapolations/tide/trials/1/**)", extrapolate.deny_rules("tide", "2"))
        self.assertNotIn("One thing every trial is told", text)
        self.assertNotIn("Where the stems are mixed", text)      # created without a template
        extrapolate.save_state("tide", extrapolate.state("tide") | {"template": "bitwig"})
        text = extrapolate.prompt_for("tide", "2", "")
        self.assertIn("each of your tracks (1, 3, 4) takes the role its number has there", text)
        self.assertIn("| 1 | Kick / Thud |", text)
        self.assertIn("### Bitwig Studio Session Template", text)
        self.assertEqual(re.findall(r"\{[a-z_]+\}", text), [])
        st = extrapolate.state("tide")
        extrapolate.save_state("tide", st | {"key": True})
        self.assertIn("C 82%, Eb 9%, G 9%", extrapolate.prompt_for("tide", "2", ""))


class MakeTest(Base):
    def test_one_generation_makes_sixteen_stems(self):
        extrapolate.cmd_make(self.args)
        self.assertEqual(extrapolate.state("tide")["template"], "bitwig")     # the default for new work
        self.assertEqual(self.calls, ["trial-1", "trial-2", "trial-3", "trial-4"])
        all_stems = extrapolate.stems("tide")
        self.assertEqual(len(all_stems), 16)
        self.assertEqual(all_stems[:8], ["1", "2", "3", "4", "1.2", "1.3", "1.4", "2.1"])
        index = compose.read(os.path.join(extrapolate.edir("tide"), "stems", "index.md"))
        self.assertIn("16 stems", index)
        self.assertIn("120 pairs", index)
        self.assertIn("| `2.3` | (not recorded) | `2` | role 3 | s |", index)
        # running it again does no more work
        self.calls.clear()
        extrapolate.cmd_make(self.args)
        self.assertEqual(self.calls, [])

    def test_a_second_generation_is_written_to_the_new_stems_alone(self):
        self.args.generations, self.args.seeds = 2, "2"
        extrapolate.cmd_make(self.args)
        self.assertEqual(self.calls, ["trial-2", "trial-2.1", "trial-2.3", "trial-2.4"])
        self.assertEqual(len(extrapolate.stems("tide")), 4 + 3 + 9)
        seed = song.tomllib.loads(compose.read(os.path.join(extrapolate.tdir("tide", "2.3"), "seed.toml")))
        self.assertEqual(list(seed["track"]), ["3"])
        self.assertEqual(len(seed["track"]["3"]["notes"]), 4)       # what trial 2 wrote on track 3, not the song's
        trial = song.tomllib.loads(compose.read(os.path.join(extrapolate.tdir("tide", "2.3"), "trial.toml")))
        self.assertEqual(trial["track"]["3"], seed["track"]["3"])
        self.assertEqual(trial["fx"], song.tomllib.loads(SONG)["fx"])

    def test_a_trial_that_fails_its_checks_is_run_again_with_the_reason(self):
        self.args.seeds, self.bad = "3", {"3"}
        extrapolate.cmd_make(self.args)
        self.assertEqual(self.calls, ["trial-3", "trial-3-try2"])
        self.assertEqual(extrapolate.state("tide")["trials"], {"3": "passed"})

    def test_a_trial_already_written_is_checked_not_written_again(self):
        self.args.seeds = "3"
        extrapolate.create("tide", self.song, hardware=False)
        self.agent("tide", "3", "by hand", "") if os.makedirs(extrapolate.tdir("tide", "3")) is None else None
        self.calls.clear()
        extrapolate.cmd_make(self.args)
        self.assertEqual(self.calls, [])
        self.assertEqual(extrapolate.state("tide")["trials"], {"3": "passed"})

    def test_revise_runs_a_trial_again_unless_others_grew_from_it(self):
        self.args.generations, self.args.seeds = 2, "2"
        extrapolate.cmd_make(self.args)
        with self.assertRaises(compose.Failed):
            extrapolate.cmd_revise(argparse.Namespace(name="tide", id="2", notes="x"))
        extrapolate.cmd_revise(argparse.Namespace(name="tide", id="2.3", notes="less busy"))
        self.assertEqual(extrapolate.pending("tide", 2, ["2"]), ["2.3"])
        self.assertIn("less busy", extrapolate.state("tide")["feedback"]["2.3"])

    def test_stems_are_recorded_once_each_and_named_by_their_ids(self):
        record = os.path.join(self.tmp.name, "calls.jsonl")
        fake = os.path.join(self.tmp.name, "digitone.py")
        with open(fake, "w") as f:
            f.write(FAKE_DIGITONE.format(python=sys.executable, record=record))
        os.chmod(fake, os.stat(fake).st_mode | stat.S_IXUSR)
        self.args.generations, self.args.seeds = 2, "2"
        extrapolate.cmd_make(self.args)             # no hardware: nothing recorded
        self.assertFalse(os.path.exists(record))
        extrapolate.record_stems("tide")
        calls = [json.loads(l) for l in compose.read(record).splitlines()]
        self.assertEqual([c[c.index("--tracks") + 1] for c in calls],             # one run per stem
                         ["2", "1", "3", "4", "2", "3", "4", "1", "2", "4", "1", "2", "3"])
        self.assertEqual([os.path.basename(os.path.dirname(c[1])) for c in calls], ["2"] * 4 + ["2.1"] * 3 + ["2.3"] * 3 + ["2.4"] * 3)
        self.assertTrue(all("--sync" in c and "--no-listen" in c for c in calls))
        names = sorted(f for f in os.listdir(os.path.join(extrapolate.edir("tide"), "stems")) if f.endswith(".wav"))
        self.assertEqual(len(names), 1 + 3 + 9)     # the seed, its three, and three for each of those
        self.assertIn("tide-2.wav", names)
        self.assertIn("tide-2.3.1.wav", names)
        self.assertNotIn("tide-1.wav", names)       # track 1 of the song was not a seed in this run
        extrapolate.record_stems("tide")
        self.assertEqual(len(compose.read(record).splitlines()), 13)

    def test_a_stem_that_fails_is_tried_again_and_the_others_are_kept(self):
        record = os.path.join(self.tmp.name, "calls.jsonl")
        fake = os.path.join(self.tmp.name, "digitone.py")
        flag = os.path.join(self.tmp.name, "dropped")
        with open(fake, "w") as f:      # the second run fails once, as when the Digitone drops off USB
            f.write(FAKE_DIGITONE.format(python=sys.executable, record=record).replace(
                "for t in tracks:", f"n = len(open({record!r}).readlines())\n"
                f"if n == 2 and not os.path.exists({flag!r}):\n    open({flag!r}, 'w').close()\n"
                "    sys.exit('OSError: [Errno 19] No such device')\nfor t in tracks:"))
        os.chmod(fake, os.stat(fake).st_mode | stat.S_IXUSR)
        self.args.seeds = "2"
        extrapolate.cmd_make(self.args)
        wait, extrapolate.STEM_WAIT = extrapolate.STEM_WAIT, 0
        try:
            extrapolate.record_stems("tide")
        finally:
            extrapolate.STEM_WAIT = wait
        self.assertEqual(len(compose.read(record).splitlines()), 5)      # four stems, one of them twice
        names = [f for f in os.listdir(os.path.join(extrapolate.edir("tide"), "stems")) if f.endswith(".wav")]
        self.assertEqual(len(names), 4)


class SyncTest(unittest.TestCase):
    def test_a_stem_is_cut_from_where_its_click_is_heard(self):
        rate = 48000
        samples = array.array("h", [3] * rate)                    # a second of near silence
        for i in range(2000):                                     # a click 0.31 s in
            samples[14880 + i] = int(20000 * math.sin(i / 3.5) * math.exp(-i / 500))
        found = digitone.find_click(samples, rate, expected=0.36)
        self.assertTrue(14880 <= found <= 14884)
        self.assertIsNone(digitone.find_click(samples, rate, expected=0.9, window=0.05))

    def test_stems_can_be_limited_to_some_tracks(self):
        data = song.tomllib.loads(SONG)
        _, events, _ = song.build(data)
        self.assertEqual([k for k, _ in digitone.stem_tracks(data, events)], ["1", "2", "3", "4"])
        picked = digitone.stem_tracks(data, events, {"2", "4"})
        self.assertEqual([k for k, _ in picked], ["2", "4"])
        channels = {e[2][0] & 0x0F for e in picked[0][1]}
        self.assertEqual(channels, {1, 8})                        # track 2's own channel and the effects'


if __name__ == "__main__":
    unittest.main()
