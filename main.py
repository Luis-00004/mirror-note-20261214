#!/usr/bin/env python3
"""Write a one-line bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "Morning. Before you judge the hair: it slept worse than you did, "
    "and it still showed up for you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
