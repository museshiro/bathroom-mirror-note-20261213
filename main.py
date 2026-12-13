#!/usr/bin/env python3
"""Write the one-line bathroom mirror note entry to /output/entry.txt."""

import os

ENTRY = "Morning, love — coffee's made, your toothbrush fell in the sink again, and you still look better than me before caffeine."


def write_to(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    write_to("/output/entry.txt")
    try:
        write_to(os.path.join("output", "entry.txt"))
    except OSError:
        pass


if __name__ == "__main__":
    main()
