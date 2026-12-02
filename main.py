#!/usr/bin/env python3
"""Midnight Toast — make.fun entry.

Writes one short toast recipe to /output/entry.txt (gate: 1-600 UTF-8
characters, not only whitespace). Deterministic: the same recipe every run.

DRAFT 1: sourdough + salted butter + honey + chilli flakes — one slice,
three pantry ingredients, hot-honey twist.

REVISION PASS (vs judge criteria, in order):
1. Compliance: "1 thick slice" now a numeral, ingredients still exactly
   three pantry staples (butter, honey, chilli flakes) — unmistakable.
2. Mouthwatering: added "crust crackling", "steaming", "glistening",
   "sweet, salty warmth pools in the crumb".
3. Inventive: the hot-honey twist now lands as a trio — sweet + salty +
   warm heat blooming in the butter.
4. Beginner-friendly: added "2-3 minutes" and "No pan, no fuss - just
   the toaster" (no special equipment, no failure mode).
5. Detail: toasting time + both tablespoon quantities + order kept.
"""

import os

RECIPE = (
    "Midnight Hot-Honey Butter Toast\n"
    "\n"
    "Toast 1 thick slice of sourdough for 2-3 minutes until deeply golden "
    "and crackling. No pan, no fuss - just the toaster. While it is still "
    "steaming, spread 1 tablespoon of salted butter edge to edge so it "
    "melts into every crater. Drizzle 1 tablespoon of honey in ribbons, "
    "then scatter a generous pinch of chilli flakes on top. The heat blooms "
    "the chilli into the butter; sweet, salty warmth pools in the crumb, "
    "glistening. Eat at once, at the counter, while the butter is still "
    "molten and the honey runs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
