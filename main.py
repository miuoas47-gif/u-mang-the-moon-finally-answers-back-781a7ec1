#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun bounty entry.

Writes a single line of text, in the voice of the Moon, answering everyone
who has ever stared up at it: the wishes, the howls and the late-night
promises. The program takes no arguments and writes the line to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when that is set).
"""

import os
import sys

# The Moon's answer: four billion years of listening, one comeback.
LINE = (
    "Four billion years of wishes, howls, and 3 a.m. promises \u2014 and the "
    "best you've got is 'make him text back'? I move oceans. Aim higher."
)


def output_dir() -> str:
    """Where entry.txt goes: the sandbox's /output, or a local fallback."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> int:
    text = LINE
    if not (1 <= len(text) <= 240) or not text.strip():
        print("entry line fails the 1-240 character gate", file=sys.stderr)
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back: a silent short write must fail loudly, never pass.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("entry.txt did not round-trip", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
