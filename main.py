"""SOL Tomorrow entry for make.fun.

One-sentence SOL/USD close call for Dec 11: headline level $63.40,
catalyst is BTC reclaiming $49,000 and dragging SOL through its 24h
high $63.12; invalidation is a daily close below $58.90 (24h low).
Prices re-checked on CoinGecko 2026-12-10 ~07:09 UTC (SOL $60.92,
24h $59.94-$63.16; BTC $48,802): the morning call still stands.
"""

import os
from pathlib import Path

LINE = "SOL closes Dec 11 at $63.40 as BTC's reclaim of $49,000 drags it through the $63.12 high; dead if SOL closes below $58.90."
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
