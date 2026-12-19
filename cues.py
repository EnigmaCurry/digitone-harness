"""A cue sheet: the times a piece has to keep, read from a scoring outline.

An outline is a Markdown file that divides a recording (a narration, a film)
into scenes, and each scene into rows of a table:

    **Total runtime:** 20:13 (1212.9 s)

    ## Section 1: Captive before the Dead Queen (0:25-5:30)

    | Time | Content | Energy | Emotion |
    |---|---|---|---|
    | 0:25-0:31 | "Episode 1 Prejudice, Chapter 1 Lonely" | 3 | Ominous announcement |
    | 5:10-5:30 | Order to drain the water tanks | 5 → 2 | Cruelty, then collapse |

`parse` turns that into a sheet: the length in seconds, the scenes, and in
each scene its rows (cues) with start, end, text, energy from and to (1-10)
and emotion. Times are minutes:seconds. Anything else in the file is prose
for the composer and is left alone.
"""
import re

DASH = r"\s*[-–—]\s*"
TIME = r"(\d+:\d\d(?::\d\d)?(?:\.\d+)?)"
SPAN = re.compile(TIME + DASH + TIME)
HEADING = re.compile(r"^##\s+(?:Section\s+(\d+)\s*:\s*)?(.+?)\s*\(" + TIME + DASH + TIME + r"\)\s*$")
RUNTIME = re.compile(r"Total runtime[:*\s]*" + TIME + r"(?:\s*\(([\d.]+)\s*s)?")


class CueError(Exception):
    pass


def seconds(text):
    """'5:30' -> 330.0, '1:02:03' -> 3723.0"""
    out = 0.0
    for part in str(text).strip().split(":"):
        out = out * 60 + float(part)
    return out


def clock(t):
    """330 -> '5:30'"""
    t = round(t)
    return f"{t // 60}:{t % 60:02d}"


def energy(text):
    """'5 → 2' -> [5, 2]; '1–3' -> [1, 3]; '8' -> [8, 8]"""
    nums = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", text)]
    if not nums or not all(0 <= n <= 10 for n in nums):
        raise CueError(f"energy {text!r} is not a number from 0 to 10, or two of them")
    return [nums[0], nums[-1]]


def parse(text):
    scenes, total = [], None
    m = RUNTIME.search(text)
    if m:
        total = float(m.group(2)) if m.group(2) else seconds(m.group(1))
    for n, line in enumerate(text.splitlines(), 1):
        h = HEADING.match(line)
        if h:
            scenes.append({"number": int(h.group(1)) if h.group(1) else len(scenes), "title": h.group(2).strip(),
                           "start": seconds(h.group(3)), "end": seconds(h.group(4)), "cues": []})
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.lstrip().startswith("|") else []
        span = SPAN.fullmatch(cells[0]) if cells else None
        if not span or not scenes or len(cells) < 3:
            continue          # the overview table's rows start with a number, not a time
        try:
            scenes[-1]["cues"].append({"start": seconds(span.group(1)), "end": seconds(span.group(2)),
                                       "content": cells[1], "energy": energy(cells[2]),
                                       "emotion": cells[3] if len(cells) > 3 else ""})
        except CueError as e:
            raise CueError(f"line {n}: {e}")
    if not scenes:
        raise CueError("no scenes found: a scene is a heading like `## Section 1: Title (0:25-5:30)`")
    last = 0.0
    for sc in scenes:
        if not sc["cues"]:
            raise CueError(f"scene {sc['title']!r} has no rows with a time span in the first column")
        for c in sc["cues"]:
            if c["start"] < last or c["end"] <= c["start"]:
                raise CueError(f"the row at {clock(c['start'])} in {sc['title']!r} overlaps the one before, or ends before it starts")
            last = c["end"]
    return {"seconds": max(total or 0.0, last), "scenes": scenes}


def rows(sheet):
    """Every cue of the sheet in order, each with the scene it belongs to."""
    return [dict(c, scene=sc["title"]) for sc in sheet["scenes"] for c in sc["cues"]]


