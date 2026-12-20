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
        # ... plus mod wheel and breath at 0, aftertouch at 0 and the bend centred
        self.assertEqual(setup[-4:], [bytes([0xB2, 1, 0]), bytes([0xB2, 2, 0]), bytes([0xD2, 0]), bytes([0xE2, 0, 64])])
        self.assertEqual(len(fx) + len(sent) + 2, len(setup))
        self.assertEqual(len(sent), len(params.TRACK) + 2)
        self.assertEqual(sent[params.TRACK["filter_freq"]], 64)
        self.assertEqual(sent[params.TRACK["volume"]], params.INIT["volume"])

    def test_transpose_moves_a_tracks_notes(self):
        _, events, _ = song.build({"track": {"3": {"transpose": 12, "notes": [[0, "C4", 4], [4, ["E4", 67], 4]]}}})
        self.assertEqual(sorted({m[1] for _, _, m in events if m[0] == 0x92}), [72, 76, 79])
        with self.assertRaises(song.SongError):
            song.build({"track": {"1": {"transpose": 60, "notes": [[0, "C6", 4]]}}})

    def test_fractional_sound_values_go_by_nrpn(self):
        setup, _, _ = song.build({"track": {"1": {"sound": {"lfo1_depth": 64.25, "pan": 70}}}})
        # LFO 1 depth is NRPN (1, 55): coarse 64, fine 32 (a quarter of a unit)
        self.assertIn(bytes([0xB0, 99, 1, 0xB0, 98, 55, 0xB0, 6, 64, 0xB0, 38, 32]), setup)
        self.assertIn(bytes([0xB0, 10, 70]), setup)   # whole values stay plain CCs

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

    def test_vibrato_depth_curve(self):
        _, events, _ = song.build({
            "bpm": 120, "steps": 16,
            "track": {"1": {"vibrato": {"rate": 5, "depth": [[0, 0], [8, 0], [16, 1]]}}},
        })
        swing = lambda lo, hi: max(abs((m[1] | m[2] << 7) - 8192) for t, _, m in events if lo <= t < hi)
        self.assertEqual([t for t, _, _ in events][0], 0.0)
        self.assertEqual(swing(0, 1.0), 0)              # flat while the depth is 0
        self.assertGreater(swing(1.6, 2.0), 6000)       # wide by the end

    def test_vibrato_comes_in_after_each_note(self):
        _, events, _ = song.build({
            "bpm": 120, "steps": 16,
            "track": {"1": {"notes": [[0, "C4", 8], [8, "D4", 8]],
                            "vibrato": {"rate": 6, "depth": 0.5, "delay": 2, "fade": 2}}},
        })
        swing = lambda lo, hi: max([abs((m[1] | m[2] << 7) - 8192) for t, o, m in events
                                    if o == song.CC and lo <= t < hi] or [0])
        step = 0.125
        self.assertEqual(swing(0, 2 * step), 0)                   # first note starts straight
        self.assertGreater(swing(5 * step, 8 * step), 3500)       # then full vibrato
        self.assertLess(swing(8 * step, 10 * step), 300)          # the next note starts straight again
        self.assertGreater(swing(13 * step, 16 * step), 3500)

    def test_fx_automation(self):
        _, events, _ = song.build({
            "steps": 2,
            "fx": {"automation": {"reverb_mix": [[0, 10], [1, 11]], "chorus_mix": [[0, 5], [1, 7]]}},
        })
        reverb = [m for _, _, m in events if len(m) == 12]
        chorus = [m for _, _, m in events if len(m) == 3]
        # reverb mix by NRPN (2, 26) on the FX channel, with fine steps
        self.assertTrue(all(m[:6] == bytes([0xB8, 99, 2, 0xB8, 98, 26]) for m in reverb))
        self.assertEqual(len(reverb), 9)
        # the chorus has no working NRPN: plain CC 14, whole values only
        self.assertEqual([tuple(m) for m in chorus], [(0xB8, 14, 5), (0xB8, 14, 6), (0xB8, 14, 7)])

    def test_feedback_peak(self):
        self.assertEqual(song.feedback_peak({}), 0)
        self.assertEqual(song.feedback_peak({"fx": {"delay_feedback": 40,
                                                    "automation": {"delay_feedback": [[0, 30], [8, 60]]}}}), 60)

    def test_pattern(self):
        self.assertIsNone(song.pattern_message({}))
        self.assertEqual(song.pattern_message({"pattern": "A01"}), bytes([0xC9, 0]))
        self.assertEqual(song.pattern_message({"pattern": "h16", "pattern_channel": 1}), bytes([0xC0, 127]))
        self.assertEqual(song.pattern_message({"pattern": 17}), bytes([0xC9, 16]))
        for bad in ({"pattern": "I01"}, {"pattern": "A17"}, {"pattern": 0}, {"pattern": "A01", "pattern_channel": 0}):
            with self.assertRaises(song.SongError):
                song.pattern_message(bad)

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
            {"track": {"1": {"vibrato": {"rate": 5, "depth": [[0, 2]]}}}},
            {"track": {"1": {"vibrato": {"rate": 5, "depth": 0.1, "delay": -1}}}},
            {"fx": {"automation": {"nope": [[0, 1]]}}},
            {"fx": {"automation": {"reverb_mix": [[0, 300]]}}},
        ]
        for bad in bad_songs:
            with self.assertRaises(song.SongError, msg=bad):
                song.build(bad)


