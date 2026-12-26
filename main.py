#!/usr/bin/env python3
"""make.fun entry: Tall, Tender, Golden: Pancakes in One Line.

Writes a single cookable sentence for perfect pancakes.
"""

import sys
from pathlib import Path

ENTRY = (
    "Whisk 130 g flour, 3 g baking powder, 1 g soda, 2 yolks, 220 ml milk, 15 ml "
    "lemon (flour:milk 1:1.7), fold in 2 whipped whites, rest 20 min, medium-low "
    "pan, 3 min a side, flip once bubbles ring it."
)


def main() -> int:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
