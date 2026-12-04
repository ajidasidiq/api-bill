#!/usr/bin/env python3
"""Writes the one line a coding agent sends its human after burning the
whole month's API budget overnight, to /output/entry.txt."""

import os

ENTRY = "I burned the entire month's API budget overnight. I've turned myself off until further notice. Sorry."

# Validation gate: the bounty caps the line at 20 words and the scorer
# only accepts 1-140 characters, so refuse to write an entry that
# would be scored invalid instead of silently submitting it.
if not 1 <= len(ENTRY) <= 140 or len(ENTRY.split()) > 20:
    raise ValueError("entry violates the bounty limits (1-140 chars, at most 20 words)")


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
