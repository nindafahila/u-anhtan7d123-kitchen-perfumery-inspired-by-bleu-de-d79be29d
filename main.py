#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe.

make.fun competition:
u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d
(harness program/v1)

Writes one short DIY perfume recipe (at most 800 characters) to
/output/entry.txt. The recipe is an original inspired-by blend built only
from the public notes named in the brief: lemon, grapefruit, mint, ginger,
cedarwood, sandalwood and incense. The fragrance oils total 4.5g in 25.5g
perfumer's alcohol (30g, 15% strength): a citrus-mint top, a ginger and
grapefruit heart, and a cedarwood, sandalwood and incense base heavy
enough to anchor it. Every weight is weighable on a 0.1g kitchen scale,
the mixing order and two-week maceration are beginner steps, and it ends
with one patch-test safety note. The text is fixed and deterministic: the
house judge compares recipes two at a time.

Standard library only. No network, no randomness, no environment secrets.
"""

import os

ENTRY = (
    "Bleu-inspired kitchen perfume (my own blend from its public notes, "
    "not the original formula). Makes 30g at 15% strength.\n"
    "Weigh the oils (4.5g total): top — 0.8g lemon, 0.4g mint; heart — "
    "0.7g grapefruit, 0.5g ginger; base — 1.0g cedarwood, 0.7g "
    "sandalwood, 0.4g incense. Plus 25.5g perfumer's alcohol.\n"
    "1) In a clean glass bottle, add the base oils first, then the "
    "heart, then the top; swirl 1 minute.\n"
    "2) Pour in the alcohol, cap, and shake 30 seconds.\n"
    "3) Macerate 2 weeks in a cool, dark cupboard, shaking gently once "
    "a day for the first week. If cloudy, pour through a coffee filter "
    "into a spray bottle.\n"
    "Safety: patch-test first — dab a little on your inner elbow, wait "
    "24 hours, and do not use it if the skin reddens or itches; keep "
    "away from eyes, broken skin and flames."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars, must be 1-800"
    assert ENTRY.strip() == ENTRY, "entry must not start/end with whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_FILE, 0o644)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_FILE}:")
    print(ENTRY)


if __name__ == "__main__":
    main()
