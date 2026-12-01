#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line (make.fun, program/v1).

Writes a single one-line pitch (1-199 characters) to /output/entry.txt.
Deterministic: no randomness, no network, no environment reads.
"""

import os

ENTRY = (
    "Sir, this cube is summer in a box: melt it, drink it, and for one "
    "glorious minute the South Pole feels like the tropics."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line (gate: one line, 1-199 chars)"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
