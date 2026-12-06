#!/usr/bin/env python3
"""Last Slice, One Line — the last slice of pizza nobody took, in its own voice.

Writes the entry line to <output>/entry.txt. The slice speaks in the
first person: three people opened the box, looked at it, and chose hunger.
The punch lands on the last words — so seen and so unwanted at once, the
paradox of being looked at and passed over. No cheese or cold angle; the
twist is the paradox itself.
"""
import os

ENTRY = "Three people opened the box, looked at me, and chose hunger — I have never felt so seen and so unwanted."

MAX_CHARS = 140


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    line = ENTRY.strip()
    if not line or len(line) > MAX_CHARS:
        raise SystemExit("entry out of gate")
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
