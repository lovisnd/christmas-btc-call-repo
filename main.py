#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: writes the entry text to /output/entry.txt.

Deterministic, no network, no secrets: the analysis is baked into this
file as a constant, so every run produces the same byte-identical output.
The gate requires UTF-8 text of 1 to 800 characters.
"""

import os
import sys

ENTRY = (
    "Bitcoin trades near $47,200 on 7 December 2026, down 46% in 2026 and "
    "62% from its $124,720 high of 6 October 2025. December's washout - "
    "$59,600 on 1 December to $40,864 on 5 December - came from spot-ETF "
    "outflows, $1.79bn of liquidations and a 2 December warning on quantum "
    "encryption. The 16% bounce is short-covering, not a trend change: BTC "
    "still sits below its $52,900 realised price, holders' average cost, "
    "first since January 2023.\n\n"
    "Christmas Day turns on three: the Fed's 9 December decision, whether "
    "ETF outflows stop, and whether quantum stays a slow-burn risk rather "
    "than a fresh shock.\n\n"
    "Call: $52,000 on Christmas Day 2026, range $46,000-$58,000, "
    "confidence 55%. Wrong if the Fed stays hawkish and BTC closes a week "
    "below $43,000, or ETF outflows hit a tenth straight week."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    if not 1 <= len(text) <= 800:
        print(f"entry is {len(text)} chars, outside the 1-800 gate", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
