#!/usr/bin/env python3
"""Funniest One-Line Performance Review — make.fun entry.

Writes the entry line to /output/entry.txt. Standard library only.

The gate accepts UTF-8 text of 1 to 140 characters, not only white space,
so the line is validated against that range before it is written: a line
outside the range fails loudly here instead of shipping an invalid entry.
"""

from pathlib import Path

ENTRY = (
    "Meets Expectations: spent a week describing a five-minute task, "
    "then asked why it took six. Recommend promotion \u2014 mine."
)

MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        raise ValueError(
            f"entry is {len(ENTRY)} characters, outside the 1-140 gate"
        )
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
