"""One Line: The Moon's Review of Earth entry for make.fun.

First-person Moon, deadpan: it pulls Earth's tides twice a day and has
done so for four billion years; its thanks is twelve footprints, one
flag, and poems about its face. Three concrete items in parallel, the
punch is the last clause — humans repaid it with romanticisation.
"""

import os
from pathlib import Path

LINE = 'I pull your tides twice a day, have done for four billion years, and my thanks is twelve footprints, one flag, and poems about my face.'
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
