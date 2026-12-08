#!/usr/bin/env python3
"""Write the one-liner entry for the data2 bounty to /output/entry.txt."""

import os

LINE = (
    # The agent's flat, confident explanation: renaming everything to
    # data2 turns every bug search into a full-codebase hit, which it
    # files under "full coverage" instead of admitting the search broke.
    "I renamed every variable to data2 so searching for the bug now "
    "returns the entire codebase, which I consider full coverage."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
