import argparse
import json
import os
import sys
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


class TemplateTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root, compose.ROOT = compose.ROOT, self.tmp.name

    def tearDown(self):
        compose.ROOT = self.root
        self.tmp.cleanup()

    def test_every_stage_is_told_the_session_it_composes_for(self):
        compose.create("piece", "brief", "1-2", False, template="bitwig")
        self.assertEqual(json.load(open(os.path.join(compose.cdir("piece"), "state.json")))["template"], "bitwig")
        for stage in ("concept", "palette"):
            text = compose.prompt_for("piece", stage, "")
            self.assertIn("## Where the piece is mixed", text)
            self.assertIn("### Bitwig Studio Session Template", text)       # one level down, under that heading
            self.assertIn("| 3 | Pad / Harmony |", text)
            self.assertNotIn("{template}", text)

    def test_a_composition_without_one_is_told_nothing(self):
        compose.create("plain", "brief", "1-2", False, template="none")
        self.assertNotIn("template", json.load(open(os.path.join(compose.cdir("plain"), "state.json"))))
        text = compose.prompt_for("plain", "palette", "")
        self.assertNotIn("Where the piece is mixed", text)
        self.assertNotIn("{template}", text)
        with self.assertRaises(compose.Failed):
            compose.template_text("no-such-session")


class MakeTest(unittest.TestCase):
    """The whole `make` flow, with a stand-in for Claude Code that writes what each stage should."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.saved = compose.ROOT, compose.PROMPTS, compose.claude
        compose.PROMPTS = os.path.join(compose.ROOT, "prompts", "compose")
        self.brief = os.path.join(compose.ROOT, "prompts", "briefs", "craft.md")
        compose.ROOT = self.tmp.name
        self.calls = []
        compose.claude = self.agent

    def tearDown(self):
        compose.ROOT, compose.PROMPTS, compose.claude = self.saved
        self.tmp.cleanup()

    def agent(self, name, label, prompt, model=None):
        self.calls.append(label)
        d = compose.cdir(name)

        def write(f, text):
            with open(os.path.join(d, f), "w") as out:
                out.write(text)
        if label == "concept":
            write("concept.md", "c")
            write("arrangement.md", f"see compositions/{name}/ and ./compose.py build {name}")
            write("arrangement.json", json.dumps({"title": "Night Ferry!", "bpm": 120, "tail_bars": 2, "sections": [
                {"name": "out", "bars": 4, "energy": 2}, {"name": "back", "bars": 4, "energy": 5}]}))
        elif label == "palette":
            write("instruments.md", "i")
            write("motifs.md", "m")
            write("common.py", COMMON)
            write("audition.py", SECTION)
        elif label.startswith("section-"):
            i = int(label.split("-")[1])
            sec = compose.arrangement(name)["sections"][i - 1]
            bad = label == "section-2"          # the first try of section 2 strikes a held note again
            write(os.path.join("sections", f"{i:02d}_{sec['name']}.py"),
                  SECTION + ('    sec.note(1, 1, "C2", 4)\n' if bad else ""))
            write("continuity.md", "state")
        elif label.startswith("review-"):
            i = int(label.split("-")[1])
            sec = compose.arrangement(name)["sections"][i - 1]
            write(os.path.join("reviews", f"{i:02d}_{sec['name']}.json"), json.dumps({"verdict": "pass", "issues": []}))
        elif label == "transitions":
            write("transitions.md", "t")
        elif label == "review":
            write("listening-guide.md", "g")
            write("retrospective.md", "r")
        return "done"

    def test_idea_to_song(self):
        args = argparse.Namespace(idea="a ferry crossing\n at night", name=None, minutes="0.2-1", brief=self.brief,
                                  no_hardware=True, listen=False, model=None, template="bitwig")
        compose.cmd_make(args)
        # the folder took the title the concept stage chose, and its files were updated to match
        d = compose.cdir("night-ferry")
        self.assertTrue(os.path.isdir(d))
        self.assertFalse(os.path.exists(compose.cdir("new-a-ferry-crossing-at-night")))
        self.assertIn("./compose.py build night-ferry", compose.read(os.path.join(d, "arrangement.md")))
        self.assertIn("a ferry crossing at night", compose.read(os.path.join(d, "brief.md")))
        # section 2 failed its check once and was run again with the reason
        self.assertEqual(self.calls, ["concept", "palette", "section-1", "review-01", "section-2", "section-2-try2",
                                      "review-02", "transitions", "review"])
        state = json.load(open(os.path.join(d, "state.json")))
        self.assertTrue(all(v == "passed" for v in state["done"].values()))
        self.assertEqual(len(state["done"]), 6)
        # the finished song is with the others and plays
        text = compose.read(os.path.join(compose.ROOT, "songs", "night-ferry.toml"))
        self.assertTrue(text.startswith("# Night Ferry!. Generated from compositions/night-ferry/"))
        import song
        _, events, duration = song.build(song.tomllib.loads(text))
        self.assertEqual(round(duration), 20)
        self.assertTrue(events)
        # running it again does no more work than finishing
        self.calls.clear()
        compose.cmd_make(args)
        self.assertEqual(self.calls, [])


class BackendTest(unittest.TestCase):
    """--backend opencode: a stage is run by `opencode run`, not by Claude Code."""

    # A stand-in for the opencode program: it records how it was called and prints events like the real one.
    FAKE = """#!{python}
