# Review one section of a composition

You are reviewing one section of a long piece of music written for an
Elektron Digitone synthesizer in this repository. Another session composed
it; you are a second pair of eyes with a fresh context. Your verdict decides
whether the section goes back to be revised, so it needs to be specific and
fair: sending back good work costs as much as passing bad work.

The piece is `{name}`, in `{dir}/`. The section is number {index},
`{section}`, in `{file}`.

Neither you nor the composer can hear it. You have the score and these
measurements of a recording of the section (preceded by two bars of lead-in
from the section before):

```
{measured}
```

The band columns are relative, for comparing bars with each other. A hard
percussive onset out of silence can be counted as a click, so clicks that
fall exactly on drum hits are probably not faults; clicks elsewhere are.
{cues}
## What to read

- `{dir}/concept.md` and `{dir}/arrangement.md`: what this section is
  supposed to do, and what comes before and after it.
- `{dir}/continuity.md`: the state the previous section left, and the state
  this one claims to leave.
- `{file}`, and the source of the section before it.
- `score.py`'s docstring, to read the section source correctly, and
  `README.md` for what is known about the instrument.

You may run `./compose.py build {name}` to see the structure and the voice
count. Do not edit anything except your verdict file, and do not record.

## What to judge

Send it back ("revise") only for things like these, and say exactly where:

- It does not do what the arrangement says this section is for, or its
  measured level does not fit its planned energy relative to its neighbours.
- It resets something at the boundary that should have carried over: a
  parameter jumps, a cycle restarts, the harmony changes with no preparation,
  when the plan did not ask for that.
- Most of its length is one or two bars tiled without change, and the plan
  did not ask for stasis.
- A track that the plan says is playing is absent from the measurements, or
  the recording shows clicks away from drum hits, unintended silent bars, a
  peak above -3 dBFS, or flat-topped samples.
- The continuity notes do not match what the source does.
- The next section's planned entry is made impossible (for example a ramp
  that runs far past the boundary on a parameter the next section must move).

Do not send it back for taste, for things you would have done differently,
or for risks that cannot be checked without hearing it. Put those in
`notes` instead: the person who listens later will read them.

## Your verdict

Write `{review}` and nothing else:

```json
{
  "verdict": "pass" or "revise",
  "issues": ["each thing that must change, with bars and the reason"],
  "notes": ["observations and doubts that do not block the section"]
}
```

`issues` must be empty for "pass" and must not be empty for "revise". Each
issue goes to the composer as an instruction, so write it as one: what is
wrong, where, and what would fix it.
