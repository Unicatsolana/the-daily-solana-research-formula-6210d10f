"""The Daily Solana Research Formula.

Writes one practical AI workflow formula for automating daily Solana
market research and alerting to entry.txt: ordered steps, named data
sources/models/tools, the daily loop, alerting design, and real-world
handling (rate limits, cost, missing data, retries, fail safe/loud).

Output: $OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only. No network, no subprocess, no absolute paths.
Deterministic: the entry is a fixed string.
"""

import os

ENTRY = (
    "SOL DAILY 06:00 UTC cron (n8n) + hourly ticks: 1) Helius RPC pulls SOL "
    "price, whale tx, mints; Jupiter quotes slippage; Birdeye vol/FDV/holders; "
    "Dexscreener pair liq/locks; LunarCrush sentiment z. 2) Score = .4*volZ + "
    ".3*holderZ + .3*sentimentZ; alert only if score>2.5 AND 2+ sources agree. "
    "3) GPT-4o writes 3-line brief (price, liq, links) -> Telegram #sol-desk; "
    "SOL +/-5%/1h or whale >$500k = URGENT. 4) Dedupe 6h, cap 10/day, mute "
    "after 3 false positives, digest 20:00 UTC. 5) Ops: 5m cache, 429 backoff "
    "60s x3, backup RPC, stale flags, $4/day cap, PagerDuty if 2 feeds down; "
    "Sunday 06:00-only."
)

# Gate from RULES.txt: entry.txt must be UTF-8 text of 1 to 600
# characters, not only whitespace.
assert 1 <= len(ENTRY) <= 600, "entry outside the 1-600 character gate"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
