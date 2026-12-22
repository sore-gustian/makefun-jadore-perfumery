"""Golden Pear at Home: a 100 g inspired-by perfume from the public notes.

J'adore's shape is a bright pear-and-melon opening over a big white-flower
heart, jasmine first, settling into clean musk and vanilla. I kept all
eighteen named notes, weighted the ones the original is famous for, and
made every amount a whole gram so a kitchen scale can actually hit it.
Twenty-five grams of oils in seventy-five of alcohol reads as perfume,
not scented water, and the twenty-one-day cure is where it stops smelling
like separate ingredients and starts smelling like one thing.
"""

import os

RECIPE = """Golden Pear at Home, 100 g batch: 25 g oils + 75 g perfumer's alcohol (or 190-proof vodka).
Base first in a clean glass jar: musk 3 g, vanilla 2 g, cedarwood 1 g, blackberry 1 g. Stir 1 minute.
Heart next: jasmine 3 g, tuberose 2 g, rose 1 g, lily-of-the-valley 1 g, freesia 1 g, orchid 1 g, plum 1 g, violet 1 g. Stir again.
Top last: pear 2 g, melon 1 g, magnolia 1 g, peach 1 g, mandarin 1 g, bergamot 1 g.
Pour in the alcohol slowly, stirring as you go. Cap, shake 30 seconds, and macerate 21 days in a dark cupboard, shaking 10 seconds daily for the first 7 days.
Rest 2 more days, filter only if cloudy, and bottle in dark glass, dated. Expect pear and melon first, jasmine and tuberose in the middle, musk and vanilla hours later.
Patch test one drop on your inner forearm, wait 24 hours, and skip it if skin reddens or itches. Keep off broken skin, away from eyes and flame."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 900, len(RECIPE)
    # The cure time and the patch test are the two steps a beginner is
    # most likely to skip, so guard them explicitly before writing.
    assert "macerate 21 days" in RECIPE
    assert "Patch test" in RECIPE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
