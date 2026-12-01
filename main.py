#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — entry program.

Writes a single-line pitch for a completely useless everyday invention
to /output/entry.txt. The pitch is a named made-up object (the SnoozeLamp),
an ordinary job it does worse than nothing (lighting your bedside), and a
straight face throughout.
"""

import os

PITCH = (
    "Investors, meet the SnoozeLamp: a bedside lamp that switches itself off "
    "the moment you open a book, then sells the darkness back to you as a "
    "premium sleep feature."
)


def main() -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 200, f"pitch must be 1-200 chars, got {len(text)}"
    assert text.strip(), "pitch must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
