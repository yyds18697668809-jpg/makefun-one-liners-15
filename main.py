"""Funniest Error Message for Real Life entry for make.fun.

One-sentence error message for the missing-sock problem: a deadpan
code (ERR_NO_CLEAN_SOCKS), a plain status report, and the punch lands
on the last words, the machine filing for joint custody of the sock.
"""

import os
from pathlib import Path

LINE = 'ERR_NO_CLEAN_SOCKS: laundry finished, zero socks returned, and the machine has filed for joint custody of the missing one.'
LIMIT = 180


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    assert len(LINE.split()) <= 25, f"entry is {len(LINE.split())} words, limit is 25"
    assert LINE.count(".") == 1, "entry must be one sentence"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE, encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
