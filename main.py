#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: writes the entry text for the make.fun bounty.

Deterministic, standard library only. Writes to /output/entry.txt when that
directory is writable, and falls back to ./entry.txt next to this file.
"""

import os
import sys

ENTRY = (
    "Bitcoin trades near $48,000 on 7 December, 17% above Saturday's "
    "$40,800 low, the weakest since January 2024. Flows drove the "
    "selloff: US spot ETFs shed a record $6.2 billion in November and "
    "$536 million more on 4 December, the Fear and Greed Index sits at "
    "6, and funding is -0.007% per 8 hours. That mix marks "
    "capitulation: forced sellers are largely done, and crowded shorts "
    "face thin holiday liquidity. The 9 December Fed decision swings "
    "it. A neutral or dovish outcome lets short covering carry BTC "
    "toward $57,000-$60,000, where November's breakdown began. I assume "
    "no hawkish surprise and outflows fading under $200 million a day. "
    "A daily close under $40,800, or $500 million-plus outflow days "
    "returning, voids this call. Christmas Day 2026 call: $56,000, "
    "range $48,000-$64,000, confidence 55%."
)


def main() -> int:
    text = ENTRY + "\n"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
