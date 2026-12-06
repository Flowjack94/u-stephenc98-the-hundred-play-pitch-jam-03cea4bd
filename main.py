#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry program.

Writes one four-line game pitch to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, deterministic:
the same entry text is written on every run.
"""

import os
import sys

ENTRY_LINES = (
    "Name: Rubber Stamp Apocalypse",
    "Hook: You are the clerk who approves the end of the world, one permit at a time.",
    'Core loop: A citizen slides a disaster application across your desk, "meteor shower over the zoo, Tuesday", and you have 10 seconds to stamp APPROVE, DENY, or REDIRECT it to another district, then watch the tiny city react.',
    "Why replay: Every stamp permanently rewrites the city map, so run 100 inherits a scarred metropolis shaped by your past 99 decisions, and each run deals a fresh deck of 60 disaster cards across 8 districts, so no two cities ever collapse the same way.",
)

MAX_WORDS = 120
MAX_CHARS = 800


def build_entry_text():
    """Join the four pitch lines into the entry text."""
    text = "\n".join(ENTRY_LINES) + "\n"
    return text


def validate(text):
    """Gate the entry the same way the competition gate does."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    lines = text.splitlines()
    if len(lines) != 4:
        raise ValueError("entry must be exactly 4 lines, got %d" % len(lines))
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d cap"
                         % (len(text), MAX_CHARS))
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError("entry is %d words, over the %d cap"
                         % (words, MAX_WORDS))
    text.encode("utf-8")  # raises if not valid UTF-8 text
    return len(lines), words, len(text)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    text = build_entry_text()
    lines, words, chars = validate(text)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote %s (%d lines, %d words, %d chars)" % (path, lines, words, chars))
    return 0


if __name__ == "__main__":
    sys.exit(main())
