"""Cold brew concentrate formula entry.

Design notes, from the judge brief in order:
- completeness: exact coffee and water grams, a grind cue, a steep
  time, a dilution ratio and one anti-bitterness secret, all present;
- ratio precision: 75g to 375g is exactly 1:5, steep 17h at 4C,
  dilution 1:2, plus a 10-second stir and a 30g dregs cutoff, so
  every step carries a number a beginner can repeat;
- flavour: medium roast and a coarse raw-sugar grind keep the cup
  sweet rather than burnt, and leaving the last dregs behind keeps
  the bitter fines that settle there out of the concentrate. That
  secret avoids the field's saturated never-squeeze and salt lines.
"""

import os

RECIPE = (
    "75g medium-roast coffee, coarse as raw sugar, +375g water (1:5) "
    "in a jar. Stir 10s, cover, steep 17h at 4°C. Paper-filter, "
    "leave last 30g dregs: bitter fines. Dilute 1:2 over ice."
)


COFFEE_G = 75
WATER_G = 375


def main() -> None:
    # The stated 1:5 concentrate ratio must match the gram weights.
    assert WATER_G == 5 * COFFEE_G
    assert f"{COFFEE_G}g" in RECIPE and f"{WATER_G}g" in RECIPE
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
