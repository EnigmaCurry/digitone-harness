import tomllib
import unittest

import score
import song


def two_sections():
    s = score.Score(bpm=120)
    s.sound(1, filter_freq=40)
    a = s.section("a", bars=4)
    b = s.section("b", bars=8)
    return s, a, b


class SectionTest(unittest.TestCase):
    def test_sections_follow_each_other(self):
        s, a, b = two_sections()
        self.assertEqual((a.start, a.steps, b.start, b.steps), (0, 64, 64, 128))
        self.assertEqual(s.steps, 192)
        self.assertEqual(b.bar(2), 16)
        self.assertEqual(b.bar(2, beat=3, step=1), 25)
        s.tail(2)
        self.assertEqual(s.steps, 224)

    def test_notes_are_placed_on_the_absolute_timeline(self):
        s, a, b = two_sections()
        b.note(1, 4, "C3", 2, 90)
        b.note(1, -2, "D3", 1)                 # a pickup before the section
        a.note(2, 60, ["C4", "E4"], 20)        # rings on into the next section
        data = s.song()
        self.assertEqual(data["track"]["1"]["notes"], [[62, 50, 1, 100], [68, 48, 2, 90]])
        self.assertEqual(data["track"]["2"]["notes"], [[60, [60, 64], 20, 100]])
        _, events, _ = song.build(data)
        offs = [t for t, order, m in events if order == song.OFF and m[0] == 0x81]
        self.assertAlmostEqual(offs[0], 80 * 0.125)   # not cut at the section boundary

    def test_repeat_tiles_a_phrase_and_can_vary_it(self):
        s, a, _ = two_sections()
        a.repeat(1, [(0, "C2", 2), (6, "C2", 1)], every=16, vary=lambda i, p: None if i == 2 else p)
        steps = [n[0] for n in s.song()["track"]["1"]["notes"]]
        self.assertEqual(steps, [0, 6, 16, 22, 48, 54])

    def test_a_note_after_the_end_is_refused(self):
        s, a, b = two_sections()
        b.note(1, 128, "C3", 1)
        with self.assertRaises(score.ScoreError):
            s.song()


class AutomationTest(unittest.TestCase):
    def curve(self, s, track="1", name="filter_freq"):
        table = s.song()["fx"] if track == "fx" else s.song()["track"][track]
        return table["automation"][name]

    def test_a_parameter_holds_between_gestures(self):
        s, a, b = two_sections()
        a.ramp(1, "filter_freq", to=80, start=0, end=32)
        b.ramp(1, "filter_freq", to=100, start=64, end=128)      # absolute 128 to 192
        pts = self.curve(s)
        self.assertEqual(pts, [[0, 40], [32, 80], [128, 80], [192, 100]])
        # Halfway between the gestures the value has not moved.
        self.assertEqual(song.curve_at(sorted(map(tuple, pts)), 100), 80)

    def test_a_ramp_starts_from_the_sound_value(self):
        s, a, b = two_sections()
        b.ramp(1, "filter_freq", to=90, start=0, end=16)
        self.assertEqual(self.curve(s), [[0, 40], [64, 40], [80, 90]])

    def test_a_jump_keeps_its_direction(self):
        s, a, b = two_sections()
        a.ramp(1, "filter_freq", to=100, start=0, end=32)
        b.set(1, "filter_freq", 20)
        pts = self.curve(s)
        self.assertEqual(pts, [[0, 40], [32, 100], [64 - score.EPS, 100], [64, 20]])
        self.assertEqual(sorted(map(tuple, pts)), [tuple(p) for p in pts])   # sorting does not reorder it

    def test_overlapping_gestures_are_refused(self):
        s, a, b = two_sections()
        a.ramp(1, "filter_freq", to=100, start=0, end=80)      # runs into b
        b.ramp(1, "filter_freq", to=20, start=8, end=16)
        with self.assertRaises(score.ScoreError):
            s.song()

    def test_effects_and_bend(self):
        s, a, b = two_sections()
        s.fx(delay_feedback=30)
        b.ramp("fx", "delay_feedback", to=50, start=0, end=64)
        b.bend(2, [(0, 0), (4, -0.5), (8, 0)])
        self.assertEqual(self.curve(s, "fx", "delay_feedback"), [[0, 30], [64, 30], [128, 50]])
        self.assertEqual(self.curve(s, "2", "bend"), [[0, 0], [64, 0], [68, -0.5], [72, 0]])
        song.build(s.song())

    def test_bad_values_are_refused(self):
        s, a, _ = two_sections()
        for bad in (lambda: a.set(1, "no_such_thing", 5), lambda: a.set(1, "filter_freq", 200),
                    lambda: a.curve(1, "filter_freq", [(4, 10), (2, 20)]),
                    lambda: a.curve(1, "filter_freq", [(0, 10), (2, None)]),
                    lambda: a.note(5, 0, "C3", 1), lambda: s.sound(1, nope=3), lambda: s.section("a", 4)):
            with self.assertRaises(score.ScoreError):
                bad()


