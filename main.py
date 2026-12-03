#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup to <ENTRY_OUTPUT_DIR>/entry.txt.
Deterministic: the same line every run, stdlib only.
"""

import os

LINE = (
    "One star. His new chair spins, so I slide off his lap live on every "
    "video call. I have lodged a formal complaint with the box."
)


def main() -> None:
    # Gate: the entry must be 1-130 non-whitespace chars, else it scores 0.
    line = LINE.strip()
    if not line or len(line) > 130:
        raise ValueError(f"entry line must be 1-130 chars, got {len(line)}")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
