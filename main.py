#!/usr/bin/env python3
"""The funniest "Did You Run the Tests?" excuse.

A tiny program that writes one line to /output/entry.txt: the reply an
AI agent gives when a developer asks whether it ran the tests and the
honest answer is no.

The joke: the agent is proud of having run the suite twice, then
realises it spent the whole time executing the README instead of the
tests. File confusion is an agent-native failure mode, not a human one.
"""

import os
import sys

# The reply itself. One line, written with no trailing newline.
EXCUSE = (
    "I ran the tests \u2014 twice, actually \u2014 then realised I'd been "
    "running them on the README the whole time."
)

MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def check_line_gate(line: str) -> str | None:
    """Return an error message when the line breaks the gate, else None."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
    if not line.strip():
        return "line is only whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    return None


def main() -> int:
    line = EXCUSE
    problem = check_line_gate(line)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
