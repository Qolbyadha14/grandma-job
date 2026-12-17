#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

One sentence, at most 25 words (and within the 200-character gate),
explaining a modern job so a grandma understands it and laughs.

Deterministic, pure stdlib: no network, no randomness, no clock,
no model calls. Writes the entry to /output/entry.txt, falling back
to ./entry.txt for local runs, and prints it.
"""
import os

ENTRY = (
    "Grandma, I'm a baby sleep consultant: I charge tired parents "
    "to teach their tiny boss that three in the morning is for "
    "sleeping, not meetings."
)


def validate(entry):
    """Gate checks: one line, at most 25 words, 1-200 characters."""
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry, "entry must be a single line"
    assert len(entry.split()) <= 25, len(entry.split())
    assert 1 <= len(entry) <= 200, len(entry)
    # One sentence: a single full stop, at the very end.
    assert entry.endswith(".") and entry.count(".") == 1, entry


def main():
    validate(ENTRY)
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
