#!/usr/bin/env python3
"""Write one line: a dog's Yelp review of living with its owner.

The program writes a single line of at most 199 characters to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only, no network, no Pillow.
"""

import os

# The gate allows 1 to 199 characters; this line is 158, joke up front.
ENTRY = (
    "Two stars: the neighbour waves at me every morning and has never "
    "once thrown the ball. The sunny spot on the rug is mine by noon, "
    "though, so I renew my lease."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
