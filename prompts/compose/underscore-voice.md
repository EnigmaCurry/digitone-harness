### The voice

The recording is a narrator reading, and the music goes under the voice:
the listener is there for the words. `{dir}/narration.json` holds the level
of the voice every half second, in the band where speech is understood
(300 Hz to 3.4 kHz); there its speech measures {speech_db} dBFS.

- **In the mix the music is turned by {underlay} dB** and the voice is left as
  it is. Measured that way, the music's speech band must stay at least
  {under_voice} dB below the voice's in every row where the voice speaks. The
  "Against the outline" table has this as `under voice`, and a row below
  {under_voice} fails the stage.
- **So loud music under speech is made of low end and of air, not of
  midrange.** A kick, a bass, a drone below 300 Hz and a hiss above 3.4 kHz
  cost the voice nothing. A distorted chord or a lead in the middle of the
  speech band costs it everything. Under speech, put the weight low, keep
  bright sounds short, and keep melodies out of the voice's range or leave
  them for the gaps.
- **Do not compete for attention.** A new tune under a sentence pulls the
  ear from the sentence. Under speech prefer drones, pulses, repeated
  figures and slow changes of colour; let melody and riff speak in the
  pauses, in the stretches the outline marks as having no narration, and
  where the outline's energy is at its highest.
- **Every preview is also written out mixed under the voice** as
  `previews/NAME.mix.wav`, for the person who listens. You cannot hear it;
  it is why the levels above are measured the way they are.
