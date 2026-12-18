"""Kitchen Perfumery: An Inspired-By Black Opium Recipe.

Writes the recipe text (<= 1000 characters) to /output/entry.txt,
falling back to entry.txt in the current directory, and prints it.
"""

import os

RECIPE = """Black Opium-Inspired DIY Perfume - 30g Beginner Batch

Notes: black coffee + vanilla dominant, jasmine + orange blossom heart, pear + pink pepper bright top, patchouli + cedar thin base.

Ingredients (g): vanilla 4.5, black coffee 3.5, jasmine 2.0, orange blossom 1.5, pear 1.2, pink pepper 0.3, patchouli 0.6, cedar 0.4, perfumer's alcohol 96% 16.0. Total 30.0g.

Mixing:
1. In glass beaker, weigh base: patchouli, cedar, vanilla, coffee. Stir 1 min.
2. Add heart: jasmine, orange blossom. Stir.
3. Add top: pear, pink pepper. Stir gently.
4. Slowly add alcohol, stir 2 min. Funnel into dark glass spray bottle, cap, label with date.

Maceration/curing: keep dark and cool 2-4 weeks, shake gently every 2-3 days, then rest 48 hours before use. Coffee/vanilla deepen; sharp top notes soften.

Safety: patch-test 1 spray inside elbow, wait 24h; stop if red/itchy. Never spray irritated/broken skin, eyes, or face. Flammable - keep from flame/heat. Use skin-safe oils within supplier limits."""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
