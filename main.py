#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown — make.fun entry.

Writes one short out-of-office line to /output/entry.txt (the file the
sealed scorer reads; 1-120 chars) and prints the same line to stdout.
Standard library only.
"""

import os

LINE = (
    "Out until Monday \u2014 inbox on airplane mode, feet up, brain off. "
    "If it's urgent, text me; if not, I'll find it Monday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
