import argparse
import json
import os
import tempfile
import unittest

import compose

COMMON = '''
RIFF = [(0, "C2", 2), (8, "C2", 2)]


def setup(s):
    s.sound(1, a_level=40)
    s.fx(delay_feedback=30)
'''
SECTION = '''
import common


def compose(sec, s):
    sec.repeat(1, common.RIFF, every=16)
    sec.ramp(1, "filter_freq", to=60, start=0, end=sec.steps)
'''


class ComposeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root, compose.ROOT = compose.ROOT, self.tmp.name
        self.d = compose.cdir("t")
        os.makedirs(os.path.join(self.d, "sections"))
        self.write("state.json", json.dumps({"minutes": "0.2-1", "hardware": False, "done": {}}))
        self.write("brief.md", "a brief")
        self.write("arrangement.json", json.dumps({"bpm": 120, "tail_bars": 2, "sections": [
            {"name": "one", "bars": 4, "energy": 2}, {"name": "two", "bars": 8, "energy": 5}]}))
        self.write("common.py", COMMON)
        self.args = argparse.Namespace(listen=False, model=None, auto_approve=False)

    def tearDown(self):
        compose.ROOT = self.root
        self.tmp.cleanup()

    def write(self, name, text):
        with open(os.path.join(self.d, name), "w") as f:
            f.write(text)

    def test_stages_follow_the_arrangement(self):
        self.assertEqual(compose.stages("t"), ["concept", "palette", "section:1", "section:2", "transitions", "review"])

    def test_build_uses_the_sections_that_exist(self):
        self.write("sections/01_one.py", SECTION)
        s, data, written = compose.make_score("t")
        self.assertEqual(written, ["one"])
        self.assertEqual(data["steps"], (4 + 8 + 2) * 16)
        self.assertEqual(len(data["track"]["1"]["notes"]), 8)
        problems, notes = compose.check("t", s, data, written)
        self.assertEqual(problems, [])

    def test_checks_find_problems(self):
        self.write("sections/01_one.py", SECTION + '    sec.note(1, 1, "C2", 4)\n'
                   '    sec.set("fx", "delay_feedback", 80)\n')
        self.write("sections/02_two.py", "def compose(sec, s):\n    pass\n")
        s, data, written = compose.make_score("t")
        problems, _ = compose.check("t", s, data, written)
        text = " ".join(problems)
        self.assertIn("delay_feedback reaches 80", text)
        self.assertIn("section two is written but plays no notes", text)
        self.assertIn("struck again at step 1", text)

    def test_too_many_voices(self):
        self.write("sections/01_one.py", "def compose(sec, s):\n"
                   "    sec.note(1, 0, [48, 50, 52, 53, 55, 57, 59, 60, 62], 8)\n")
        s, data, written = compose.make_score("t")
        problems, _ = compose.check("t", s, data, written)
        self.assertIn("9 voices at once", problems[0])
        self.assertIn("bars 1", problems[0])

    def test_broken_source_is_reported(self):
        self.write("sections/01_one.py", "def compose(sec, s):\n    sec.note(9, 0, 'C2', 1)\n")
        with self.assertRaises(compose.Failed):
            compose.make_score("t")
        self.write("sections/01_one.py", "x = (\n")
        with self.assertRaises(compose.Failed):
            compose.make_score("t")

    def test_concept_gate_checks_the_length(self):
        for f in ("concept.md", "arrangement.md"):
            self.write(f, "text")
        self.assertEqual(compose.gate("t", "concept", self.args), [])     # 14 bars at 120 = 0.47 minutes
        self.write("state.json", json.dumps({"minutes": "10-20", "hardware": False, "done": {}}))
        self.assertIn("0.5 minutes long", compose.gate("t", "concept", self.args)[0])

    def test_prompts_are_filled_in(self):
        compose.PROMPTS, old = os.path.join(self.root, "prompts", "compose"), compose.PROMPTS
        try:
            for stage in compose.stages("t"):
                text = compose.prompt_for("t", stage, "- fix the bass" if stage == "section:2" else "")
                for key in ("{name}", "{dir}", "{hardware}", "{feedback}", "{section}", "{file}", "{brief}", "{minutes}"):
                    self.assertNotIn(key, text, stage)
            self.assertIn("fix the bass", text and compose.prompt_for("t", "section:2", "- fix the bass"))
            self.assertIn("sections/02_two.py", compose.prompt_for("t", "section:2", ""))
            self.assertIn("NOT available", compose.prompt_for("t", "concept", ""))
        finally:
            compose.PROMPTS = old


if __name__ == "__main__":
    unittest.main()
