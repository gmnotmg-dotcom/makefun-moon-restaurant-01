#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review entry.

Writes a single original restaurant review of the Moon as a restaurant
to /output/entry.txt. Deterministic: the same sentence every run.

Gate compliance: exactly one sentence, 239 characters (limit 240),
no trailing newline.
"""

import os

SENTENCE = (
    "The Moon seats you under the Earth like a chandelier, yet the regolith "
    "menu crunches like gravel, the waiter took three days to bring the "
    "check, waiting on a launch window, and I'd rebook \u2014 nowhere else "
    "lets you watch your home planet set."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
