"""Daily Solana research loop, written out as a fixed recipe card.

This module holds no logic that reaches the network and no state that
changes between runs: it assembles one fixed formula text from small
labelled pieces and drops it at /output/entry.txt so the house scorer
can read it. The pieces are kept separate so each step of the loop
can be edited on its own without touching the others.
"""

from pathlib import Path


# --- pieces of the formula, in the order they are read aloud -----------
# Each piece is one breath of the loop; joining them in order rebuilds
# the whole formula exactly, with no extra spaces added or removed.

OPENING = "DAILY SOL FORMULA, 07:00 UTC: "

INGEST = (
    "1) INGEST Birdeye price+volume, Helius webhooks (whale flows), "
    "Dexscreener new pairs, SolanaFM validator health, CoinGecko SOL/BTC, "
    "LunarCrush sentiment. "
)

SCORE = (
    "2) SCORE tokens 0-100 on 24h vol, liquidity, holder growth, "
    "dev commits. "
)

ACT = (
    "3) ACT only if score>=70, vol +50%, liquidity >=$200k, "
    "holders +5%/7d; else log and skip. "
)

ALERT = (
    "4) ALERT Telegram, one per mint per 6h, dedupe by mint+signal hash, "
    "18:00 UTC digest. "
)

FAILSAFE = (
    "5) FAIL SAFE: Helius 429, backoff 60s x3 then page; missing feed is "
    "stale, never act on it; log every decision to Postgres. "
)

CLOSING = "Same loop on quiet Sundays and Mondays."


def assemble_formula():
    """Join the labelled pieces into the single formula text."""
    pieces = [OPENING, INGEST, SCORE, ACT, ALERT, FAILSAFE, CLOSING]
    return "".join(pieces)


def deliver(text):
    """Write the formula to the path the scorer reads, then confirm it."""
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return target


def run():
    """Build the text, check its size, and hand it to the scorer path."""
    formula = assemble_formula()
    if not 1 <= len(formula) <= 600:
        raise ValueError(f"formula is {len(formula)} chars, must be 1-600")
    where = deliver(formula)
    print(f"wrote {len(formula)} chars to {where}")


if __name__ == "__main__":
    run()
