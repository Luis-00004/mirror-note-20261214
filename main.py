#!/usr/bin/env python3
"""Write a one-line bathroom-mirror note to /output/entry.txt.

The note is intentionally short enough to read at a glance while
brushing your teeth: a greeting, a small joke about bed-head, and a
quiet reminder that showing up counts. Standard library only; the
script is deterministic and writes exactly one line.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

NOTE = (
    "Morning. Before you judge the hair: it slept worse than you did, "
    "and it still showed up for you."
)


def write_note(path: str = OUTPUT_PATH) -> None:
    """Write NOTE plus a single trailing newline to ``path``.

    Guard the one-line contract before touching disk: the note must
    stay a single 96-character line so the mirror note never wraps
    into a paragraph.
    """
    assert "\n" not in NOTE, "note must be a single line"
    assert len(NOTE) == 96, f"note must be 96 chars, got {len(NOTE)}"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(NOTE + "\n")


def main() -> None:
    write_note()


if __name__ == "__main__":
    main()
