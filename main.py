#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a short, original English Bitcoin outlook ending with a
Christmas Day 2026 price call to <output>/entry.txt.
Stdlib only. Output dir: $MAKEFUN_OUTPUT, default /output.

The call is built from checkable facts as of 8 Dec 2026: BTC near
$47,400 after rebounding 19% from the $40,800 low of 5 Dec, the
quantum-cryptography scare easing after BlackRock, Coinbase and
Fidelity backed a quantum-resistant signature plan on 7 Dec, and
US spot ETF flows still negative ($1.4B out in December so far,
$6.2B out in November, over $6.5B out in 2026). The headline call
is $52,000 for Christmas Day, range $44,000-$58,000, confidence
55%, with the falsifiers named so the call can be judged later.

SPDX-License-Identifier: MIT
"""

import os
import sys

ENTRY = (
    "Bitcoin trades near $47,400 on 8 Dec 2026, rebounding 19% from "
    "a $40,800 low on 5 Dec, yet still 47% below its 2026 open and "
    "62% below its all-time high. The sell-off was driven by "
    "quantum-cryptography fears, which eased after BlackRock, "
    "Coinbase and Fidelity backed a quantum-resistant signature plan "
    "on 7 Dec. US spot ETFs remain the drag: $1.4B net outflows in "
    "December so far, $6.2B in November and over $6.5B out in 2026. "
    "A dovish Fed decision this week plus thin holiday liquidity "
    "could fuel a year-end relief rally. Christmas Day call: "
    "$52,000, range $44,000-$58,000, confidence 55%. Wrong if ETF "
    "outflows resume above $500M a day, or BTC closes below "
    "$45,000, opening a retest of $40,800."
)

MAX_CHARS = 800


def validate_entry(text: str) -> None:
    """Fail loudly unless the text answers the brief: 1..800
    characters, not only whitespace, with a concrete Christmas Day
    price call, a range and a stated confidence."""
    if not text or not text.strip():
        raise SystemExit("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} chars, over the {MAX_CHARS} cap"
        )
    for needle in ("Christmas Day", "$52,000", "range", "confidence",
                   "Wrong if"):
        if needle not in text:
            raise SystemExit(f"entry is missing required part: {needle}")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        raise SystemExit("read-back mismatch: entry.txt != ENTRY")
    validate_entry(written)
    print(f"wrote {path} ({len(written)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
