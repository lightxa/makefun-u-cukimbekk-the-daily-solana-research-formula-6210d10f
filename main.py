"""Daily Solana research formula, variant 2: three time blocks.

Unlike the single 07:00 UTC loop of variant 1, this formula runs in
three blocks (00:00 scan, 12:00 check, 21:00 close) over a different
source set, scores tokens 0-10 with explicit weights, routes alerts
through tiered Discord channels with quiet hours, and fails safe with
exponential backoff plus a circuit breaker. Pure stdlib, deterministic,
no network: it only assembles the fixed formula text and writes it to
/output/entry.txt for the house scorer.
"""

from pathlib import Path


# --- pieces of the formula, in the order they are read aloud -----------
# Each piece is one block of the day; joining them in order rebuilds
# the whole formula exactly, with no extra spaces added or removed.

OPENING = "DAILY SOL FORMULA, 3 BLOCKS: 00:00 UTC scan, 12:00 UTC check, 21:00 UTC close. "

READ = (
    "1) READ Jupiter prices, Solscan holders, Pump.fun trending, "
    "Dune whales, Tensor floor, Santiment social. "
)

SCORE = (
    "2) SCORE 0-10: momentum 40%, liquidity 30%, social 20%, dev 10%. "
)

ACT = (
    "3) ACT if score>=7.5, 1h vol 3x 30d median, liquidity>=$500k, "
    "top-10 holders <35%; else watchlist. "
)

ALERT = (
    "4) ALERT Discord tiers INFO/WATCH/ACT, dedupe token+trigger 12h, "
    "quiet 02:00-06:00 UTC batched to 07:00 digest. "
)

FAILSAFE = (
    "5) FAIL SAFE: Jupiter 429 backoff 30/60/120s, break after 3 fails, "
    "stale cache never buys, log to SQLite, LLM cap 200/day."
)


def assemble_formula():
    """Join the labelled pieces into the single formula text."""
    pieces = [OPENING, READ, SCORE, ACT, ALERT, FAILSAFE]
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
