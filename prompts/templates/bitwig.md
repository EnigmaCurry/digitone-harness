## Bitwig Studio Session Template — Composer Reference

Compose the song for an Elektron Digitone using four independently recorded mono synthesizer tracks and a shared stereo effects recording. The Bitwig Studio session is preconfigured for mixing and post-production.

### Track layout

| Track | Name | Musical role | EQ low-cut |
|---|---|---|---:|
| 1 | Kick / Thud | Deep rhythmic pulses, kick drums, sub-frequency percussion, rhythmic foundation | 27 Hz |
| 2 | Ticks / Motif | Metallic percussion, syncopated rhythms, plucks, repeating melodic figures | 175 Hz |
| 3 | Pad / Harmony | Evolving chords, drones, atmospheric textures, harmonic development | 110 Hz |
| 4 | Lead / Distance | Expressive melodies, distant calls, counterpoint, emerging and receding motifs | 150 Hz |
| FX | Digitone FX | Shared stereo delay and reverb from the Digitone | — |

### Bitwig processing

Each synthesizer track has a processing chain consisting of:

**EQ+ → Compressor+ → Tool**

| Track | Compression | Attack | Release | Mode |
|---|---:|---:|---:|---|
| Kick | 4:1 | 25 ms | 80 ms | Vanilla |
| Ticks | Light or none | — | — | — |
| Pad | 3:1 | 5 ms | 150 ms | Vanilla |
| Lead | 2:1 | 20 ms | 150 ms | Smooth |

- The kick is centered and strictly mono.
- The pad compressor is sidechained to the kick, allowing approximately 2–3 dB of rhythmic ducking.
- The shared effects recording provides stereo spaciousness.
- Chorus is not used.
- EQ and compression settings are starting points for mixing, not rigid requirements.

### Composition guidelines

- Compose with these four musical roles in mind, but allow each role to evolve throughout the piece.
- Keep the fundamental low-frequency energy primarily on Track 1.
- Avoid relying on bass frequencies below the other tracks' respective EQ cutoffs.
- Consider delays and reverberation part of the composition itself, including their tails, buildup, and decay during transitions.
- Exploit the relationship between kick and pad to create organic rhythmic breathing.
- Respect the Digitone's eight shared synthesizer voices, accounting for overlapping notes and long release times.
- Maintain sufficient dynamic range and headroom for mixing in Bitwig.

The template is intended for long-form, evolving ambient techno, dub techno, Berlin School electronica, and related atmospheric electronic music. It defines the division of musical responsibilities, not the structure, tempo, tonality, or emotional character of any particular song.

**Treat the template as a consistent production environment, not a compositional formula.**
