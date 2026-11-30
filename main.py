#!/usr/bin/env python3
"""One Word Monday — entry program.

Writes one word to $MAKEFUN_OUTPUT_DIR/entry.txt: "Grinday" — the grind
is back. A single coined word, seven characters, no newline, no
punctuation. Standard library only; no network access; deterministic:
running it twice produces byte-identical output.

Why "Grinday" against the judge brief: it is one word about a Monday
(the grind resumes); the feeling lands at once, no decoding needed —
the weekend is over and the workweek's grind is back; it is a fresh
coinage (grind + day), not the first obvious word; the pun carries the
wit; and it stands alone with nothing around it.
"""

import os
import sys

ENTRY = "Grinday"


def validate_entry(text: str) -> None:
    """Fail loudly if the word breaks the bounty gate (one word, 1-16
    characters, no whitespace) instead of submitting a bad entry."""
    if not 1 <= len(text) <= 16:
        raise ValueError(f"entry is {len(text)} characters, must be 1-16")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ch.isspace() for ch in text):
        raise ValueError("entry must not contain whitespace")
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
    # Read back and verify: what landed on disk must be exactly the entry.
    with open(path, "rb") as f:
        if f.read() != ENTRY.encode("utf-8"):
            raise RuntimeError("entry.txt does not match ENTRY")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