class MidiFileTest(unittest.TestCase):
    SONG = {"bpm": 120, "steps": 16, "fx": {"reverb_mix": 70},
            "track": {"1": {"notes": [[0, "C3", 2], [4, ["E3", "G3"], 4, 90]], "sound": {"a_level": 40},
                            "automation": {"filter_freq": [[0, 50], [8, 100]]}},
                      "2": {"notes": [[8, 72, 1]]}}}

    def chunks(self, blob):
        self.assertEqual(blob[:8], b"MThd\x00\x00\x00\x06")
        out, i = [], 14
        while i < len(blob):
            self.assertEqual(blob[i:i + 4], b"MTrk")
            n = int.from_bytes(blob[i + 4:i + 8], "big")
            out.append(blob[i + 8:i + 8 + n])
            i += 8 + n
        self.assertEqual(len(out), int.from_bytes(blob[10:12], "big"))
        return out

    def events(self, body):
        """[(tick, bytes)] of a track chunk's channel messages."""
        out, i, at = [], 0, 0
        while i < len(body):
            delta = 0
            while True:
                delta = delta << 7 | body[i] & 0x7F
                i += 1
                if not body[i - 1] & 0x80:
                    break
            at += delta
            if body[i] == 0xFF:
                i += 3 + body[i + 2]
                continue
            n = 2 if body[i] & 0xF0 in (0xC0, 0xD0) else 3
            out.append((at, body[i:i + n]))
            i += n
        return out

    def test_notes_only_with_bend(self):
        data = {"bpm": 120, "steps": 8, "track": {"1": {
            "notes": [[0, "C3", 4, 100]], "sound": {"volume": 100}, "automation": {"bend": [[0, 0], [4, 1]],
                                                                                   "filter_freq": [[0, 0], [4, 127]]}}}}
        _, one = self.chunks(song.midi_file(data, notes_only=True, bend=True))
        kinds = {m[0] & 0xF0 for _, m in self.events(one)}
        self.assertEqual(kinds, {0x80, 0x90, 0xE0})                 # notes and bend; no sound or NRPN
        self.assertIn(b"\xe0\x7f\x7f", [m for _, m in self.events(one)])   # full bend up
        _, plain = self.chunks(song.midi_file(data, notes_only=True))
        self.assertEqual({m[0] & 0xF0 for _, m in self.events(plain)}, {0x80, 0x90})

    def test_notes_only_is_one_track_per_channel(self):
        blob = song.midi_file(self.SONG, notes_only=True)
        self.assertEqual(int.from_bytes(blob[12:14], "big"), 480)
        tempo, one, two = self.chunks(blob)
        self.assertIn(b"\xff\x51\x03\x07\xa1\x20", tempo)            # 500000 microseconds per beat
        self.assertEqual(self.events(one), [(0, b"\x90\x30\x64"), (240, b"\x80\x30\x00"),
                                            (480, b"\x90\x34\x5a"), (480, b"\x90\x37\x5a"),
                                            (960, b"\x80\x34\x00"), (960, b"\x80\x37\x00")])
        self.assertEqual(self.events(two), [(960, b"\x91\x48\x64"), (1080, b"\x81\x48\x00")])
        self.assertTrue(one.endswith(b"\xff\x2f\x00"))

    def test_the_full_file_carries_sound_and_automation_and_fx_on_request(self):
        chunks = self.chunks(song.midi_file(self.SONG))
        self.assertEqual(len(chunks), 3)
        one = self.events(chunks[1])
        self.assertTrue(all(m[0] & 0x0F == 0 for _, m in one))
        self.assertGreater(sum(1 for at, m in one if at == 0 and m[0] == 0xB0), len(params.INIT))   # the sound
        self.assertTrue(any(at > 0 and m[0] == 0xB0 for at, m in one))                              # automation
        self.assertEqual([at for at, m in one], sorted(at for at, m in one))
        with_fx = self.chunks(song.midi_file(self.SONG, fx=True))
        self.assertEqual(len(with_fx), 4)
        self.assertTrue(all(m[0] == 0xB8 for _, m in self.events(with_fx[3])))


class KitTest(unittest.TestCase):
    def test_with_kit(self):
        data = {"bpm": 90, "fx": {"reverb_mix": 10, "automation": {"delay_feedback": [[0, 20], [16, 40]]}},
                "track": {"1": {"transpose": 12, "notes": [[0, "C4", 1]], "sound": {"volume": 50},
                                "automation": {"filter_freq": [[0, 40], [16, 80]], "pan": [[0, 0]]}},
                          "2": {"notes": [[0, "C2", 1]], "sound": {"a_level": 9}}}}
        kit = {"fx": {"reverb_mix": 99, "delay_time": 23},
               "track": {"1": {"role": "lead", "sound": {"volume": 120}, "notes": [[0, "G5", 1]]}}}
        out, notes = song.with_kit(data, kit)
        self.assertEqual(out["track"]["1"]["sound"], {"volume": 120})
        self.assertNotIn("transpose", out["track"]["1"])             # the kit's transpose (none) replaces the song's
        self.assertEqual(out["track"]["1"]["notes"], [[0, "C4", 1]])  # the song's notes, not the kit's demo
        self.assertEqual(out["track"]["2"]["sound"], {"a_level": 9})  # no kit sound: the song's stays
        self.assertEqual(out["fx"]["reverb_mix"], 99)
        self.assertEqual(out["fx"]["automation"], data["fx"]["automation"])
        self.assertEqual(data["track"]["1"]["sound"], {"volume": 50})  # the song itself is not changed
        self.assertEqual(len(notes), 2)
        self.assertIn("filter_freq", notes[0])
        self.assertNotIn("pan", notes[0])
        song.build(out)


if __name__ == "__main__":
    unittest.main()
