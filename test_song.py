"""Tests for song building. No hardware needed: python3 -m unittest"""
import unittest

import params
import song


class PitchTest(unittest.TestCase):
    def test_names(self):
        self.assertEqual(song.parse_pitch("C4"), 60)
        self.assertEqual(song.parse_pitch("A4"), 69)
        self.assertEqual(song.parse_pitch("F#3"), 54)
        self.assertEqual(song.parse_pitch("Bb2"), 46)
        self.assertEqual(song.parse_pitch("C-1"), 0)
        self.assertEqual(song.parse_pitch(72), 72)

    def test_bad(self):
        for bad in ("H2", "C", "C99", 128, -1):
            with self.assertRaises(song.SongError):
                song.parse_pitch(bad)


class BuildTest(unittest.TestCase):
    def test_note_timing(self):
        # 120 bpm, 16th notes: one step is 0.125 s.
        setup, events, duration = song.build(
            {"bpm": 120, "steps": 16, "track": {"2": {"notes": [[4, "C4", 2, 90]]}}}
        )
        self.assertEqual(setup, [])
        self.assertEqual(duration, 2.0)
        self.assertEqual(events, [
            (0.5, song.ON, bytes([0x91, 60, 90])),
            (0.75, song.OFF, bytes([0x81, 60, 0])),
        ])

    def test_chord_and_loops(self):
        _, events, duration = song.build(
            {"steps": 4, "loops": 3, "track": {"1": {"notes": [[0, ["C4", "E4"], 1]]}}}
        )
        self.assertEqual(sum(1 for e in events if e[1] == song.ON), 6)
        self.assertEqual(duration, 3 * 4 * 0.125)

    def test_retrigger_releases_before_it_restarts(self):
        _, events, _ = song.build(
            {"steps": 4, "track": {"1": {"notes": [[0, "C4", 1], [1, "C4", 1]]}}}
        )
        self.assertEqual([e[1] for e in events], [song.ON, song.OFF, song.ON, song.OFF])

    def test_sound_starts_from_the_init_patch(self):
        setup, events, _ = song.build({
            "fx": {"channel": 12, "reverb_mix": 70},
            "track": {"3": {"sound": {"filter_freq": 64}}},
        })
        self.assertEqual(events, [])
        fx = {m[1]: m[2] for m in setup if m[0] == 0xBB}
        self.assertEqual(len(fx), len(params.FX))
        self.assertEqual(fx[params.FX["reverb_mix"]], 70)
        self.assertEqual(fx[params.FX["delay_time"]], params.FX_INIT["delay_time"])
        sent = {m[1]: m[2] for m in setup if m[0] == 0xB2}
        self.assertEqual(len(fx) + len(sent), len(setup))
        self.assertEqual(len(sent), len(params.TRACK))
        self.assertEqual(sent[params.TRACK["filter_freq"]], 64)
        self.assertEqual(sent[params.TRACK["volume"]], params.INIT["volume"])

    def test_no_sound_table_sends_nothing(self):
        setup, _, _ = song.build({"track": {"1": {"notes": [[0, "C4", 1]]}}})
        self.assertEqual(setup, [])

    def test_repeat_and_play_ranges(self):
        track = {"repeat": 4, "notes": [[1, "C4", 1]], "play": [[4, 12]]}
        _, events, _ = song.build({"steps": 16, "track": {"1": track}})
        starts = [t / 0.125 for t, order, _ in events if order == song.ON]
        self.assertEqual(starts, [5, 9])

    def test_notes_are_released_at_the_end_of_the_song(self):
        track = {"repeat": 4, "notes": [[2, "C4", 6]]}
        _, events, duration = song.build({"steps": 8, "track": {"1": track}})
        offs = [t for t, order, _ in events if order == song.OFF]
        self.assertEqual(offs, [duration, duration])

    def test_voice_load_counts_simultaneous_notes(self):
        chord = ["C3", "D3", "E3", "F3", "G3", "A3", "B3", "C4"]
        peak, overloads = song.voice_load({"track": {"1": {"notes": [[0, chord, 4]]}}})
        self.assertEqual((peak, overloads), (8, []))
        two = {"1": {"notes": [[0, chord, 4]]}, "2": {"notes": [[2, "C2", 1]]}}
        peak, overloads = song.voice_load({"track": two})
        self.assertEqual(peak, 9)
        self.assertEqual(overloads, [(2.0, 9)])

    def test_voice_load_counts_release_tails(self):
        def peak(release):
            sound = {"amp_release": release}
            return song.voice_load({"track": {"1": {"sound": sound, "notes": [[0, "C3", 1], [1, "D3", 1]]}}})[0]
        self.assertEqual(peak(0), 1)    # the first note is gone when the second starts
        self.assertEqual(peak(100), 2)  # still fading

    def test_voice_load_plucks_end_on_their_own(self):
        sound = {"amp_sustain": 0, "amp_decay": 10, "amp_release": 127}
        notes = [[0, "C3", 8], [4, "D3", 4]]
        peak, _ = song.voice_load({"track": {"1": {"sound": sound, "notes": notes}}})
        self.assertEqual(peak, 1)

    def test_automation_interpolates_and_holds(self):
        _, events, _ = song.build({
            "steps": 4,
            "track": {"1": {"automation": {"filter_freq": [[1, 0], [2, 8]]}}},
        })
        # Each point is one NRPN: select filter frequency (1, 20), then coarse and fine value.
        self.assertTrue(all(m[:6] == bytes([0xB0, 99, 1, 0xB0, 98, 20]) for _, _, m in events))
        values = [(t, m[8] + m[11] / 128) for t, _, m in events]
        # Flat at 0 until step 1, a ramp to 8 at step 2 (one unit per point), then held.
        self.assertEqual(values[0], (0.0, 0))
        self.assertEqual(values[1:], [(0.125 + i / 64, float(i)) for i in range(1, 9)])

    def test_automation_uses_the_fine_byte(self):
        _, events, _ = song.build({
            "steps": 16,
            "track": {"1": {"automation": {"pan": [[0, 60], [16, 61]]}}},
        })
        fine = [m[11] for _, _, m in events]
        self.assertEqual(len(events), 128)        # one unit spread over 128 points
        self.assertEqual(fine[:3], [0, 1, 2])
        self.assertTrue(all(m[8] == 60 for _, _, m in events))

    def test_bend_curve(self):
        setup, events, _ = song.build({
            "steps": 2,
            "track": {"2": {"automation": {"bend": [[0, 0], [1, 1]]}}},
        })
        self.assertEqual(setup, [bytes([0xE1, 0, 64])])     # starts centred
        values = [m[1] | m[2] << 7 for _, _, m in events]
        self.assertEqual(values[0], 8192)
        self.assertEqual(values[-1], 16383)                 # full bend up, then held
        self.assertEqual(values, sorted(values))
        self.assertTrue(all(m[0] == 0xE1 for _, _, m in events))

    def test_vibrato_swings_around_the_centre(self):
        _, events, _ = song.build({
            "bpm": 120, "steps": 16,
            "track": {"1": {"vibrato": {"rate": 5, "depth": 0.5}}},
        })
        values = [m[1] | m[2] << 7 for _, _, m in events]
        self.assertAlmostEqual(max(values), 8192 + 4096, delta=40)
        self.assertAlmostEqual(min(values), 8192 - 4096, delta=40)

    def test_play_recentres_the_bend(self):
        sent = []

        class Fake:
            def send(self, *data):
                sent.append(bytes(data))

        setup, events, duration = song.build({
            "bpm": 6000, "steps": 1,
            "track": {"3": {"automation": {"bend": [[0, 1]]}}},
        })
        song.play(Fake(), setup, events, duration)
        self.assertEqual(sent[-1], bytes([0xE2, 0, 64]))

    def test_clock(self):
        self.assertIsNone(song.clock_bpm({"bpm": 100}))
        self.assertEqual(song.clock_bpm({"bpm": 100, "clock": True}), 100)
        self.assertEqual(song.clock_bpm({"bpm": 100, "clock": 86}), 86)
        with self.assertRaises(song.SongError):
            song.clock_bpm({"clock": "yes"})

    def test_errors(self):
        bad_songs = [
            {"track": {"1": {"sound": {"nope": 1}}}},
            {"track": {"1": {"sound": {"filter_freq": 200}}}},
            {"track": {"1": {"notes": [[99, "C4", 1]]}}},
            {"track": {"1": {"notes": [[0, "C4"]]}}},
            {"track": {"lead": {"notes": []}}},
            {"fx": {"nope": 1}},
            {"track": {"1": {"repeat": 4, "notes": [[4, "C4", 1]]}}},
            {"track": {"1": {"play": [4, 8]}}},
            {"track": {"1": {"automation": {"pan": [[0, 200]]}}}},
            {"track": {"1": {"automation": {"bend": [[0, 2]]}}}},
            {"track": {"1": {"vibrato": {"rate": 5}}}},
            {"track": {"1": {"vibrato": {"rate": 5, "depth": 3}}}},
        ]
        for bad in bad_songs:
            with self.assertRaises(song.SongError, msg=bad):
                song.build(bad)


if __name__ == "__main__":
    unittest.main()
