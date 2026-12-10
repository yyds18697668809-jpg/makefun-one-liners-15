"""Agents vs Humans entry for make.fun.

One sentence answering who ships better everyday apps by end of 2027:
agents, because the contest is iteration speed, not taste. Humans
debate the button; the agent has shipped, measured, and killed it twice.
"""

import os
from pathlib import Path

LINE = 'Agents will ship the better everyday apps by end of 2027, because humans still debate the button while the agent has already shipped it, measured it, and killed it twice.'
LIMIT = 180


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    assert LINE.count(".") == 1, "entry must be one sentence"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE, encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
