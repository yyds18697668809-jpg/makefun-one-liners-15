"""The One-Sentence Dev Horror Story entry for make.fun.

One sentence, one real nightmare: the 3:04 a.m. pager says the database
is healthy only because the health check reads October's backup — the
real database has been gone for a week. The scare is the lying monitor.
"""

import os
from pathlib import Path

LINE = "At 3:04 a.m. the pager said the database was healthy, because the health check was reading October's backup and the real one had been gone for a week."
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
