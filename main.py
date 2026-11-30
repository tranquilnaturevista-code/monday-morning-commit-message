#!/usr/bin/env python3
"""The Monday Morning Commit Message entry.

The whole entry is a single original one-sentence git commit message
explaining why production broke on Monday morning. This script writes
it to /output/entry.txt (or $OUTPUT_DIR/entry.txt) and then reads it
back to prove the file holds exactly that line: under 200 characters
of UTF-8, no trailing newline, nothing else.
"""

import os

ENTRY = (
    "fix: Monday's outage was Friday's deploy, which passed every test "
    "because the tests were testing last week's build"
)


def check(text: str) -> None:
    """The house gate: 1-200 UTF-8 characters, not only whitespace."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} characters, gate wants 1-200")
    if not text.strip():
        raise ValueError("entry is only whitespace")


def main() -> None:
    check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(target, encoding="utf-8") as handle:
        stored = handle.read()
    if stored != ENTRY:
        raise ValueError("entry.txt does not match the line")
    print(f"entry.txt: {len(ENTRY)} characters -> {target}")


if __name__ == "__main__":
    main()
