#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

The contest asks for one line, at most 20 words: next week's
horoscope for a crypto wallet. The entry is at most 140 characters
on one line; the assert below enforces that before any file is
written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 98 characters, 20 words — next week's horoscope for a crypto wallet.
ENTRY = "Next week, a coin you forgot will pump, and the one you bought at the top will teach you patience."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
