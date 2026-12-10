"""Your Mom's Most Repeated Line entry for make.fun."""

import os
from pathlib import Path

LINE = "Have you eaten? Did you wear a jacket? We're fine, don't send money home. So — when are you coming back?"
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
