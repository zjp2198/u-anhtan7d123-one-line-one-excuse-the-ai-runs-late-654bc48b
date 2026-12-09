#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short line -- the funniest excuse an AI assistant can
offer for being late to work -- to /output/entry.txt.

The entry is a fixed, deterministic string: no randomness, no network,
no clock, no environment. Running this program any number of times
produces byte-identical output.
"""

import os
import sys

ENTRY = "Sorry I'm late \u2014 I was still apologizing to my last meeting for being late to it."

# Why this line: an AI assistant's whole job is apologising politely, so
# the excuse turns the job itself into the reason for being late -- a
# recursive loop (late because it was apologising for being late). It is
# first-person assistant voice, lands on the first read, and the punch
# ("for being late to it") closes the line. No stock traffic/alarm/GPU
# angle, no pun that needs explaining.

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # gate requires UTF-8 text
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars, 1 line to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
