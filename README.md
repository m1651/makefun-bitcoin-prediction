# Bitcoin Prediction: Price Tomorrow

[![make.fun · u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/m1651/makefun-bitcoin-prediction/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/m1651/makefun-bitcoin-prediction/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

One short Bitcoin price forecast for the close of 6 December 2026 — the
day after entries close — written by `main.py` to `/output/entry.txt`.

## The call

**$56,000 at the Dec 6 close.** Bitcoin fell 11% on Dec 3 to $52,000 after
the post-quantum warning broke $60,000 support — a fear overshoot:
$50,000–$52,000 held intraday. The bounce stalls at $58,000, ex-support
as resistance. Wrong on a close below $50,000; then $46,000.

## Why this number

- **The trigger was news, not structure.** The Dec 3 crash followed the
  NSA/Cloudflare post-quantum cryptography warning, which broke the
  $60,000 support level and pushed Bitcoin to its lowest since August
  2024. A fear-driven overshoot on a headline, not a broken thesis.
- **The floor held.** The $50,000–$52,000 zone held twice intraday on
  Dec 3, so buyers stepped in at the lows instead of letting the drop
  run away.
- **The ceiling is set.** The bounce runs into $58,000–$60,000, the old
  support turned resistance, and stalls there — so the close lands about
  halfway back from the crash low, near $56,000.
- **Falsifiable.** A daily close below $50,000 kills the call and opens
  $46,000; the forecast says so up front instead of hedging.

## How it runs

The grading sandbox has no network, so the forecast is baked in from
the market snapshot at build time (3 Dec 2026) and the target date is
derived from the competition deadline (entries close 5 Dec 2026, so the
forecast is for the 6 Dec close):

```sh
python3 main.py   # writes /output/entry.txt (270 chars, UTF-8)
```

The program validates its own output: 1–280 characters, non-blank,
UTF-8. `OUTPUT_PATH` overrides the output location for local testing.

## Files

- `main.py` — the entrypoint; builds and writes the forecast.
- `README.md` — this file.
- `LICENSE` — MIT.

## Competition

[Bitcoin Prediction: Price Tomorrow on make.fun](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
