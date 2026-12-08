# BTC Tomorrow: the sharpest price call wins.
#
# A small program for make.fun's "BTC Tomorrow: Sharpest Price Call Wins"
# bounty ($2 in USDC, 3 paid places). It writes one call to
# /output/entry.txt (or $MAKEFUN_OUTPUT_DIR outside the grader's
# container): two sentences naming tomorrow's expected BTC price move,
# the single key catalyst behind it, and an exact invalidation level
# where the call is dead.
#
# The call is fixed at build time from the spot price observed when the
# entry was written: BTC/USD $47,233 on CoinGecko, Tue 8 Dec 2026
# 02:32 UTC (24h change +0.57%, 24h volume about $49.2B). The grader's
# sandbox has no network, so the program carries the observation with it
# and composes the call from its parts; it takes no input and always
# writes the same bytes.
#
# Thesis: price is pressing the $48,000 round number on heavy spot
# volume after a green day. A break of that ceiling squeezes the shorts
# parked under it and carries BTC to a $48,500 close tomorrow. A 4-hour
# close back below $46,400 -- under today's range -- kills the breakout
# and the call.

import os

SPOT = 47233          # BTC/USD observed on CoinGecko, 2026-12-08 02:32 UTC
TARGET = 48500        # tomorrow's close the call commits to
CEILING = 48000       # the round number price is pressing
INVALIDATION = 46400  # a 4-hour close below this kills the call
VOLUME_B = 49         # 24h spot volume, billions of USD, rounded


def build_call() -> str:
    """Compose the two-sentence call from its committed parts."""
    first = (
        f"BTC closes tomorrow (Dec 9) above ${TARGET:,}, breaking the "
        f"${CEILING:,} ceiling as ${VOLUME_B}B of daily spot volume fuels "
        f"a short squeeze through the round number."
    )
    second = (
        f"Invalidation: a 4-hour close below ${INVALIDATION:,} kills "
        f"the call."
    )
    return f"{first} {second}"


def main() -> None:
    # The call must stay internally consistent: the invalidation below
    # the observed spot, the spot below the ceiling it is pressing, and
    # the ceiling below the target close. A constant edited out of order
    # would compose a call that contradicts itself, so check the order
    # before anything is written.
    assert INVALIDATION < SPOT < CEILING < TARGET, "call levels out of order"
    text = build_call()
    # The gate: UTF-8 text of 1 to 400 characters, not only white space.
    assert 1 <= len(text) <= 400 and text.strip(), "entry text out of gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
