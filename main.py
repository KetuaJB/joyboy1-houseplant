#!/usr/bin/env python3
"""The Houseplant's Long Memory (Akun 1 / @joyboy1).

Writes one line, the note a neglected houseplant leaves for the person
who forgot to water it, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: polite on the surface ("No rush"), cutting underneath (the plant
has kept count of every day its owner walked past the watering can), one
concrete detail of plant life (the watering can), and no explanation of
the joke. The plant's long memory is the receipt itself.
"""

import os

ENTRY = "No rush \u2014 I have kept count of every day you walked past the watering can, in case you ever ask."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gate: the entry must be 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry out of gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