class PhraseTest(unittest.TestCase):
    P = [(0, "C3", 2), (4, "E3", 1, 80), (6, "G3", 2)]

    def test_transformations(self):
        self.assertEqual([n[1] for n in score.transpose(self.P, 12)], [60, 64, 67])
        self.assertEqual([n[0] for n in score.shift(self.P, 3)], [3, 7, 9])
        self.assertEqual([(n[0], n[2]) for n in score.stretch(self.P, 2)], [(0, 4), (8, 2), (12, 4)])
        self.assertEqual([(n[0], n[1]) for n in score.retrograde(self.P, 8)], [(0, 55), (3, 52), (6, 48)])
        self.assertEqual([n[1] for n in score.invert(self.P, "C3")], [48, 44, 41])
        self.assertEqual(len(score.thin(self.P, [0, 2])), 2)
        self.assertEqual([n[3] for n in score.accent(self.P, [110, 70])], [110, 70, 110])
        self.assertEqual([n[3] for n in score.scale(self.P, velocity=0.5)], [50, 40, 50])

    def test_rng_repeats(self):
        s = score.Score(bpm=120, seed=3)
        self.assertEqual(s.rng("hats").random(), s.rng("hats").random())
        self.assertNotEqual(s.rng("hats").random(), s.rng("bass").random())


class OutputTest(unittest.TestCase):
    def test_toml_round_trip(self):
        s, a, b = two_sections()
        s.fx(reverb_mix=40)
        s.vibrato(2, rate=5, depth=[(0, 0), (100, 0.05)], delay=2)
        a.note(1, 0.5, "C2", 3.25, 101)
        a.note(2, 0, ["C4", "G4"], 8)
        b.ramp(1, "filter_freq", to=90.5, start=0, end=16)
        data = s.song()
        self.assertEqual(tomllib.loads(s.toml()), data)
        self.assertEqual(data["sections"][1], {"name": "b", "start": 64, "steps": 128})
        self.assertIn("voices", s.report())


class WindowTest(unittest.TestCase):
    def test_step_range(self):
        data = {"steps": 192, "sections": [{"name": "a", "start": 0, "steps": 64}, {"name": "b", "start": 64, "steps": 128}]}
        self.assertEqual(song.step_range(data, bars="2:3"), (16, 48))
        self.assertEqual(song.step_range(data, bars="5:"), (64, 192))
        self.assertEqual(song.step_range(data, section="b"), (64, 192))
        self.assertEqual(song.step_range(data, section="a:b"), (0, 192))
        self.assertEqual(song.step_range(data, section="b", lead_in=2), (32, 192))
        for bad in ({"bars": "x"}, {"section": "zz"}, {"bars": "40:"}, {"bars": "1:2", "section": "a"}):
            with self.assertRaises(song.SongError):
                song.step_range(data, **bad)

    def test_window_chases_parameters(self):
        s, a, b = two_sections()
        a.ramp(1, "filter_freq", to=100, start=0, end=32)
        a.bend(1, [(0, 0), (8, 0.5)])
        a.note(1, 0, "C3", 4)
        b.note(1, 0, "D3", 4)
        _, events, _ = song.build(s.song())
        chase, cut = song.window(events, 64 * 0.125, 192 * 0.125)
        # the filter as the ramp left it, and the bend still half up
        self.assertIn(song.nrpn_message(0, song.params.NRPN["filter_freq"], 100 * 128), chase)
        self.assertIn(song.bend_message(0, song.BEND_CENTRE + round(0.5 * 8191)), chase)
        self.assertEqual(len(chase), 2)
        ons = [(t, m[1]) for t, order, m in cut if order == song.ON]
        self.assertEqual(ons, [(0.0, 50)])


if __name__ == "__main__":
    unittest.main()
