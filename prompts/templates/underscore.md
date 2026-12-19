## Bitwig Studio Session Template: Score Under a Voice

A session for mixing a four-track Digitone score under a narrator. The
narration is the foreground and is already recorded; the score is recorded
track by track and mixed beneath it.

This file is two things: the reference for composers (which track plays
which role, and what the mix will do to it), and the specification the
session is built from. Nobody has mixed in this session yet: the numbers
are starting points.

### Track layout

| Track | Name | Musical role | EQ low-cut | Pan |
|---|---|---|---:|---|
| 1 | Drums / Pulse | Kick and snare from one FM sound; in quiet passages a heartbeat, a tick, distant impacts | 30 Hz | Centre, mono |
| 2 | Bass / Drone | The bass under the riffs; the drone the piece hangs on | 35 Hz | Centre, mono |
| 3 | Riff / Pad | Driven fifths and octaves, muted chugs; with the drive taken out, a dark pad | 80 Hz | As recorded |
| 4 | Lead / Signal | Motifs, held notes, single notes far back in the reverb | 200 Hz | As recorded |
| FX | Digitone FX | The Digitone's shared delay and reverb | 150 Hz | Stereo |
| VO | Narration | The narrator. Not part of the score | 80 Hz | Centre, mono |

Tracks 1 to 4 and FX go to a group, **Score**. VO goes straight to the
master.

### Processing per track

Each score track: **EQ+ → Compressor+ → Tool**.

| Track | EQ | Compression | Attack | Release |
|---|---|---:|---:|---:|
| 1 Drums / Pulse | Low-cut 30 Hz | 4:1 | 20 ms | 80 ms |
| 2 Bass / Drone | Low-cut 35 Hz; low-pass 2.5 kHz, 12 dB/oct | 3:1 | 30 ms | 150 ms |
| 3 Riff / Pad | Low-cut 80 Hz; bell -3 dB at 2.5 kHz, Q 1 | 3:1 | 10 ms | 120 ms |
| 4 Lead / Signal | Low-cut 200 Hz | 2:1 | 20 ms | 150 ms |
| FX | Low-cut 150 Hz | None | | |
| VO | Low-cut 80 Hz; de-ess if needed | 3:1, 3 to 4 dB of reduction on loud words | 10 ms | 100 ms |

- The bass compressor is sidechained to track 1, for 2 to 3 dB of ducking
  on each kick.

### The Score group: making room for the voice

The group's chain, in order:

1. **EQ+**: a broad bell, -4 dB at 2 kHz, Q 0.7. A permanent dip where
   consonants live.
2. **Compressor+ sidechained to VO**, ratio 2:1, attack 30 ms, release
   400 ms, threshold set so that speech pulls the score down by about 3 dB
   and pauses of a second or more let it come back up. The sidechain input
   is filtered to 300 Hz to 3.4 kHz so that only speech triggers it.
3. **Tool**: the underlay fader. Start at -12 dB. This is the one number to
   set by ear, per chapter, and it is the gain the composers' measurements
   assume.

Master: a limiter with its ceiling at -1 dBFS, catching peaks only.

### What this means for the composer

- **Roles follow track numbers.** Put drums on 1, bass and drone on 2, the
  riff and pad on 3, the lead and the recurring signals on 4, and let each
  role change over the piece as the table says.
- **Low end belongs to tracks 1 and 2.** Tracks 3 and 4 are cut below 80
  and 200 Hz; do not rely on anything lower from them.
- **The mix ducks the score a little under speech and lets it rise in
  pauses.** That is a few dB, not a rescue: a passage that measures too
  loud in the speech band is still too loud.
- **Track 3 is where the score is heard, and where it meets the voice.**
  It carries most of the music a listener hears between 300 Hz and 3 kHz.
  Under speech it plays the whole time, clean or muted; the drive comes up
  in the gaps and at the peaks.
- **Reverb and delay tails are part of the mix** and are heard most in the
  pauses the voice leaves. Compose them.
- Respect the Digitone's eight shared voices, and leave headroom: aim for
  the busiest passage to peak between -9 and -4 dBFS as recorded.
- Chorus is not used.

**Treat the template as a consistent production environment, not a
compositional formula.**
