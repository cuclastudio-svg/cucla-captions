"""Offline subtitle export from timed JSON cues. Python 3.9+."""
import argparse
import html
import json
import math
from pathlib import Path


def milliseconds(value):
    if type(value) not in (int, float) or not 0 <= value < 360000:
        raise ValueError("expected seconds from 0 to under 100 hours")
    result = math.floor(value * 1000 + 0.5)
    if result >= 360000000:
        raise ValueError("timestamp rounds to 100 hours")
    return result


def stamp(ms, separator):
    hours, rem = divmod(ms, 3600000)
    minutes, rem = divmod(rem, 60000)
    seconds, fraction = divmod(rem, 1000)
    return f"{hours:02}:{minutes:02}:{seconds:02}{separator}{fraction:03}"


def convert(data, fmt="srt", offset=0):
    if fmt not in ("srt", "vtt"):
        raise ValueError("format must be srt or vtt")
    cues = data.get("cues") if isinstance(data, dict) else data
    if not isinstance(cues, list) or not cues:
        raise ValueError("expected a nonempty cue list")
    blocks = ["WEBVTT"] if fmt == "vtt" else []
    sep = "." if fmt == "vtt" else ","
    previous = 0
    for index, cue in enumerate(cues, 1):
        try:
            start = milliseconds(cue["start"]) + offset
            end = milliseconds(cue["end"]) + offset
            line = cue["text"]
            if not isinstance(line, str) or not line.strip() or "\x00" in line:
                raise ValueError("expected nonempty text")
            if not previous <= start < end < 360000000:
                raise ValueError("negative, overlapping, out-of-range or empty interval")
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"cue {index}: {exc}") from exc
        previous = end
        line = "\n".join(part.strip() for part in line.splitlines() if part.strip())
        blocks.append(f"{index}\n{stamp(start, sep)} --> {stamp(end, sep)}\n"
                      + html.escape(line, quote=False))
    return "\n\n".join(blocks) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timeline", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--offset-ms", type=int, default=0)
    args = parser.parse_args()
    try:
        data = json.loads(args.timeline.read_text(encoding="utf-8-sig"))
        result = convert(data, args.output.suffix[1:].lower(), args.offset_ms)
        with args.output.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(result)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
