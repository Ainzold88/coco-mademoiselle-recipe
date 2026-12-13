"""Entry for The Coco Mademoiselle Copycat Perfume Recipe Contest.

Writes one short DIY perfume recipe, in the spirit of Coco Mademoiselle,
to /output/entry.txt. The recipe is an original inspired-by blend built from
the fragrance's public notes, simple enough for a beginner to mix at home.
"""

import os

ENTRY = (
    "Coco Mademoiselle at home (30 ml, 20% parfum): top — Sicilian orange 12 drops, "
    "bergamot 10 drops, mandarin 6 drops; heart — jasmine absolute 14 drops, May rose "
    "8 drops, lychee accord 6 drops; base — patchouli 10 drops, vetiver 8 drops, "
    "vanilla bourbon 10 drops, white musk 12 drops, benzoin 4 drops. Mix into 24 ml "
    "perfumer's alcohol, macerate 4 weeks in a cool dark place, shake daily, "
    "chill-filter, rest 48 hours. Spray on pulse points; bright citrus first, then "
    "the jasmine-rose heart, drying down to the patchouli-vanilla warmth that makes "
    "the original last all day. Store away from light; gets smoother after 2 months."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
