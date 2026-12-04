#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes next week's one-line horoscope for a crypto wallet to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = ("Next week, Mercury retrogrades straight into your portfolio: "
        "expect one glorious green candle, then three days of staring at it.")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
