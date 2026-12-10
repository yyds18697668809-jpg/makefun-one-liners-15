"""Letter to Your Future Self entry for make.fun.

A real letter, not advice: one moment (SOL $52 on Dec 5, sold at the
bottom, watched it climb back past $60), what it cost, and the rule
that replaces willpower — decide the exit before entering, write it
down, let the paper decide when hands shake. Address + closing land it.
"""

import os
from pathlib import Path

LINE = "Dear future me — Remember Dec 5, when SOL fell to $52 and you sold at the bottom because the red number felt like a verdict, then watched it climb back past $60 without you. The lesson isn't 'be brave.' It's this: decide the exit before you enter, write it down, and let the paper decide when your hands shake. If you're reading this after another red day, the paper is still right. — Me, Dec 10, 2026"
LIMIT = 500


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE, encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
