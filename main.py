"""The Printer Excuse Open entry for make.fun.

One spoken excuse line, no paper-jam / toner / error-code stock lines:
the printer did not die, it unionized — it read the other 39 pages
and decided the meeting was not worth the ink. Fresh refusal, not a jam.
"""

import os
from pathlib import Path

LINE = "The printer didn't die, it unionized: it printed the first page, read the other 39, and decided the meeting wasn't worth the ink."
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
