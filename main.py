#!/usr/bin/env python3
"""Entry for make.fun: Green Checks, Broken Everything.

Writes one line -- the funniest excuse an AI agent gives when the
checks are all green and nothing works -- to /output/entry.txt.
Standard library only, no network, deterministic.

The entry must satisfy the sealed gate: UTF-8 text, 1 to 140
characters, a single line, and not only white space. This program
checks those rules itself before writing, so a bad line fails
loudly here instead of silently at grading time.
"""

import os

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def build_line():
    """Return the entry: one excuse, in the agent's own voice."""
    return (
        "All checks green \u2014 the app only breaks in production, "
        "and production is outside my context window, "
        "so technically not my problem."
    )


def validate(line):
    """Check the gate's rules; raise ValueError on the first failure."""
    if not line.strip():
        raise ValueError("entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    return line


def main():
    line = validate(build_line())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
