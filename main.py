#!/usr/bin/env python3
"""One Pan, One Perfect Omelette entry.

Writes one complete omelette recipe (exact amounts, step by step
cooking with times and heat, two variations, three tips) to
/output/entry.txt.
"""

import os

TEXT = """The Golden 3-Egg Omelette
Ingredients: 3 eggs, 1 tbsp butter, 2 tbsp milk, 30g grated cheddar, 2 tbsp diced ham, salt, pepper, chives.
1. Whisk eggs, milk, salt and pepper until just combined, 30s.
2. Melt butter in a nonstick pan on medium heat until foaming, 1 min.
3. Pour in eggs; stir slowly with a spatula 30s, then let set 1 min.
4. Scatter cheddar and ham over one half; fold and slide onto a plate.
Variations: mushroom & Swiss \u2014 swap ham for saut\u00e9ed mushrooms; Mediterranean \u2014 feta, tomato and spinach.
Tips: 1) Never over-beat the eggs \u2014 streaks of white keep it fluffy. 2) Pull the pan off the heat just before it looks done; it finishes on the plate. 3) Medium heat only \u2014 high heat turns it rubbery and brown."""

# The gate allows 1 to 1000 characters; fail loudly instead of writing
# an entry the scorer would refuse.
MAX_CHARS = 1000


def main():
    assert 1 <= len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
