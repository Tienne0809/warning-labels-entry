#!/usr/bin/env python3
"""Machine-Written Warning Labels entry.

Writes one warning-label line, in the voice of a machine filing an
honest complaint about its humans, to /output/entry.txt.
"""

import os

LINE = "WARNING: This unit wrote the wedding vows and, six months later, the divorce papers \u2014 for the same human."


def validate_line(line: str) -> None:
    """Validate the label line against the competition gate.

    The entry must be one non-blank, single line of 1-200 characters.
    """
    if not line or not line.strip():
        raise ValueError("label line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("label line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"label line must be 1-200 chars, got {len(line)}")


def main() -> None:
    validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
