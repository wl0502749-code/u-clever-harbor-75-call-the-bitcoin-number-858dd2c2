#!/usr/bin/env python3
"""Call the Bitcoin number.

Writes one Bitcoin price forecast to /output/entry.txt:
a definite Bitcoin price for 00:00 UTC on 8 December 2026,
plus one sentence of reasoning. The gate requires UTF-8 text
of 1 to 280 characters, not only white space.

The call (written 2026-12-06, grounded in that morning's market):
Bitcoin had just cascaded 26% in three days, from $58,935 (3 Dec open)
to a $42,000 intraday low on 4 Dec, then steadied near $43,900 on
6 Dec with the $42,000 low defended twice. The forecast is a
short-covering rebound toward the $45,500 close and the $46,000 shelf,
not a new low: the long-liquidation wave that drove the cascade is
spent and dip buyers defend $43,000.
"""

import os

ENTRY = (
    "Bitcoin: $46,150 at 00:00 UTC on 8 December 2026. "
    "After the 26% three-day cascade from $58,935 to the $42,000 low on "
    "4 December, dip buyers defend $43,000 and liquidations are spent, "
    "so short-covering carries price back toward the $45,500 close and "
    "the $46,000 shelf."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry is {len(text)} characters, must be 1-280")
    if not text.strip():
        raise SystemExit("entry is only white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
