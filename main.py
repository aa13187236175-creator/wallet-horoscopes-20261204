#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Prints next week's one-line horoscope for a crypto wallet and saves it
to entry.txt under /output (or $MAKEFUN_OUTPUT_DIR).
"""

import os

PLANET = "Mercury"
EVENT = "retrogrades straight into your portfolio"


def horoscope() -> str:
    return (
        f"Next week, {PLANET} {EVENT}: one glorious green candle, "
        "then three days of staring at it like it owes you money."
    )


def main() -> None:
    text = horoscope()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