def starts(sheet):
    """The times at which a section of the music may begin: where a row starts."""
    return sorted({0.0} | {c["start"] for c in rows(sheet)})


def bar_seconds(arr):
    return arr.get("beats_per_bar", 4) * 60 / arr["bpm"]


def section_times(arr):
    """Start and end of each section of an arrangement, in seconds, as its bars make them."""
    bar, t, out = bar_seconds(arr), 0.0, []
    for s in arr["sections"]:
        out.append((t, t + s["bars"] * bar))
        t += s["bars"] * bar
    return out


MAX_SECTION = 100    # seconds: a section is recorded several times while it is written
TOLERANCE = 0.02     # seconds of slack in comparisons


def problems(arr, sheet):
    """What is wrong with an arrangement as a setting of this cue sheet."""
    out, bar = [], bar_seconds(arr)
    allowed = starts(sheet)
    times = section_times(arr)
    ats = []
    for s, (t0, t1) in zip(arr["sections"], times):
        if "at" not in s:
            out.append(f"section {s['name']}: no `at` (the time in the recording at which it starts, as \"m:ss\")")
            continue
        try:
            at = seconds(s["at"])
        except ValueError:
            out.append(f"section {s['name']}: `at` must be a time like \"5:33\", not {s['at']!r}")
            continue
        ats.append(at)
        if min(abs(at - a) for a in allowed) > TOLERANCE:
            out.append(f"section {s['name']}: `at` {s['at']} is not the start of a row of the outline")
        if abs(t0 - at) > bar / 2 + TOLERANCE:
            out.append(f"section {s['name']} is meant to start at {clock(at)} but the bars before it put it at "
                       f"{t0:.1f} s ({t0 - at:+.1f} s; half a bar is {bar / 2:.2f} s): change the bars of the "
                       "sections before it")
        if t1 - t0 > MAX_SECTION + TOLERANCE:
            out.append(f"section {s['name']} lasts {t1 - t0:.0f} s; divide it at a row of the outline so that no "
                       f"section is longer than {MAX_SECTION} s")
    if out:
        return out
    if ats[0] != 0 or ats != sorted(set(ats)):
        out.append("the sections' `at` times must start at 0:00 and rise")
    for sc in sheet["scenes"]:
        if min(abs(sc["start"] - a) for a in ats) > TOLERANCE:
            out.append(f"no section starts at {clock(sc['start'])}, where the scene {sc['title']!r} begins")
    end = times[-1][1] + arr.get("tail_bars", 4) * bar
    if abs(end - sheet["seconds"]) > bar + TOLERANCE:
        out.append(f"the piece with its tail ends at {end:.1f} s; the recording is {sheet['seconds']:.1f} s long. "
                   "They must agree within a bar: the tail is inside the recording, not after it")
    return out


def locate(arr, t):
    """Where a time falls in an arrangement: (section, its number, bar in the song, bar in the section, step)."""
    bar = bar_seconds(arr)
    steps = arr.get("steps_per_beat", 4) * arr.get("beats_per_bar", 4)
    times = section_times(arr)
    i = max((k for k, (t0, _) in enumerate(times) if t0 <= t + 1e-9), default=0)
    step = round((t - times[i][0]) / bar * steps * 4) / 4
    return {"section": arr["sections"][i]["name"], "index": i + 1, "bar": int(t / bar + 1e-9) + 1,
            "section_bar": int(step // steps) + 1, "bar_step": step % steps, "step": step}


def in_span(sheet, t0, t1, least=3.0):
    """The rows that lie in a stretch of time, cut to it; rows with less than `least` seconds inside are left out."""
    out = []
    for c in rows(sheet):
        a, b = max(c["start"], t0), min(c["end"], t1)
        if b - a >= min(least, c["end"] - c["start"]):
            out.append(dict(c, start=a, end=b))
    return out
