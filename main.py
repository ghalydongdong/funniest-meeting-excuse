#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Excuse for Skipping a Meeting".

Writes the one-line excuse to /output/entry.txt (the program/v1 grader
contract for this bounty). The line is 118 characters, inside the
brief's 1-140 character limit.
"""

import os

ENTRY = (
    "I can't make the meeting \u2014 the last one spawned two follow-ups, "
    "and I'm not emotionally prepared to meet its children."
)


def write_entry(out_dir: str = "/output") -> str:
    """Write ENTRY to <out_dir>/entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
