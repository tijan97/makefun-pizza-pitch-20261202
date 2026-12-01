"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch (<=600 chars) to /output/entry.txt.
Stdlib only. Grader runs `python3 -P -s main.py` on a read-only
filesystem with only /output writable.
"""

import os

PITCH = (
    "One kilo of pizza, about 150 g of protein, and it still eats like "
    "pizza \u2014 not a dare, dinner. The dough is 250 g bread flour, 150 g "
    "Greek yogurt and one egg: no yeast, no waiting, ten minutes to rest. "
    "Spread 100 g passata with garlic and oregano, then 180 g mozzarella "
    "and 30 g parmesan, 150 g shredded chicken and 90 g peppers "
    "and spinach. Bake at 250\u00b0C for 12\u201314 minutes until the crust blisters "
    "and the cheese bubbles. It feeds two hungry people, costs less than "
    "takeaway, and the maths is honest: every gram of protein comes from "
    "real food you can buy in one shop."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = PITCH.strip()
    assert 1 <= len(text) <= 600, f"pitch length {len(text)} out of gate"
    assert text.strip(), "pitch must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
