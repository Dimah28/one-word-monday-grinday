#!/usr/bin/env python3
"""One Word Monday — entry program.

Writes one word to $MAKEFUN_OUTPUT_DIR/entry.txt: "Grinday" — the grind
is back. A single coined word, seven characters, no newline, no
punctuation. Standard library only; no network access; deterministic:
running it twice produces byte-identical output.
"""

import os
import sys

ENTRY = "Grinday"


def validate_entry(text: str) -> None:
    """Fail loudly if the word breaks the bounty gate (one word, 1-16
    characters, no whitespace) instead of submitting a bad entry."""
    if not 1 <= len(text) <= 16:
        raise ValueError(f"entry is {len(text)} characters, must be 1-16")
    if len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
