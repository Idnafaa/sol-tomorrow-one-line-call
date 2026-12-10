#!/usr/bin/env python3
"""One-line SOL call for tomorrow, picked from five drafted candidates.

Market snapshot at build time (2026-12-10 ~07:30 WIB): SOL/USD $61.92
(Kraken last $61.91, Coinbase spot $61.935, CoinGecko $61.95, +3.5% in
24h). The 24h range ran $58.84-$66.00, so the day's spike to $66 was
sold back down to ~$62 -- a fade, not a breakout holding. Tomorrow is
Friday, when books thin out ahead of the weekend.

Each candidate is one sentence with an exact price, the day, and a
single catalyst naming who is forced to buy or sell. The scorer below
rewards that completeness, a concrete mechanism, and conviction (no
hedging), and penalises length past the 160-character gate.
"""

import os
import re

CANDIDATES = [
    "SOL closes Friday at $58.40: the $66 spike was sold into hard, and "
    "the leveraged longs who chased it get forced out into a thin "
    "pre-weekend book.",
    "Tomorrow SOL ends at $64.75 as shorts who faded the $66 spike cover "
    "into Friday, squeezing price back toward the highs they sold.",
    "SOL trades to $59.20 tomorrow: spot buyers vanished above $64, so "
    "perp longs are the exit liquidity and their stops cascade through $60.",
    "Tomorrow SOL prints $63.60: dip-buyers who missed the run defend "
    "the $60 round number, and market makers hedge by bidding spot.",
    "SOL settles tomorrow at $57.85 because the $66 wick trapped breakout "
    "buyers, and their capitulation plus Friday de-risking drags it "
    "toward the lows.",
]

DAY_WORDS = ("tomorrow", "friday")
MECHANISM_WORDS = (
    "forced", "leveraged", "stops", "cascade", "cover", "squeezing",
    "capitulation", "exit liquidity", "defend", "hedge", "sold into",
    "trapped", "de-risking", "thin",
)
HEDGE_WORDS = ("might", "could", "maybe", "perhaps", "possibly", "if ")


def score(line):
    """Rank a candidate the way the brief does: complete call first."""
    text = line.lower()
    points = 0
    if re.search(r"\$\d+\.\d{2}", line):
        points += 4  # exact price level, to the cent
    if any(day in text for day in DAY_WORDS):
        points += 3  # the day is named
    points += sum(2 for word in MECHANISM_WORDS if word in text)
    points -= sum(3 for word in HEDGE_WORDS if word in text)
    if len(line) > 160:
        points -= 100  # outside the gate, unusable
    points -= len(line) / 200  # mild preference for economy
    return points


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    chosen = ranked[0]
    assert 1 <= len(chosen) <= 160, len(chosen)
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(chosen + "\n")


if __name__ == "__main__":
    main()
