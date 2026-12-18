"""Write the vanilla-coffee room scent recipe.

Mechanism: frozen staged dosing. Coffee and vanilla are frozen
together in cubes the night before, then melt-dosed into warm
water, so both notes release at the same rate and neither
shouts. Room scent only, ordinary kitchen ingredients, exact
quantities, correction rule in both directions. The recipe
text stays under 800 characters and 800 UTF-8 bytes.
"""

import os

RECIPE = (
    "Four Cubes, One Room — room scent only, never drink or apply. "
    "Night before: stir 300 ml hot water, 30 g ground coffee and 20 "
    "g dark brown sugar; steep 4 minutes, strain. Split 1 vanilla "
    "pod, scrape its seeds into the warm coffee, add the pod, cool "
    "20 minutes, freeze in a 12-cube tray at least 6 hours. Next "
    "day put 600 ml water in a small pan at 75°C, never boiling, "
    "lid ajar 1 cm. Drop in 4 cubes; as each melts, about every 12 "
    "minutes, add 1 more, to 8 cubes over 45 minutes. Slow melt "
    "doses coffee and vanilla together, so neither shouts. If scent "
    "thins, add a cube; if coffee dominates, add 100 ml hot water, "
    "wait 5 minutes. Never leave unattended; discard after 2 hours. "
    "Scent: warm espresso and dark sugar first, then vanilla cream "
    "unfolding over it — steady, balanced, a hotel lounge."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1 to 800 characters.
    assert 1 <= len(RECIPE) <= 800
    assert RECIPE.strip() == RECIPE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
