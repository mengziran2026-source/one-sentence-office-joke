#!/usr/bin/env python3
"""Write one original office-life joke to /output/entry.txt.

The joke is a single sentence, well under the 200 characters the
competition allows, and the program is deterministic: every run writes
the same bytes, so two runs of the entry always agree.

The competition's grader provides /output and runs `python3 main.py` with
no arguments. OUTPUT_DIR exists only so the program can be run and read
somewhere else (a laptop, CI) without touching the grader's path.
"""

import os
from pathlib import Path

JOKE = (
    "Gary's retirement cake already says \"We'll miss you,\" the conference "
    "room is booked, and all that's left is for someone to tell Gary."
)

MIN_CHARS, MAX_CHARS = 1, 199


def output_path() -> Path:
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    # The gate takes UTF-8 text of 1 to 199 characters, so fail loudly here
    # rather than hand the grader a file it will refuse.
    count = len(JOKE)
    if not MIN_CHARS <= count <= MAX_CHARS or not JOKE.strip():
        raise SystemExit(f"entry is {count} characters, outside the gate's range")

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(JOKE, encoding="utf-8")
    print(f"wrote {count} characters to {path}")


if __name__ == "__main__":
    main()
