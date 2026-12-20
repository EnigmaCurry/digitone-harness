"""Tests for kit.py. No hardware and no LLM needed: python3 -m unittest test_kit"""
import contextlib
import copy
import io
import json
import os
import shutil
import tempfile
import tomllib
import unittest

import barseq
import kit
import song


def track(role, pitch="C3", **sound):
    return {"role": role, "sound": {"phase_reset": 1, "volume": 110, **sound},
            "demo": [[0, pitch, 2, 110], [8, pitch, 2, 100]], "comment": "why"}


FULL = {"fx": {"reverb_mix": 90, "delay_time": 23, "delay_feedback": 40},
        "tracks": {"1": track("lead: glassy", "C5"), "2": track("bass: round", "C2"),
                   "3": track("pad: soft", "C4"), "4": track("perc: tick", "C6", amp_decay=10, amp_sustain=0)},
        "comment": "a kit"}


class Base(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.old_root, kit.ROOT = kit.ROOT, self.root
        self.answers, self.prompts = [], []

        def fake_ask(st, text, name, label):
            self.prompts.append(text)
            return self.answers.pop(0)
        self.old_ask, kit.ask = kit.ask, fake_ask
        os.makedirs(kit.kdir("k"))
        self.st = {"description": "a test kit", "roles": dict(kit.DEFAULT_ROLES), "bpm": 120, "fx": None,
                   "tracks": {}, "approved": [], "rejected": {}, "backend": "claude"}

    def tearDown(self):
        kit.ROOT, kit.ask = self.old_root, self.old_ask
        shutil.rmtree(self.root)

    def design(self, want_fx, want_tracks, steer=""):
        with contextlib.redirect_stderr(io.StringIO()):
            kit.design("k", self.st, want_fx, want_tracks, steer)


class CheckTest(unittest.TestCase):
    def bad(self, fn, words):
        with self.assertRaises(kit.KitError) as e:
            fn()
        self.assertIn(words, str(e.exception))

    def test_track(self):
        t = kit.check_track("1", track("lead", filter_freq=100.4))
        self.assertEqual(t["sound"]["filter_freq"], 100)
        self.bad(lambda: kit.check_track("1", track("lead", wobble=3)), "unknown sound parameter")
        self.bad(lambda: kit.check_track("1", track("lead", filter_type=0)), "filter_type must be 1")
        self.bad(lambda: kit.check_track("1", track("lead", volume=200)), "0 to 127")
        self.bad(lambda: kit.check_track("1", dict(track("lead"), role="")), "role")
        self.bad(lambda: kit.check_track("1", dict(track("lead"), demo=[[40, "C4", 1]])), "step 0 to 31")

    def test_fx(self):
        self.assertEqual(kit.check_fx({"reverb_mix": 90}), {"reverb_mix": 90})
        self.bad(lambda: kit.check_fx({"delay_feedback": 70}), "above 56")
        self.bad(lambda: kit.check_fx({"filter_freq": 3}), "unknown effect parameter")

    def test_missing_part(self):
        self.bad(lambda: kit.check_answer({"tracks": {}}, False, ["2"]), "no design for track 2")
        self.bad(lambda: kit.check_answer({"tracks": {}}, True, []), "no `fx`")


class DesignTest(Base):
    def test_whole_kit_then_one_track(self):
        self.answers = ["no json here", json.dumps(FULL)]
        self.design(True, ["1", "2", "3", "4"])
        self.assertIn("no JSON object", self.prompts[1])
        self.assertEqual(self.st["fx"]["delay_feedback"], 40)
        self.assertEqual(self.st["comment"], "a kit")
        kit.approve("k", self.st, "2")
        # a redesign of track 2 shows the rest of the kit, and is no longer approved
        self.answers = [json.dumps({"tracks": {"2": track("bass: growl", "C2", a_level=90)}})]
        self.design(False, ["2"], "more growl")
        self.assertIn("Track 1 (not yet approved): {", self.prompts[-1])
        self.assertNotIn("Track 2 (", self.prompts[-1].split("## What to write now")[0])
        self.assertIn("more growl", self.prompts[-1])
        self.assertEqual(self.st["tracks"]["2"]["role"], "bass: growl")
        self.assertNotIn("2", self.st["approved"])
        self.assertEqual(self.st["rejected"]["2"][0]["role"], "bass: round")
        # and the next redesign is shown what was turned down
        self.answers = [json.dumps({"tracks": {"2": track("bass: third", "C2")}})]
        self.design(False, ["2"])
        self.assertIn("turned down", self.prompts[-1])
        self.assertIn("bass: growl", self.prompts[-1])

    def test_too_many_voices_is_sent_back(self):
        crowd = copy.deepcopy(FULL)
        crowd["tracks"]["3"]["demo"] = [[0, ["C3", "E3", "G3", "B3", "D4", "F4", "A4"], 16, 100]]
        self.answers = [json.dumps(crowd), json.dumps(FULL)]
        self.design(True, ["1", "2", "3", "4"])
        self.assertIn("voices", self.prompts[1])

    def test_kit_toml_is_a_song_and_barseq_reads_its_roles(self):
        self.answers = [json.dumps(FULL)]
        self.design(True, ["1", "2", "3", "4"])
        path = os.path.join(kit.kdir("k"), "kit.toml")
        with open(path, "rb") as f:
            data = tomllib.load(f)
        self.assertTrue(data["clock"])
        self.assertEqual(data["track"]["2"]["role"], "bass: round")
        song.build(data)
        head, roles = barseq.header_from(path)
        self.assertEqual(roles["4"], "perc: tick")
        self.assertEqual(head["track"]["4"]["sound"]["amp_decay"], 10)
        self.assertEqual(head["fx"]["reverb_mix"], 90)
        self.assertNotIn("notes", head["track"]["1"])

    def test_play_dry_run(self):
        self.answers = [json.dumps(FULL)]
        self.design(True, ["1", "2", "3", "4"])
        player = barseq.Player(dry=True)
        for key, label in (("2", "track 2 (4.0 s"), (None, "all tracks (4.0 s")):
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as err:
                kit.play(player, self.st, key)
            self.assertIn(label, err.getvalue())


class FromSongTest(Base):
    def test_cold_case(self):
        args = type("A", (), {"song": os.path.join(self.old_root, "songs", "cold-case.toml"), "name": "cc"})
        with contextlib.redirect_stdout(io.StringIO()):
            kit.cmd_from_song(args)
        st = json.load(open(os.path.join(kit.kdir("cc"), "kit.json")))
        self.assertEqual(st["approved"], ["1", "2", "3", "4"])
        self.assertTrue(st["roles"]["1"].startswith("Lead"))
        self.assertEqual(kit.kit_path("cc"), os.path.join(kit.kdir("cc"), "kit.toml"))
        with self.assertRaises(FileNotFoundError):
            kit.kit_path("nope")


if __name__ == "__main__":
    unittest.main()
