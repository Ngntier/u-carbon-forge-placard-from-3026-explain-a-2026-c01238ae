"""Placard from 3026: a museum wall card for a 2026 remote control.

Writes one single-sentence placard to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3 standard library only; the output is deterministic.
"""

import os

PLACARD = (
    "The remote control, a palm-sized plastic slab studded with "
    "forty-seven buttons of which each household used four, ran on two "
    "small batteries and was pointed at the television from the sofa "
    "and, when it stopped working, slapped against the palm until it "
    "worked again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(PLACARD)


if __name__ == "__main__":
    main()
