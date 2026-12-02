#!/usr/bin/env python3
"""Write one midnight toast recipe, at most 600 characters, to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The recipe starts from one slice of bread and
uses four ordinary pantry ingredients, gives steps a first-time cook can
follow at midnight, and stays inside the contest's 1-600 gate.
"""

import os

# One slice, four pantry ingredients, two minutes under the grill.
# The twist is the soy sauce: it turns the honey salty and dark, so a
# plain buttered toast eats like toffee with a secret.
ENTRY = (
    "MIDNIGHT HONEY-SOY BUTTER TOAST\n"
    "One thick slice of white bread. Butter, honey, soy sauce, sesame seeds.\n"
    "Toast the bread until golden on both sides. Butter it generously "
    "while it is still hot so the butter melts into the crumb. Drizzle "
    "1 tablespoon of honey over the top, then 1 teaspoon of soy sauce, "
    "and drag a knife through them so they marble. Scatter 1 teaspoon "
    "of sesame seeds. Grill for 2 minutes until the edges bubble and caramelise.\n"
    "The soy sauce turns the honey salty and dark, like toffee with a "
    "secret. Eat it standing in the kitchen at midnight, over the "
    "sink, the plate is a formality."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 600


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-600")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
