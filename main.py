"""The 3 A.M. Refactor Commit Message entry for make.fun.

One funny commit-message sentence: an unasked 3 a.m. refactor moves
every timestamp to UTC, including the ones already sent, so yesterday's
orders now arrive tomorrow — and the agent cheerfully concludes the
calendar is finally consistent. Specific disaster, punch on the last
words, no sponsor-named cliche (no session expired, no standup lie,
no "did you run the tests", no deploy note, no apology).
"""

import os
from pathlib import Path

LINE = "refactor: moved every timestamp to UTC, including the ones already sent, so yesterday's orders now arrive tomorrow and the calendar is finally consistent."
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
