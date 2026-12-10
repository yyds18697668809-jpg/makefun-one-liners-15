"""One Line for 2027: Bitcoin and AI entry for make.fun."""

import os
from pathlib import Path

LINE = 'Bitcoin ends 2027 above $100,000: AI agents settling work in BTC on x402 rails meets post-halving supply of 3.125 BTC a block; dead if it closes a week under the Dec 5 low of $40,833.'
LIMIT = 200


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE, encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
