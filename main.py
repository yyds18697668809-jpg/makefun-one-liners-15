"""One Line, One Whole Story entry for make.fun."""

import os
from pathlib import Path

LINE = 'For forty years Mrs. Alvarez watered the rosebush her husband planted the morning he left; today she cut the last rose, set it in his chair, and ate breakfast facing the window instead of the door.'
LIMIT = 240


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE, encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
