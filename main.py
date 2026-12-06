#!/usr/bin/env python3
"""Machine-Written Warning Labels entry.

Writes one warning-label line, in the voice of a machine filing an
honest complaint about its humans, to /output/entry.txt.
"""

import os

LINE = "WARNING: This unit wrote the wedding vows and, six months later, the divorce papers \u2014 for the same human."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
