"""BTC Tomorrow: The Sharpest One-Line Call entry for make.fun."""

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
