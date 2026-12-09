#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late, one sentence under
140 characters, to entry.txt. The laugh comes first and believability
second, per the judge brief: the line piles up specific, escalating
obstacles (parade, school zones, one very slow tractor) on a mundane
trip, so it reads like something a real person would say out loud.

Output goes to MAKEFUN_OUTPUT_DIR when set, else /output, matching the
program/v1 harness contract (the entry program writes /output/entry.txt).
"""

import os

ENTRY_LINE = (
    "I left on time, but my GPS rerouted me through a parade, two school "
    "zones, and one very slow tractor with nowhere to be."
)


def main() -> None:
    # Gate self-check: the sealed scorer accepts 1-140 UTF-8 characters,
    # not only white space, on a single line.
    if not 1 <= len(ENTRY_LINE) <= 140:
        raise ValueError("entry line must be 1-140 characters")
    if "\n" in ENTRY_LINE or not ENTRY_LINE.strip():
        raise ValueError("entry line must be a single non-blank line")
    if not ENTRY_LINE.endswith("."):
        raise ValueError("entry line must be one sentence ending in a period")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
