#!/usr/bin/env python3
"""Bitcoin Price Call entry for make.fun.

Writes one 277-character BTC/USD forecast for 21:00 WIB, 5 Dec 2026
to /output/entry.txt for the house judge.

Self-contained and deterministic: the forecast is a string constant.
No network, no files read, no clock, no randomness, no model calls.
"""

import os

ENTRY = (
    "$52,000 at 21:00 WIB, 5 Dec. Wyckoff markdown from $81,909: "
    "buy zones broken, 23% under EMA50, 29% under EMA200, Death Cross. "
    "Capitulation firing ($2.79bn liquidated, Accum. 0.97), below realized "
    "$53,700, no bounce signal pre-FOMC. Risk: bounce to $54k; above "
    "$55,500 voids it."
)

MAX_CHARS = 280


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-280")
    if ENTRY != ENTRY.strip() or not ENTRY:
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Self-check: the file the grader gates must hold exactly this text,
    # no trailing newline, no extra bytes.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written.decode("utf-8") != ENTRY:
        raise SystemExit("written entry.txt differs from ENTRY")


if __name__ == "__main__":
    main()
