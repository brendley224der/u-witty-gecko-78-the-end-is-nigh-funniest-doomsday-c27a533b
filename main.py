#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single line to /output/entry.txt: the day the world ends,
plus a short funny reason. Pure standard library, deterministic.
"""

import os

# Draft 2 (revision): a different, tighter joke — the date IS the reason.
# Leap day only exists because we borrow a day every four years; one
# day it comes to collect. More inventive than the April Fools' draft,
# and the day and the reason read as a single idea.
LINE = (
    "The world ends on February 29, 2028, when leap day comes to collect "
    "the four years of borrowed time it lent us — with interest."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
