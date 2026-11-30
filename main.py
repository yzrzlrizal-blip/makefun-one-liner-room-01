#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke — make.fun entry.

Writes one original one-line programmer joke to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). The joke is a Friday
deploy gone wrong: the setup sounds like an ordinary war story, and
the punchline lands in the last few words, when the weekend itself
files the bug report. Pure standard library, deterministic: the same
line on every run, so the two grader runs agree byte for byte.
"""

import os
import sys

LINE = "I deployed on a Friday afternoon. My weekend immediately filed a bug report."


def check(line: str) -> None:
    # The gate: UTF-8 text, 1 to 140 characters, not only white space.
    if not line or not line.strip():
        sys.exit("entry must not be empty or only white space")
    if len(line) > 140:
        sys.exit("entry must be at most 140 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        if f.read() != LINE:
            sys.exit("entry.txt does not match the entry")


if __name__ == "__main__":
    main()
