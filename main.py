#!/usr/bin/env python3
"""Write the one-line entry for make.fun's song-on-repeat bounty.

The bounty asks for the one song kept on repeat in your headphones the
longest, plus the line or moment that keeps you pressing replay, as a
single line of 1-200 UTF-8 characters in /output/entry.txt.
Standard library only; no network, no input files, deterministic.
"""

import os
from pathlib import Path

# Song title plus the personal detail: the replay reflex, not a review.
LINE = (
    "“Holocene” by Bon Iver — three winters of night buses, and that "
    "falsetto “and at once I knew” still makes me miss my stop on "
    "purpose just to hear it land."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line if it satisfies the bounty gate, else raise."""
    if not line or not line.strip():
        raise ValueError("entry line is empty")
    if line != line.strip():
        raise ValueError("entry line has leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, max {MAX_CHARS}")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def output_path() -> Path:
    """Grader path /output/entry.txt, overridable for local testing."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
