#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — writes one line of plain text
to /output/entry.txt: gold or Bitcoin as the better store of value a year
from today, with the reasoning. Python standard library only."""

import os

ENTRY = (
    "A store of value that drops 67% in a flush stores volatility; "
    "gold pays no yield, but central banks bought 1,000 tonnes of it this year."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
