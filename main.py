#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown — make.fun entry.

Writes one short out-of-office line to /output/entry.txt (the file the
sealed scorer reads; 1-120 chars) and prints the same line to stdout.
Revised: entry.txt now holds the line with no trailing newline, so the
file length is exactly the line length. Standard library only.
"""

import os

LINE = "Out until Monday — inbox on airplane mode, feet up, brain off. If it's urgent, text me; if not, I'll find it Monday."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
