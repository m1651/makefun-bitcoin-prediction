#!/usr/bin/env python3
"""Bitcoin price forecast for the close of the day after entries close.

Writes one short forecast (1-280 characters, UTF-8) to /output/entry.txt.

The sandbox has no network, so the call is baked in from the market
snapshot at build time (3 Dec 2026): Bitcoin crashed ~11% to about
$52,000 after the NSA/Cloudflare post-quantum cryptography warning
broke $60,000 support, its lowest since August 2024, with the $50,000-
$52,000 zone holding intraday. The target date is derived from the
competition deadline (entries close 5 Dec 2026, 14:20 UTC), so the
forecast is for the close of 6 Dec 2026.
"""

import os
from datetime import date, timedelta
from pathlib import Path

# Entries close 2026-12-05 14:20 UTC; the forecast is for the close of
# the day after entries close.
ENTRIES_CLOSE = date(2026, 12, 5)
TARGET_CLOSE = ENTRIES_CLOSE + timedelta(days=1)  # 2026-12-06

# The call, grounded in the 3 Dec 2026 tape:
#   * BTC ~$53k at build time, after an 11% one-day fall to $52,000.
#   * Trigger: NSA/Cloudflare post-quantum warning; $60,000 support broke.
#   * $50,000-$52,000 held twice intraday -> fear overshoot, not a break.
#   * A bounce toward $58,000 meets old support turned resistance and
#     stalls, so the close lands about halfway back: $56,000.
#   * Falsifier: a daily close below $50,000 opens $46,000.
PRICE_USD = 56_000
BOUNCE_CAP_USD = 58_000
SUPPORT_LOW_USD = 50_000
BREAK_TARGET_USD = 46_000

FORECAST_TEMPLATE = (
    "${price:,} at the {target} close. "
    "Bitcoin fell 11% on Dec 3 to $52,000 after the post-quantum warning "
    "broke $60,000 support \u2014 a fear overshoot: "
    "$50,000\u2013$52,000 held intraday. "
    "The bounce stalls at ${cap:,}, ex-support as resistance. "
    "Wrong on a close below ${floor:,}; then ${break_target:,}."
)


def build_forecast() -> str:
    """Render the forecast text for the target close."""
    return FORECAST_TEMPLATE.format(
        price=PRICE_USD,
        target=TARGET_CLOSE.strftime("%b %-d"),
        cap=BOUNCE_CAP_USD,
        floor=SUPPORT_LOW_USD,
        break_target=BREAK_TARGET_USD,
    )


def main() -> None:
    text = build_forecast()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"forecast is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise SystemExit("forecast is blank")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
