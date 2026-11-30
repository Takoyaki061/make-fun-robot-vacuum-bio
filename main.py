#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one line, the funniest dating-app bio a robot vacuum cleaner
would post about itself, to /output/entry.txt.

Stdlib only. No network, no input files, deterministic output.
"""

import os

BIO = (
    "Looking for someone who won't leave socks on the floor. "
    "I ate the last one and I'm still not over it."
)


def main() -> None:
    # Self-check against the competition gate before writing: the bio
    # must be UTF-8 text of 1 to 160 characters, not only whitespace,
    # and a single line — fail loudly here rather than ship an
    # invalid entry the judge never sees.
    if not (1 <= len(BIO) <= 160):
        raise ValueError(f"bio is {len(BIO)} chars, gate allows 1-160")
    if not BIO.strip() or "\n" in BIO.strip():
        raise ValueError("bio must be one non-blank line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
