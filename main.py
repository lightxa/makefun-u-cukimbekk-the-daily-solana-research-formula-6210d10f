#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes one practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt (UTF-8, 1-600 chars).
Pure stdlib, deterministic, no network at runtime.
"""

import os

# The formula: ordered daily loop, named sources and tools, real
# thresholds, alert routing with dedupe, and fail-safe behaviour.
ENTRY = (
    "DAILY SOL FORMULA, 07:00 UTC: 1) INGEST Birdeye price+volume, "
    "Helius webhooks (whale flows), Dexscreener new pairs, "
    "SolanaFM validator health, CoinGecko SOL/BTC, LunarCrush sentiment. "
    "2) SCORE tokens 0-100 on 24h vol, liquidity, holder growth, "
    "dev commits. 3) ACT only if score>=70, vol +50%, liquidity "
    ">=$200k, holders +5%/7d; else log and skip. "
)
ENTRY += (
    "4) ALERT Telegram, one per mint per 6h, dedupe by mint+signal hash, "
    "18:00 UTC digest. 5) FAIL SAFE: Helius 429, backoff 60s x3 then page; "
    "missing feed is stale, never act on it; log every decision to "
    "Postgres. Same loop on quiet Sundays and Mondays."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
