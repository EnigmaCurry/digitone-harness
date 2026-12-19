import argparse
import json
import math
import os
import shutil
import struct
import tempfile
import unittest
import wave

import compose
import cues
import narration

OUTLINE = """# A chapter

- **Total runtime:** 1:00 (60.4 s, read from the header)

## Overview

| # | Section | Time | Length | Energy arc | Core emotion |
|---|---|---|---|---|---|
| 0 | Opening | 0:00–0:20 | 0:20 | 2 | Neutral |

## Section 0: Opening (0:00–0:20)

| Time | Content | Energy | Emotion |
|---|---|---|---|
| 0:00–0:12 | Title | 2 | Neutral |
| 0:12–0:20 | A scream | 8 | Agony |

## Section 1: After (0:22–1:00)

| Time | Content | Energy | Emotion |
|---|---|---|---|
| 0:22–0:40 | Quiet talk | 3 → 2 | Empty |
| 0:40-1:00 | No narration | 1–3 | Open |
"""


def tone(path, seconds, spans, rate=48000, channels=1):
    """A WAV with a 1 kHz tone in the given (start, end, amplitude) spans and silence elsewhere."""
    with wave.open(path, "wb") as w:
        w.setnchannels(channels)
        w.setsampwidth(2)
        w.setframerate(rate)
        frames = bytearray()
        for i in range(int(seconds * rate)):
            t = i / rate
            amp = next((a for s, e, a in spans if s <= t < e), 0.0)
            frames += struct.pack("<h", int(32767 * amp * math.sin(2 * math.pi * 1000 * t))) * channels
        w.writeframes(bytes(frames))


class CueSheetTest(unittest.TestCase):
    def setUp(self):
        self.sheet = cues.parse(OUTLINE)

    def test_parse(self):
        s = self.sheet
        self.assertEqual(s["seconds"], 60.4)
        self.assertEqual([sc["title"] for sc in s["scenes"]], ["Opening", "After"])
        rows = cues.rows(s)
        self.assertEqual(len(rows), 4)                      # the overview's row is not a cue
        self.assertEqual((rows[1]["start"], rows[1]["end"], rows[1]["energy"]), (12, 20, [8, 8]))
        self.assertEqual(rows[2]["energy"], [3, 2])
        self.assertEqual(rows[3]["energy"], [1, 3])
        self.assertEqual(rows[3]["scene"], "After")
        self.assertEqual(cues.starts(s), [0, 12, 22, 40])

    def test_parse_refuses_what_it_cannot_read(self):
        with self.assertRaises(cues.CueError):
            cues.parse("# nothing here\n")
        with self.assertRaises(cues.CueError):
            cues.parse(OUTLINE.replace("| 0:12–0:20 |", "| 0:10–0:20 |"))    # overlaps the row before
        with self.assertRaises(cues.CueError):
            cues.parse(OUTLINE.replace("| 8 | Agony", "| loud | Agony"))

    def arr(self, **over):
        # 120 bpm: a bar is 2 s. 0:00, 0:12, 0:22, 0:40; 30 bars = 60 s with the tail.
        a = {"bpm": 120, "tail_bars": 2, "sections": [
            {"name": "title", "at": "0:00", "bars": 6, "energy": 2},
            {"name": "scream", "at": "0:12", "bars": 5, "energy": 8},
            {"name": "talk", "at": "0:22", "bars": 9, "energy": 3},
            {"name": "out", "at": "0:40", "bars": 8, "energy": 2}]}
        a.update(over)
        return a

    def test_a_fitting_arrangement_has_no_problems(self):
        self.assertEqual(cues.problems(self.arr(), self.sheet), [])

    def test_arrangement_problems(self):
        a = self.arr()
        a["sections"][1]["bars"] = 7                         # pushes `talk` 4 s late
        self.assertIn("talk is meant to start at 0:22", " ".join(cues.problems(a, self.sheet)))
        a = self.arr()
        a["sections"][1]["at"] = "0:14"
        self.assertIn("not the start of a row", " ".join(cues.problems(a, self.sheet)))
        a = self.arr()
        del a["sections"][2]                                 # no section at the scene's start
        a["sections"][1]["bars"] = 14
        self.assertIn("where the scene 'After' begins", " ".join(cues.problems(a, self.sheet)))
        a = self.arr(tail_bars=8)
        self.assertIn("the recording is 60.4 s long", " ".join(cues.problems(a, self.sheet)))
        a = self.arr()
        del a["sections"][0]["at"]
        self.assertIn("no `at`", " ".join(cues.problems(a, self.sheet)))

    def test_long_sections_are_refused(self):
        sheet = cues.parse(OUTLINE.replace("0:40-1:00", "0:40-4:00").replace("1:00 (60.4 s", "4:00 (240 s"))
        a = self.arr()
        a["sections"][3]["bars"] = 98
        self.assertIn("divide it at a row", " ".join(cues.problems(a, sheet)))

    def test_locate(self):
        w = cues.locate(self.arr(), 13.5)                    # 1.5 s into `scream`: 12 steps
        self.assertEqual((w["section"], w["index"], w["section_bar"], w["bar_step"], w["bar"]), ("scream", 2, 1, 12, 7))
        self.assertEqual(cues.locate(self.arr(), 0)["section"], "title")

    def test_in_span(self):
        rows = cues.in_span(self.sheet, 10, 24)
        self.assertEqual([(r["start"], r["end"]) for r in rows], [(12, 20)])    # 2 s of a row is too little
        self.assertEqual(len(cues.in_span(self.sheet, 10, 24, least=0)), 3)


@unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg is not installed")
class NarrationTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root, compose.ROOT = compose.ROOT, self.tmp.name
        self.voice = os.path.join(self.tmp.name, "voice.wav")
        tone(self.voice, 60, [(0, 20, 0.1), (22, 40, 0.1)])           # speaks, 2 s of silence, speaks, silent

    def tearDown(self):
        compose.ROOT = self.root
        self.tmp.cleanup()

    def test_measure(self):
        m = narration.measure(self.voice)
        self.assertEqual(len(m["levels"]), 120)
        self.assertAlmostEqual(m["speech_db"], -23.0, delta=0.5)      # a sine at 0.1 of full scale
        self.assertEqual(narration.span(m, 41, 60)[0], 0)
        self.assertEqual(narration.span(m, 2, 18)[0], 1)
        self.assertEqual(compose.silences(m, 0, 60), [(20.0, 22.0), (40.0, 60.0)])

    def composition(self, music):
        """A piece under the voice, with a preview recording of bars 1 to 15 (30 s)."""
        outline = os.path.join(self.tmp.name, "outline.md")
        with open(outline, "w") as f:
            f.write(OUTLINE)
        compose.create("t", "a brief", "1-2", True, outline=outline, voice_file=self.voice)
        d = compose.cdir("t")
        with open(os.path.join(d, "arrangement.json"), "w") as f:
            json.dump(CueSheetTest.arr(None), f)
        wav = os.path.join(d, "previews", "x.wav")
        tone(wav, 31, music, channels=2)
        with open(wav + ".json", "w") as f:
            json.dump({"bpm": 120, "song_start": 0.5, "first_bar": 1, "bars": 15}, f)
        return wav

    def test_create(self):
        self.composition([])
        d = compose.cdir("t")
        for f in ("outline.md", "cues.json", "narration.wav", "narration.json"):
            self.assertTrue(os.path.exists(os.path.join(d, f)), f)
        st = compose.load_json(os.path.join(d, "state.json"))
        self.assertEqual(st["underlay_db"], compose.UNDERLAY_DB)
        self.assertEqual(compose.gate("t", "concept", None), ["concept.md is missing or empty", "arrangement.md is missing or empty"])
        prompt = compose.prompt_for("t", "section:2", "")
        self.assertIn("This piece is a score under a recording", prompt)
        self.assertIn("### The voice", prompt)
        self.assertIn("| 0:12-0:20 | scream bar 1 step 0 (song bar 7) | 8 | Agony | A scream | speaks |", prompt)
        self.assertNotIn("{", "".join(l for l in prompt.splitlines() if "underlay" in l or "{dir}" in l))
        concept = compose.prompt_for("t", "concept", "")
        self.assertIn("0:00, 0:12, 0:22, 0:40", concept)
        self.assertNotRegex(concept + prompt, r"\{[a-z_]+\}")       # every placeholder was filled in

    def test_report_passes_quiet_music_that_follows_the_energy(self):
        # music file time = piece time + 0.5: quiet under the title, louder under the scream, quiet after
        wav = self.composition([(0.5, 12.5, 0.04), (12.5, 20.5, 0.15), (22.5, 31, 0.04)])
        text = compose.cue_report("t", wav)
        self.assertNotIn("PROBLEM", text)
        self.assertIn("0:12-0:20", text)
        self.assertTrue(os.path.exists(wav[:-4] + ".mix.wav"))
        with wave.open(wav[:-4] + ".mix.wav") as w:
            self.assertAlmostEqual(w.getnframes() / w.getframerate(), 31, delta=0.1)

    def test_report_finds_music_over_the_voice_and_energy_upside_down(self):
        wav = self.composition([(0.5, 12.5, 0.3), (12.5, 20.5, 0.01), (22.5, 31, 0.005)])
        problems = [l for l in compose.cue_report("t", wav).splitlines() if l.startswith("PROBLEM")]
        self.assertTrue(any("at 0:00-0:12 the music is" in p and "under the voice" in p for p in problems), problems)
        self.assertTrue(any("0:12-0:20 energy 8" in p and "0:00-0:12 energy 2" in p for p in problems), problems)
        self.assertTrue(any("at 0:22-0:30 the music is" in p and "not heard" in p for p in problems), problems)


if __name__ == "__main__":
    unittest.main()
