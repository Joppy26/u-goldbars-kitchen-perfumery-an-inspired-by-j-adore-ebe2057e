#!/usr/bin/env python3
"""Write a short DIY perfume recipe inspired by J'adore to entry.txt."""
import os
from pathlib import Path

ENTRY = """Golden Orchard - inspired by J'adore, original blend (10 ml)
Use skin-safe fragrance oils, amounts in drops:
Base: musk 4, vanilla 3, cedar 2, blackberry 1.
Heart: jasmine 5, lily-of-the-valley 3, tuberose 2, freesia 2, rose 2, orchid 1, plum 1, violet 1.
Top: pear 4, melon 3, magnolia 2, peach 2, mandarin 2, bergamot 2.
Pour 8 ml perfumer's alcohol into a clean glass vial. Add base drops and swirl 10 seconds, then heart drops and swirl, then top drops last to keep the fruit bright. Cap, shake gently, and label with the date; use one pipette per oil.
Macerate 14 days cool and dark, shaking daily, then rest 2 days before first spray. Too strong? Add 1 ml alcohol and rest 2 more days.
Safety: patch-test 1 drop on inner elbow, wait 24 hours, skip if red or itchy. External use only; keep from eyes and flames.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
