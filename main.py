#!/usr/bin/env python3
"""Write a short DIY perfume recipe inspired by J'adore to entry.txt."""
import os
from pathlib import Path

ENTRY = """Golden Orchard - inspired by J'adore, original blend (10 ml bottle)
All amounts in drops of fragrance oil:
Base: musk 6, vanilla 4, cedar 3, blackberry 2.
Heart: jasmine 6, lily-of-the-valley 4, tuberose 3, freesia 3, rose 3, orchid 2, plum 2, violet 2.
Top: pear 5, melon 4, magnolia 3, peach 3, mandarin 3, bergamot 2.
Pour 7 ml perfumer's alcohol (or plain vodka) into a clean glass vial. Add base drops first and swirl, then heart drops and swirl, then top drops last so the bright fruit stays fresh. Cap, shake gently 10 seconds, and label with the date.
Macerate 14 days in a cool, dark cupboard, shaking once daily; the scent will soften and blend.
Safety: patch-test 1 drop on your inner elbow and wait 24 hours; do not use if itching or redness occurs. External use only.
Beginner tip: use one disposable pipette per oil to keep notes clean.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
