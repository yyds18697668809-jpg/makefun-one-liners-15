"""Your Session Has Expired entry for make.fun.

Rewrites the expired-session notice as one painful line: 40 minutes
of form-filling, a reassuring 'we saved your progress', and the punch
lands on the final words — all zero percent of it.
"""

import os
from pathlib import Path

LINE = "Your session has expired. Log in again to continue the form you spent 40 minutes filling in. Don't worry — we saved your progress. All zero percent of it."
LIMIT = 199


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE, encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
