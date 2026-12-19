### The voice

The recording is a narrator reading, and the music plays under the voice.
`{dir}/narration.json` holds the level of the voice every half second, in
the band where speech is understood (300 Hz to 3.4 kHz); there its speech
measures {speech_db} dBFS.

That band is also where a listener hears music: it is what ordinary
speakers and earbuds reproduce and where the ear is most sensitive. So the
music has to be in it, at the right level. There are two ways to fail, and
the second is the one that has actually happened: an earlier version of
this piece kept so far out of the voice's way that the person who listened
heard "a very low note in the background, repeating every so often, not
music".

- **In the mix the music is turned by {underlay} dB** and the voice is left
  as it is. Measured that way, in every row where the voice speaks, the
  music's speech band must lie **between {under_voice} and {heard_within} dB
  below the voice's**. The "Against the outline" table has this as
  `under voice`. Less than {under_voice} covers the words; more than
  {heard_within} is not heard, and either fails the stage. Only a row whose
  energy is below {heard_from} may be silent.
- **Being in the band means pitched music in the middle register**: chords,
  an arpeggio, a riff, a bass line whose harmonics reach up, roughly from
  G2 to G5. A sine at 49 Hz is not in it however loud it is, and making a
  sub-bass louder does not fix a row that is not heard.
- **Energy changes what the music is, more than how loud it is.** The room
  between "heard" and "covers the words" is about 16 dB, and the outline's
  energies run from 1 to 10. Loudness alone cannot carry that. Carry it with
  density (notes per bar), drive, brightness, register, how many tracks
  play, whether there are drums and what they do. The overall level may
  move more than the speech band does, because bass and kick are outside it.
- **Do not fight the words for attention.** Under a sentence, a repeating
  figure or a riff that the ear can learn and then stop following is right;
  a new tune every bar is wrong. Save the lines that demand to be followed
  for the pauses, for the stretches the outline marks as having no
  narration, and for the peaks.
- **Every preview is also written out mixed under the voice** as
  `previews/NAME.mix.wav`, for the person who listens. You cannot hear it;
  it is why the levels above are measured the way they are.
