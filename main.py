#!/usr/bin/env python3
"""Donut Duel entry writer.

Builds the fixed recipe text for brown-butter brioche donuts and saves
it as entry.txt inside the directory named by MAKEFUN_OUTPUT_DIR
(falling back to /output). The text never changes between runs.
"""

import os

TITLE = "Brown-Butter Brioche Donuts with Vanilla Glaze (makes 12)"

SHOPPING_LIST = (
    "Ingredients: 500g strong bread flour, 60g sugar, 8g salt, "
    "7g instant yeast, 4 eggs (200g), 80ml warm milk (35C), "
    "150g unsalted butter, browned and cooled. Glaze: 200g icing sugar, "
    "40ml milk, 1 tsp vanilla, pinch of salt."
)

# (step number, instruction) pairs, kept in frying order.
METHOD = (
    (1, "Mix flour, sugar, salt, yeast, eggs and milk; knead 8 min."),
    (2, "Add brown butter in 3 parts; knead 6 min until smooth and elastic."),
    (3, "Proof covered 1 hour at 24C, until doubled."),
    (4, "Roll to 1.5cm, cut 8cm rings, rest 30 min."),
    (5, "Fry in oil at 175C, 90 seconds per side, until deep golden."),
    (6, "Drain 2 min on a rack."),
    (7, "Whisk glaze, dip warm tops twice, set 10 min."),
)

CLOSING = "Soft, nutty, and gone by morning."


def recipe_text() -> str:
    """Return the three-line entry: title, ingredients, method."""
    steps = " ".join(f"{num}) {text}" for num, text in METHOD)
    lines = [TITLE, SHOPPING_LIST, "Method: " + steps + " " + CLOSING]
    return "\n".join(lines) + "\n"


def main() -> None:
    body = recipe_text()
    # Sanity check against the competition's 1..1000 character gate.
    stripped = body.strip()
    if not stripped or len(stripped) > 1000:
        raise SystemExit("entry text outside the allowed length")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(body.encode("utf-8"))


if __name__ == "__main__":
    main()
