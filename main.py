#!/usr/bin/env python3
"""Write the one-line entry for make.fun's song-on-repeat bounty.

The bounty asks for the one song kept on repeat in your headphones the
longest, plus the line or moment that keeps you pressing replay, as a
single line of 1-200 UTF-8 characters in /output/entry.txt.
Standard library only; no network, no input files, deterministic.
"""

import os
import re
import tempfile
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
    if "```" in line:
        raise ValueError("entry line must not be a code block")
    if re.search(r"https?://|www\.|@\w", line):
        raise ValueError("entry line must not carry links or handles")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def output_path() -> Path:
    """Grader path /output/entry.txt, overridable for local testing."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def write_entry(line: str, path: Path) -> None:
    """Write atomically so a partial file can never be graded."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main() -> None:
    write_entry(validate(LINE), output_path())


if __name__ == "__main__":
    main()
