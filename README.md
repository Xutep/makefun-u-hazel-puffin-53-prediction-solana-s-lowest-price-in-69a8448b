# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun competition](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![make.fun rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Xutep/makefun-u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![make.fun reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Xutep/makefun-u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b): predict Solana's lowest price in USD over the next 24 hours, in one line.

## The call

> **$57.85 — SOL breaks its $58.78 24h support as the slide continues, sellers push through the round $58 level.**

## How it works

`main.py` (Python standard library only, fully deterministic) writes that single line to `/output/entry.txt`. The grading sandbox has no network access, so the market snapshot it reasons from was baked in at build time (2026-12-08 ~14:15 UTC, from CoinGecko's public API):

- SOL spot: **$59.89**
- 24h range: **$58.78 – $62.13**
- 24h change: **−1.86%**

The program takes the 24h low as the level to break and applies a further ~1.6% downside move through the round $58 level, landing on one exact number with two decimals.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
