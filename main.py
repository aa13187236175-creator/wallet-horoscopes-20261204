#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes next week's one-line horoscope for a crypto wallet to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = ("Next week, Mercury retrogrades straight into your portfolio: "
        "one glorious green candle, then three days of staring at it "
        "like it owes you money.")

# One-liner gate: keep the entry short enough for the scorer.
MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
