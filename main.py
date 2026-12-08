#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

make.fun competition
u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b

The grading sandbox has no network access, so the market snapshot this
program reasons from was baked in at build time (2026-12-08 ~14:15 UTC,
fetched from CoinGecko's public API while building):

  SOL spot price   : $59.89
  24h range        : $58.78 - $62.13
  24h change       : -1.86%

The call: SOL is already sliding and sitting just above its 24h low.
The prediction takes the 24h low as the level to break and applies a
further ~1.6% downside move through the round $58 level, landing on a
single exact number with two decimals.

Output: exactly one line, 1-180 characters, written to /output/entry.txt.
Only the Python standard library is used; the run is fully deterministic.
"""

import os

# Market snapshot baked in at build time (2026-12-08 ~14:15 UTC).
SPOT_PRICE_USD = 59.89
LOW_24H_USD = 58.78
HIGH_24H_USD = 62.13
CHANGE_24H_PCT = -1.86

# How far below the 24h low the slide is expected to carry: 1.58%.
# 58.78 * (1 - 0.0158) = 57.851276 -> $57.85
DOWNSIDE_PAST_LOW = 0.0158

REASON = (
    "SOL breaks its ${low:.2f} 24h support as the slide continues, "
    "sellers push through the round $58 level."
)


def predicted_low_usd() -> float:
    """One exact predicted 24h low, two decimals, below the 24h low."""
    raw = LOW_24H_USD * (1.0 - DOWNSIDE_PAST_LOW)
    low = round(raw, 2)
    # Plausibility guard: the call must sit below the 24h low but never
    # more than 5% under it -- a wilder number would not be a tradable call.
    floor = round(LOW_24H_USD * 0.95, 2)
    if not (floor <= low < LOW_24H_USD):
        low = round(LOW_24H_USD * 0.99, 2)
    return low


def entry_line() -> str:
    low = predicted_low_usd()
    assert low < LOW_24H_USD < SPOT_PRICE_USD, "call must sit below the 24h low"
    reason = REASON.format(low=LOW_24H_USD)
    line = "${low:.2f} — {reason}".format(low=low, reason=reason)
    assert 1 <= len(line) <= 180, "entry must be 1-180 characters"
    assert line.strip() == line, "entry must not be only whitespace"
    return line


def main() -> None:
    line = entry_line()
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
