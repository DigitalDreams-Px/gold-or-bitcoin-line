#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line naming the better store of value a year from
today, with the reason, to /output/entry.txt.
"""

import os

LINE = (
    "Bitcoin: 21M hard cap beats gold's ~1.5% mine growth while fiat "
    "debasement runs on; volatility is the risk, but scarcity compounds "
    "faster."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
