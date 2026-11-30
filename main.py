#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — entry program.

Writes one line defending sambal on vanilla ice cream to
/output/entry.txt. Python 3 standard library only.
"""

import os

ENTRY = (
    "Sambal on vanilla ice cream is genius: the cold cream softens "
    "the chilli's punch, the heat sharpens the vanilla, and every "
    "spoonful proves sweet and fire were always meant to share a bowl."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back verification: the bytes on disk must match the entry exactly.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise ValueError("read-back mismatch: entry.txt differs from ENTRY")


if __name__ == "__main__":
    main()
