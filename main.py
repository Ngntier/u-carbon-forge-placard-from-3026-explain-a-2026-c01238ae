"""Placard from 3026: a museum wall card explaining a 2026 rice cooker.

Writes one deadpan, single-sentence placard to entry.txt.
Deterministic: the same text on every run, stdlib only.
"""

import os

TEXT = (
    "A squat lidded pot with one button that boiled rice and, "
    "having decided the rice was done, kept it warm for hours "
    "until its owner remembered it existed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
