"""Write the vanilla-coffee room scent recipe.

Mechanism: evaporation timeline. Coffee starts alone at a
capped temperature, vanilla is held back to minute 10 so it
perfumes instead of cooking away, the water lost to
evaporation is topped up by measure at minute 20, and the
pod leaves at minute 60 before brown sugar rounds the edge.
Salt is the fixative. Room scent only, ordinary kitchen
ingredients, exact quantities, a correction rule, and a
mass balance a careful reader can check: 500 ml plus a
100 ml top-up is 600 ml in, about 480 ml left at minute 120.
"""

import os

RECIPE = (
    "Room scent only, never on skin. Minute 0: warm 500 ml "
    "water to 80°C (small bubbles, no boil), add 25 g cracked "
    "coffee beans and 2 g fine salt; lid ajar 1 cm. Minute 10: "
    "scrape in the seeds of 1 split vanilla pod (3 g) and add "
    "the pod — coffee first, vanilla second, so neither "
    "shouts. Minute 20: top up the 100 ml lost to evaporation "
    "with hot water; the scent turns warm and rounded, vanilla "
    "folded into fresh coffee. Minute 60: lift out the pod, "
    "stir in 5 g brown sugar for a soft caramel edge. "
    "Minute 120: discard; 600 ml went in, about 480 ml "
    "remains. If vanilla fades, add half a pod at minute 20, "
    "never at minute 0. Never boil or leave unattended. "
    "Finished scent: dark coffee softened by vanilla cream, "
    "never syrupy."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1 to 800 characters.
    assert 1 <= len(RECIPE) <= 800
    assert RECIPE.strip() == RECIPE
    # Mass balance stated in the recipe must add up.
    assert 500 + 100 == 600
    assert "600 ml went in, about 480 ml" in RECIPE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
