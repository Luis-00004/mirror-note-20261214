#!/usr/bin/env python3
"""Mirror Note re-entry: a one-line note for the bathroom mirror.

New mechanism (replacing the earlier hair angle): two concrete domestic
details the reader can verify in the mirror right now -- toothpaste on
the chin and coffee already on -- resolve into a compliment that frames
the relationship itself as the writer's favorite decision. The teasing
observation earns the sincere ending, so the note reads as lived-in
affection rather than a generic morning greeting.

Writes NOTE plus a trailing newline to /output/entry.txt.
Standard library only; fully deterministic.
"""

import os

NOTE = (
    "Morning, love. Toothpaste's on your chin, coffee's on, "
    "and yes \u2014 you still look like my favorite decision."
)
EXPECTED_LENGTH = 106
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def validate(note):
    """Check the entry gate: one line, 1-140 chars, exact length, final period."""
    if not isinstance(note, str):
        raise TypeError("note must be a string")
    if "\n" in note or "\r" in note:
        raise ValueError("note must be a single line")
    if not 1 <= len(note) <= 140:
        raise ValueError("note must be 1-140 characters")
    if len(note) != EXPECTED_LENGTH:
        raise ValueError(f"note must be exactly {EXPECTED_LENGTH} characters")
    if not note.endswith("."):
        raise ValueError("note must end with a period")
    if note != note.strip():
        raise ValueError("note must not have leading or trailing whitespace")
    # The gate reads entry.txt as UTF-8; fail here rather than at write time
    # if the note ever contains a character that cannot be encoded.
    note.encode("utf-8")
    return note


def write_note(path=DEFAULT_OUTPUT_PATH):
    """Validate NOTE and write it with a trailing newline to ``path``."""
    validate(NOTE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(NOTE + "\n")
    return path


def main():
    write_note()


if __name__ == "__main__":
    main()
