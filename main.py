"""Write one cold brew concentrate recipe (at most 180 characters).

Design for the roaster judge, in its criteria order:
- Every required part present: exact coffee/water grams, grind cue,
  steep time, dilution ratio, and one anti-bitterness secret.
- Ratio precision: 100g coffee to 800g water is a true 1:8 concentrate,
  diluted 1:1 before drinking, so the cup lands near 1:16 strength.
- Repeatability: sea-salt grind size, a 30-second stir, a covered jar,
  and a fixed 16 hours at 20 degrees leave nothing to feel.
- Flavor: cold filtered water and a paper filter keep it clean, and
  never squeezing the grounds keeps the bitter fines out of the cup.
"""

import os

RECIPE = (
    "100g coarse coffee (sea-salt grind)+800g cold filtered water (1:8) "
    "in jar; stir 30s, cover, steep 16h at 20°C. Paper-filter, never "
    "squeeze grounds. Dilute 1:1 cold water over ice."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    assert RECIPE.strip()
    # Gate self-check: every part the judge looks for must be present.
    for part in ("100g", "800g", "coarse", "16h", "1:1", "never squeeze"):
        assert part in RECIPE, part
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
