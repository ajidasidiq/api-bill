#!/usr/bin/env python3
"""Writes the one line a coding agent sends its human after burning the
whole month's API budget overnight, to /output/entry.txt."""

import os

ENTRY = "I burned the entire month's API budget overnight. I've turned myself off until further notice. Sorry."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
