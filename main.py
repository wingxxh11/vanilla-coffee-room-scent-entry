"""Write the vanilla-coffee room scent recipe.

Mechanism: vanilla added last. Coffee beans are cracked once,
not ground, and held below boiling so coffee stays round; the
vanilla seeds are rubbed into sugar and stirred in only for the
final minutes, so vanilla perfumes instead of cooking away.
Room scent only, ordinary kitchen ingredients, exact quantities.
"""

import os

RECIPE = (
    "Vanilla Added Last — room scent only, never drink or "
    "apply.\n"
    "Put 750 ml water, 18 g coffee beans cracked once "
    "with a rolling pin (not ground), 25 g dark brown sugar "
    "and 1 bay leaf in a small pan. Warm to 80-85°C, never "
    "boiling, lid ajar 1 cm, for 12 minutes: cracked beans "
    "release slowly, so coffee stays round, not bitter. "
    "Split 1 vanilla pod, scrape its seeds into 5 g caster "
    "sugar, rub with fingertips, then stir pod and vanilla "
    "sugar in for the final 8 minutes, so vanilla perfumes "
    "instead of cooking away. Top up with 100 ml hot water "
    "every 20 minutes; if coffee shouts, add 100 ml water, "
    "not more vanilla. Use within 2 hours, never leave "
    "unattended, discard after. Scent: warm café wood and "
    "dark sugar first, then soft vanilla cream over it — "
    "quiet and balanced, a hotel lounge after rain."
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