import json, sys
json.dump({{"argv": sys.argv[1:], "prompt": sys.stdin.read()}}, open({record!r}, "w"))
for e in {events!r}:
    print(json.dumps(e))
sys.exit({code})
"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.saved = compose.ROOT, os.environ["PATH"]
        compose.ROOT = self.tmp.name
        compose.create("piece", "brief", "1-2", False)
        self.record = os.path.join(self.tmp.name, "called.json")

    def tearDown(self):
        compose.ROOT, os.environ["PATH"] = self.saved
        self.tmp.cleanup()

    def fake(self, events, code=0):
        bindir = os.path.join(self.tmp.name, "bin")
        os.makedirs(bindir, exist_ok=True)
        path = os.path.join(bindir, "opencode")
        with open(path, "w") as f:
            f.write(self.FAKE.format(python=sys.executable, record=self.record, events=events, code=code))
        os.chmod(path, 0o755)
        os.environ["PATH"] = bindir + os.pathsep + self.saved[1]

    def state(self):
        with open(os.path.join(compose.cdir("piece"), "state.json")) as f:
            return json.load(f)

    def use(self, backend):
        compose.set_backend("piece", argparse.Namespace(backend=backend))

    EVENTS = [
        {"type": "step_start", "part": {}},
        {"type": "text", "part": {"text": "Starting."}},
        {"type": "tool_use", "part": {"tool": "write", "state": {"status": "completed"}}},
        {"type": "step_finish", "part": {"tokens": {"input": 100, "output": 20, "reasoning": 5}, "cost": 0}},
        {"type": "step_start", "part": {}},
        {"type": "text", "part": {"text": "Wrote the concept."}},
        {"type": "step_finish", "part": {"tokens": {"input": 10, "output": 5}, "cost": 0, "reason": "stop"}},
    ]

    def test_a_stage_runs_in_opencode(self):
        self.fake(self.EVENTS)
        self.use("opencode")
        self.assertEqual(self.state()["backend"], "opencode")
        self.assertEqual(compose.claude("piece", "concept", "--write the concept"), "Wrote the concept.")
        with open(self.record) as f:
            called = json.load(f)
        self.assertEqual(called["prompt"], "--write the concept")
        self.assertEqual(called["argv"], ["run", "--agent", "compose", "--auto", "--format", "json", "--archived",
                                          "--title", "piece: concept"])
        compose.claude("piece", "concept", "p", model="prov/m1")
        with open(self.record) as f:
            self.assertEqual(json.load(f)["argv"][-2:], ["--model", "prov/m1"])
        logs = os.listdir(os.path.join(compose.cdir("piece"), "logs"))
        self.assertTrue(any(f.endswith("-concept.jsonl") for f in logs))

    def test_failures_are_reported(self):
        self.use("opencode")
        self.fake([{"type": "error", "error": {"name": "ProviderAuthError"}}])
        with self.assertRaises(compose.Failed) as e:
            compose.claude("piece", "concept", "p")
        self.assertIn("ProviderAuthError", str(e.exception))
        self.fake(self.EVENTS, code=1)
        with self.assertRaises(compose.Failed):
            compose.claude("piece", "concept", "p")
        self.fake([])
        with self.assertRaises(compose.Failed):
            compose.claude("piece", "concept", "p")
        os.environ["PATH"] = os.path.join(self.tmp.name, "nowhere")
        with self.assertRaises(compose.Failed) as e:
            compose.claude("piece", "concept", "p")
        self.assertIn("not installed", str(e.exception))

    def test_the_choice_is_remembered_and_can_be_changed(self):
        self.use(None)
        self.assertNotIn("backend", self.state())
        self.use("opencode")
        self.use(None)
        self.assertEqual(self.state()["backend"], "opencode")
        self.use("claude")
        self.assertNotIn("backend", self.state())

    def test_the_agent_definition_limits_writes_and_commands(self):
        text = compose.read(os.path.join(os.path.dirname(os.path.abspath(compose.__file__)),
                                         ".opencode", "agents", "compose.md"))
        for line in ('"*": deny', '"compositions/**": allow', '"./compose.py *": allow', "webfetch: deny"):
            self.assertIn(line, text)


if __name__ == "__main__":
    unittest.main()
