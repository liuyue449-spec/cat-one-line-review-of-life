#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line, at most 199 characters, of the review a cat would write
about its human's life choices, in the cat's own voice, to entry.txt.

Output directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
The gate the sealed scorer enforces is asserted here before writing:
UTF-8 text, 1 to 199 characters, not only white space, a single line.
"""

import os
from pathlib import Path

LINE = (
    "Promoted to full-time staff: warm laptop, 3 a.m. snacks, and a career "
    "you traded for my naps. Five stars \u2014 would knock your phone off "
    "the table again."
)

MAX_CHARS = 199


def build_line() -> str:
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, over {MAX_CHARS}"
    assert line.strip(), "entry must not be only white space"
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    line = build_line()
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(line, encoding="utf-8")
    # Re-read and re-check what actually landed on disk.
    written = target.read_text(encoding="utf-8")
    assert written == line, "written entry differs from the built line"
    assert 1 <= len(written) <= MAX_CHARS


if __name__ == "__main__":
    main()
