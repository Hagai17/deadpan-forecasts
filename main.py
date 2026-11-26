#!/usr/bin/env python3
"""Deadpan forecast for a city that does not exist.

Writes the entry line to /output/entry.txt and prints it.
"""

import os

LINE = (
    "Lower Braddock: a high of 16, light winds, and a 30 percent chance of "
    "rain; the remaining 70 percent has been reserved for Saturday's village fête."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
