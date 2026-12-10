"""BTC Tomorrow entry for make.fun.

One-sentence BTC/USD close call for Dec 11: headline level $50,200,
catalyst is short covering into the $50,940 24h high after the Dec 5
capitulation low of $40,833; invalidation is a daily close below
$46,850 (24h low). Prices re-checked on CoinGecko 2026-12-10 ~07:09
UTC (BTC $48,802, 24h $47,984-$50,990): the morning call still stands.
"""

import os
from pathlib import Path

LINE = 'BTC closes Dec 11 at $50,200 as shorts cover into the $50,940 high after the Dec 5 capitulation low of $40,833; dead on a daily close below $46,850.'
LIMIT = 160


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE, encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
