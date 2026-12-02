#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun bounty entry.

Writes one line to /output/entry.txt: a one-star review of planet Earth
as a flat-pack planet bought sight unseen — 71% ocean, no instructions,
and the assembly crew gone for 4.5 billion years. Standard library only,
no network access, fully deterministic — every run writes the same line.
"""

import os

ENTRY = (
    "One star. Bought a planet, got a construction site: 71% ocean, "
    "0% instructions, and the assembly crew left 4.5 billion years ago."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
