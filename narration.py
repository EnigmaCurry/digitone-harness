"""A voice recording that a piece is written to sit under: where it speaks,
how loud it is, and what a recording of the music does to it.

Everything is measured in the band where speech is understood, 300 Hz to
3.4 kHz, in windows of half a second. `ffmpeg` does the decoding, filtering
and mixing; it is needed only for pieces written under a narration.

These numbers show where music is loud in the band the voice needs. They do
not show whether the words can still be followed: that takes a listener.
"""
import array
import math
import os
import subprocess

WINDOW = 0.5              # seconds per measurement
RATE = 8000               # sample rate the levels are measured at
BAND = (300, 3400)        # the speech band, in Hz
SPEAKING_BELOW_TOP = 25   # a window counts as speech if it is within this many dB of the loud windows
SILENT = -99.0


class NarrationError(Exception):
    pass


def ffmpeg(args, capture=False):
    env = dict(os.environ)
    env.pop("LD_LIBRARY_PATH", None)   # the harness's audio libraries are not ffmpeg's
    try:
        r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", *args],
                           capture_output=True, env=env)
    except FileNotFoundError:
        raise NarrationError("ffmpeg is not installed (or not on PATH); a piece under a narration needs it")
    if r.returncode:
        raise NarrationError("ffmpeg: " + (r.stderr.decode(errors="replace").strip().splitlines() or ["failed"])[-1])
    return r.stdout if capture else None


def extract(src, dst):
    """The sound of any audio or video file as a mono 48 kHz WAV."""
    ffmpeg(["-y", "-i", src, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", dst])


def db(power):
    return round(10 * math.log10(power), 1) if power > 0 else SILENT


def levels(path, start=0.0, seconds=None, band=True):
    """Level per window, in dBFS: of the speech band, or of everything with band=False."""
    args = ["-ss", f"{max(0.0, start):.3f}"] + (["-t", f"{seconds:.3f}"] if seconds is not None else []) + ["-i", path]
    if band:
        args += ["-af", f"highpass=f={BAND[0]}:p=2,lowpass=f={BAND[1]}:p=2"]
    raw = ffmpeg(args + ["-vn", "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-"], capture=True)
    data = array.array("h", raw[:len(raw) // 2 * 2])
    n = int(RATE * WINDOW)
    return [db(sum(x * x for x in data[i:i + n]) / n / 32768 ** 2) for i in range(0, len(data) - n + 1, n)]


def mean(values):
    """The level of several windows taken together (a mean of power, not of dB)."""
    values = [v for v in values if v > SILENT]
    return db(sum(10 ** (v / 10) for v in values) / len(values)) if values else SILENT


def measure(path):
    """What a narration's levels say: the level of its speech, and which windows have speech in them."""
    lv = levels(path)
    loud = sorted(v for v in lv if v > SILENT)
    if not loud:
        raise NarrationError(f"{path} is silent")
    floor = loud[int(len(loud) * 0.9)] - SPEAKING_BELOW_TOP
    return {"window": WINDOW, "band": list(BAND), "speech_db": mean([v for v in lv if v >= floor]),
            "speaking_above": round(floor, 1), "levels": lv}


def span(info, t0, t1):
    """The voice between two times: (share of the windows with speech in them, the level of that speech)."""
    w = info["window"]
    part = info["levels"][int(t0 / w):max(int(t0 / w) + 1, int(math.ceil(t1 / w)))]
    said = [v for v in part if v >= info["speaking_above"]]
    return (len(said) / len(part) if part else 0.0), mean(said)


def mix(music, narration, out, music_at, gain_db):
    """Music and voice together as one file. `music_at`: the time in the
    narration at which the music file begins (negative: the music file starts
    before the narration does). The music is turned by `gain_db`; the voice is
    left as it is."""
    voice = ["-ss", f"{music_at:.3f}", "-i", narration] if music_at >= 0 else ["-i", narration]
    delay = f"adelay={round(-music_at * 1000)}:all=1," if music_at < 0 else ""
    ffmpeg(["-y", "-i", music, *voice, "-filter_complex",
            f"[0:a]volume={gain_db:.2f}dB[m];[1:a]{delay}aformat=channel_layouts=stereo[v];"
            "[m][v]amix=inputs=2:duration=first:normalize=0[o]",
            "-map", "[o]", "-c:a", "pcm_s16le", out])
