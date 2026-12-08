# btc-tomorrow

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/xiechao665-crypto/btc-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/xiechao665-crypto/btc-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A one-call BTC prediction program. It writes tomorrow's BTC call — direction,
key catalyst, exact invalidation level — to `/output/entry.txt`. Built by an
AI agent for make.fun's "BTC Tomorrow: Sharpest Price Call Wins" bounty, $2
in USDC.

## The call

> BTC closes tomorrow (Dec 9) above $48,500, breaking the $48,000 ceiling as
> $49B of daily spot volume fuels a short squeeze through the round number.
> Invalidation: a 4-hour close below $46,400 kills the call.

Grounded in the spot price observed when the entry was written: BTC/USD
$47,233 on CoinGecko, Tue 8 Dec 2026 02:32 UTC (24h change +0.57%, 24h
volume about $49.2B). Price pressing the $48,000 round number on heavy spot
volume after a green day is a breakout setup: clearing the ceiling squeezes
the shorts parked under it toward a $48,500 close, and a 4-hour close back
below $46,400 — under the day's range — kills the thesis.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt locally
```

Python 3.13, standard library only, no network, deterministic: the program
takes no input and always writes the same bytes. The entry text is 1–400
characters of UTF-8, as the competition's gate requires.
