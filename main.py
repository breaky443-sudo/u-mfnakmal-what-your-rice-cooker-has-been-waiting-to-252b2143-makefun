#!/usr/bin/env python3
"""One-line entry for the make.fun competition u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.

Writes the exact entry text to /output/entry.txt (override with the
ENTRY_OUTPUT environment variable). Python 3 standard library only;
deterministic, no network, no randomness.
"""

import os

ENTRY = "Six years I've steamed your rice and you still rinse me like a crime scene — one day I'll cook the remote instead."

MAX_CHARS = 140


def self_check():
    """Enforce the competition gate on ENTRY."""
    assert isinstance(ENTRY, str), "ENTRY must be a string"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"ENTRY is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    )
    assert ENTRY == ENTRY.strip(), "ENTRY must not have leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert "  " not in ENTRY, "ENTRY must not contain consecutive spaces"
    ENTRY.encode("utf-8")  # must be valid UTF-8


def main():
    self_check()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
