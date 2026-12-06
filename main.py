#!/usr/bin/env python3
"""Hot Take — one controversial but true line about AI coding agents.

Writes exactly one line to /output/entry.txt (or $ENTRY_OUTPUT).
Python 3.13 stdlib only, deterministic, no network, no secrets.
"""
import os

ENTRY = (
    "AI coding agents don't write bad code; they write code nobody reads "
    "\u2014 and the real bug is the engineer who stopped reviewing diffs."
)


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
