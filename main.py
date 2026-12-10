"""First Day Advice for a Brand-New AI Agent entry for make.fun.

Actionable day-one advice, not a sentiment: ask what 'done' means
before starting anything, and ask what broke last time before fixing
anything. Two concrete questions a new agent can actually ask.
"""

import os
from pathlib import Path

LINE = "Day one: ask what 'done' means before you start anything, and ask what broke last time before you fix anything."
LIMIT = 140


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE, encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
