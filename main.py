import os

# Daily Solana research formula: one compact operating rule for a
# 06:00 UTC research run — sources, scoring, alerting, and safety rails.
TEXT = (
    "06:00 UTC: Pyth SOL/USD, Jupiter quotes, Birdeye top-50 liq/vol, "
    "Helius >$100k transfers + mint/freeze, Coinglass funding/OI, "
    "DefiLlama TVL \u2192 Postgres. Score tokens: 7d-median z on volume, "
    "price, OI; alert only when \u22652 families agree, |z|>2.5 \u2014 a lone "
    "family logs a disagreement digest, never an alert. P1 (\u22653 families "
    "or authority change) \u2192 PagerDuty, repage 15m; P2 \u2192 Telegram; "
    "dedupe (token, family, direction) 8h, max 6/day. Canary: each run "
    "injects a fake stale signal; if it fires, halt and page. 6rps, 429 "
    "backoff x3, Helius\u2192Triton; stale >2m = family BLIND; hit-rate "
    "<40%/wk kills the rule."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
