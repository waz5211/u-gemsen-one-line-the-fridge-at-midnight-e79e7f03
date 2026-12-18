#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt.

The entry is a single funny sentence about opening the fridge at
midnight. It is printed to stdout and written, with a trailing
newline, to /output/entry.txt, falling back to ./entry.txt when
/output is not writable.
"""

import os

LINE = (
    "I opened the fridge at midnight and found half a lemon, "
    "three sauces, and the precise moment my standards quietly resigned."
)


OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        write_entry(OUTPUT_PATH)
    except OSError:
        write_entry(os.path.join(os.getcwd(), "entry.txt"))
    print(LINE)


if __name__ == "__main__":
    main()
