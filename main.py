"""Sauvage at Home: One DIY Recipe entry for make.fun.

An original inspired-by Dior Sauvage formula, 30 ml EDP at 15%:
concentrate 90 drops = 4.5 ml (bergamot 22, lavender 16, Sichuan
pepper 6, star anise 4, ambroxan 10% dilution 24, vanilla absolute
10% dilution 18), macerate 14 days at 18-22 C, dilute with 25.5 ml
perfumer's alcohol, rest 48 h. Safety: patch test, flammable alcohol,
ventilation, bergamot phototoxicity, cool dark storage. Includes a
10% EDT variant and two failure plans (day-7 blotter test, extend to
21 days; halve the pepper next batch if it dominates).
"""

import os
from pathlib import Path

LINE = "Sauvage-inspired 30 ml EDP, 15% (inspired-by, not the commercial formula). Concentrate, 90 drops = 4.5 ml (20 drops = 1 ml): bergamot EO 22 drops, lavender EO 16, Sichuan pepper EO 6, star anise EO 4, ambroxan 10% dilution 24, vanilla absolute 10% dilution 18. Mix in amber glass, swirl 30 s. Macerate 14 days at 18-22 C, cool and dark, shake daily; test on a blotter at day 7, extend to 21 days if the pepper still shouts. Add 25.5 ml perfumer's alcohol (95%), rest 48 h, filter if cloudy. Safety: patch-test diluted oil on inner forearm, wait 24 h; alcohol is flammable, no flames, ventilate; bergamot is phototoxic, no sun on sprayed skin; store cool, dark, labelled. Lighter EDT: 3.0 ml concentrate + 27 ml alcohol = 10%. If too sharp, rest 7 more days; if pepper dominates, halve it next batch."
LIMIT = 1000


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE, encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
