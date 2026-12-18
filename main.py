#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "I opened the fridge at midnight and found half a lemon, "
    "three sauces, and the precise moment my standards quietly resigned."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
