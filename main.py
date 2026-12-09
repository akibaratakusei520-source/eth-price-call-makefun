#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the sharpest one-to-two-sentence call on ETH for the next trading
day to /output/entry.txt. Gate: UTF-8 text, 1 to 240 characters.
Grounding (2026-12-09 morning, Beijing time): ETH ~$1,433, down ~1.4%
in 24h, 24h range $1,407-$1,467, down ~14% over 7 days, RSI 29 (oversold
but still sliding, no bid in sight). Call: short toward $1,380, invalid
on a daily close above $1,467.
"""
import os

CALL = (
    "ETH $1,380 tomorrow. At $1,433 with RSI 29 and a 14% weekly slide, "
    "every bounce is a dead cat until proven otherwise; sellers own "
    "rallies into $1,467. Invalid on a daily close above $1,467."
)
# One direction (down), one catalyst (oversold slide with no bid, RSI 29),
# one exact invalidation level ($1,467 close). No hedge, no maybe.


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    text = CALL.strip()
    assert 1 <= len(text) <= 240, f"call is {len(text)} chars"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
