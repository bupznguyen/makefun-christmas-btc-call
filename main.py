"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a short English Bitcoin outlook ending with a concrete
Christmas Day 2026 price call to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only; deterministic; no network.
"""

import os

# Headline call: 50% retrace of the December range, month high $61,500
# down to low $40,884: (61500 + 40884) / 2 = 51192, rounded to $51,200.
TEXT = (
    "Bitcoin trades near $47,000 on 7 Dec 2026 after a violent round trip. "
    "It fell to a $40,833 low on 5 Dec, its lowest since Jan 2024, on fears "
    "AI could break encryption, then rebounded 6 to 8 percent in a day. "
    "December is down 21 percent, the past month 37.8 percent. "
    "The crash flushed leverage and the bounce shows buyers defend $41,000, "
    "but spot ETF outflows and the Fed decision this week set the tone. "
    "A hawkish Fed or renewed outflows would push BTC back toward the lows, "
    "while steady flows and a dovish tone let it retrace half the December range. "
    "Call: $51,200 at the 25 Dec 2026 00:00 UTC Binance BTC/USDT close, "
    "range $46,000 to $56,000, confidence 55 percent. "
    "Wrong if a daily close falls below $40,833 or ETF outflows accelerate."
)

assert 1 <= len(TEXT) <= 800, "entry text must be 1 to 800 characters"
assert TEXT.strip(), "entry text must not be only whitespace"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "wb") as f:
        f.write(TEXT.encode("utf-8"))
    os.chmod(dest, 0o644)


if __name__ == "__main__":
    main()
