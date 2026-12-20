"""Tests for barseq.py. No hardware and no LLM needed: python3 -m unittest test_barseq"""
import contextlib
import io
import json
import os
import shutil
import tempfile
import tomllib
import unittest

import barseq
import song

BAR = {"notes": {"1": [[0, "C4", 2, 100], [4, ["C4", "Eb4", "G4"], 4, 80]], "2": [[0, "C2", 8]]},
       "automation": {"1": {"filter_freq": [[0, 40], [16, 90]]}}, "comment": "opening"}


class Base(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.old_root, barseq.ROOT = barseq.ROOT, self.root
        self.answers, self.prompts = [], []

        def fake_ask(st, text, name, label):
            self.prompts.append(text)
            return self.answers.pop(0)
        self.old_ask, barseq.ask = barseq.ask, fake_ask
        os.makedirs(barseq.sdir("t"))
        self.st = {"idea": "a test", "target": 4, "roles": dict(barseq.DEFAULT_ROLES), "header": {"track": {}},
                   "bpm": 120, "steps_per_beat": 4, "beats_per_bar": 4, "bars": [], "candidate": None,
                   "rejected": [], "backend": "claude", "chunk": 1}
        barseq.save("t", self.st)

    def tearDown(self):
        barseq.ROOT, barseq.ask = self.old_root, self.old_ask
        shutil.rmtree(self.root)

    def gen(self, steer=""):
        with contextlib.redirect_stderr(io.StringIO()) as err:
            bar = barseq.generate("t", self.st, steer)
        self.err = err.getvalue()
        return bar


class ParseTest(unittest.TestCase):
    def test_fenced_and_thinking(self):
        text = "<think>{not this}</think>Here:\n```json\n" + json.dumps(BAR) + "\n```\nenjoy"
        self.assertEqual(barseq.parse_answer(text), BAR)

    def test_no_json(self):
        with self.assertRaises(barseq.BarError):
            barseq.parse_answer("I cannot write music")


class CheckTest(Base):
    def bad(self, bar, words):
        with self.assertRaises(barseq.BarError) as e:
            barseq.check_bar(self.st, bar)
        self.assertIn(words, str(e.exception))

    def test_good(self):
        out = barseq.check_bar(self.st, BAR)
        self.assertEqual(out["notes"]["2"], [[0, "C2", 8, 100]])   # velocity defaults to 100
        self.assertEqual(out["automation"]["1"]["filter_freq"], [[0.0, 40.0], [16.0, 90.0]])

    def test_errors(self):
        self.bad({"notes": {"1": [[16, "C4", 1]]}}, "step must be from 0 to 15")
        self.bad({"notes": {"7": [[0, "C4", 1]]}}, "no track 7")
        self.bad({"notes": {"1": [[0, "H4", 1]]}}, "bad note")
        self.bad({"notes": {"1": [[0, "C4", 0]]}}, "length")
        self.bad({"notes": {"1": [[0, "C4", 1, 200]]}}, "velocity")
        self.bad({"notes": {}}, "empty")
        self.bad({"notes": {"1": [[0, "C4", 1]]}, "automation": {"1": {"wobble": [[0, 1]]}}}, "unknown parameter")


class GenerateTest(Base):
    def test_retry_with_the_problem(self):
        self.answers = ["not json", json.dumps({"notes": {"1": [[20, "C4", 1]]}}), json.dumps(BAR)]
        bar = self.gen("darker")
        self.assertEqual(bar["steer"], "darker")
        self.assertEqual(len(self.prompts), 3)
        self.assertIn("step must be from 0 to 15", self.prompts[2])
        self.assertIn("darker", self.prompts[0])
        self.assertEqual(barseq.load("t")["candidate"]["comment"], "opening")

    def test_too_many_voices_is_sent_back(self):
        crowd = {"notes": {"3": [[0, ["C3", "E3", "G3", "B3", "D4", "F4", "A4", "C5", "E5", "G5"], 8]]}}
        self.answers = [json.dumps(crowd), json.dumps(BAR)]
        self.assertEqual(self.gen()["comment"], "opening")
        self.assertIn("8 voices", self.prompts[1])

    def test_gives_up_and_keeps_the_waiting_bar(self):
        self.answers = [json.dumps(BAR)]
        self.gen()
        self.answers = ["no"] * barseq.ATTEMPTS
        with self.assertRaises(barseq.BarError):
            self.gen()
        self.assertEqual(self.st["candidate"]["comment"], "opening")
        self.assertEqual(self.st["rejected"], [])

    def test_rewrite_shows_what_was_turned_down(self):
        self.answers = [json.dumps(BAR), json.dumps(dict(BAR, comment="second"))]
        self.gen()
        self.gen("busier")
        self.assertIn("turned down", self.prompts[1])
        self.assertEqual(len(self.st["rejected"]), 1)
        self.assertEqual(self.st["candidate"]["comment"], "second")

    def test_history_in_the_prompt(self):
        self.answers = [json.dumps(BAR)] * 2
        self.gen()
        barseq.approve("t", self.st)
        self.gen()
        self.assertIn("Bar 1: {", self.prompts[1])
        self.assertIn("Write bar 2 of 4.", self.prompts[1])


def chunk(*comments):
    return json.dumps({"bars": [dict(BAR, comment=c) for c in comments], "comment": "+".join(comments)})


class ChunkTest(Base):
    def setUp(self):
        super().setUp()
        self.st["chunk"], self.st["target"] = 4, 6

    def test_four_bars_a_turn(self):
        self.answers = [chunk("a", "b", "c")]                       # one short: sent back
        self.answers.append(chunk("a", "b", "c", "d"))
        out = self.gen()
        self.assertIn("exactly 4", self.prompts[1])
        self.assertIn("Write bars 1 to 4 of 6", self.prompts[0])
        self.assertEqual(len(out["bars"]), 4)
        self.assertEqual(barseq.approve("t", self.st), 4)
        self.assertEqual([b["chunk"] for b in self.st["bars"]], [0, 0, 0, 0])
        # the last turn writes only what is left of the target, and is told it ends the piece
        self.answers = [chunk("e", "f")]
        self.gen()
        self.assertIn("Write bars 5 to 6 of 6", self.prompts[-1])
        self.assertIn("Bar 6 is the last", self.prompts[-1])
        self.assertEqual(barseq.approve("t", self.st), 6)
        with open(os.path.join(barseq.sdir("t"), "song.toml"), "rb") as f:
            self.assertEqual(tomllib.load(f)["steps"], 96)

    def test_undo_takes_back_a_whole_turn(self):
        self.answers = [chunk("a", "b", "c", "d"), chunk("e", "f")]
        self.gen(); barseq.approve("t", self.st)
        self.gen(); barseq.approve("t", self.st)
        back = barseq.undo("t", self.st)
        self.assertEqual(len(back["bars"]), 2)
        self.assertEqual(len(self.st["bars"]), 4)
        barseq.undo("t", self.st)
        self.assertEqual(len(self.st["bars"]), 0)
        self.assertEqual(len(self.st["candidate"]["bars"]), 4)

    def test_a_rest_bar_inside_a_turn(self):
        rest = json.loads(chunk("a", "b", "c", "d"))
        rest["bars"][2] = {"notes": {}}
        self.answers = [json.dumps(rest)]
        self.assertEqual(self.gen()["bars"][2]["notes"], {})

    def test_a_single_bar_left_waiting_from_before(self):
        self.st["candidate"] = barseq.check_bar(self.st, BAR)        # the old format: one bar
        self.st["candidate"]["steer"] = "old"
        self.answers = [chunk("a", "b", "c", "d")]
        self.gen()
        self.assertEqual(self.st["rejected"][0]["steer"], "old")
        self.assertIn("turned down", self.prompts[0])

    def test_audition_plays_the_turn(self):
        self.answers = [chunk("a", "b", "c", "d"), chunk("e", "f")]
        self.gen(); barseq.approve("t", self.st)
        self.gen()
        player = barseq.Player(dry=True)
        for mode, label in (("lead", "bars 4 to 6 (6.0 s"), ("loop", "bars 5 to 6 x2 (8.0 s"),
                            ("all", "bars 1 to 6 (12.0 s")):
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as err:
                barseq.audition(player, self.st, mode, lead_in=1, loops=2)
            self.assertIn(label, err.getvalue())


class SongTest(Base):
    def keep(self, n):
        for _ in range(n):
            self.st["candidate"] = barseq.check_bar(self.st, BAR)
            barseq.approve("t", self.st)

    def test_bars_follow_each_other(self):
        bars = [barseq.check_bar(self.st, BAR)] * 3
        data = barseq.assemble(self.st, bars)
        self.assertEqual(data["steps"], 48)
        self.assertEqual([n[0] for n in data["track"]["2"]["notes"]], [0, 16, 32])
        auto = data["track"]["1"]["automation"]["filter_freq"]
        # the end of each bar's sweep stays before the next bar starts again at 40
        self.assertEqual(auto[:4], [[0.0, 40.0], [15.99, 90.0], [16.0, 40.0], [31.99, 90.0]])
        song.build(data)

    def test_approve_writes_song_and_undo_takes_it_back(self):
        self.keep(2)
        path = os.path.join(barseq.sdir("t"), "song.toml")
        with open(path, "rb") as f:
            data = tomllib.load(f)
        self.assertEqual(data["steps"], 32)
        song.build(data)
        barseq.undo("t", self.st)
        self.assertEqual(len(self.st["bars"]), 1)
        self.assertIsNotNone(self.st["candidate"])
        with open(path, "rb") as f:
            self.assertEqual(tomllib.load(f)["steps"], 16)

    def test_sounds_from_a_song(self):
        head, comments = barseq.header_from(os.path.join(self.old_root, "songs", "cold-case.toml"))
        self.assertIn("sound", head["track"]["1"])
        self.assertTrue(comments["1"].startswith("Lead"))
        self.st["header"], self.st["roles"] = head, {k: comments.get(k, k) for k in head["track"]}
        data = barseq.assemble(self.st, [barseq.check_bar(self.st, BAR)])
        self.assertTrue(data["clock"])
        self.assertIn("fx", data)
        song.build(data)

    def test_audition_dry_run(self):
        self.keep(1)
        self.st["candidate"] = barseq.check_bar(self.st, BAR)
        player = barseq.Player(dry=True)
        for mode, label in (("lead", "bars 1 to 2 (4.0 s"), ("loop", "bar 2 x2 (4.0 s"), ("all", "bars 1 to 2 (4.0 s")):
            with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
                barseq.audition(player, self.st, mode, lead_in=1, loops=2)
            self.assertIn(label, err.getvalue())
            self.assertTrue(out.getvalue().strip())

    def test_grid(self):
        text = barseq.grid(self.st, barseq.check_bar(self.st, BAR))
        self.assertIn("C4", text)
        self.assertIn("C4+2", text)
        self.assertIn("~ filter_freq 0:40 16:90", text)


if __name__ == "__main__":
    unittest.main()
