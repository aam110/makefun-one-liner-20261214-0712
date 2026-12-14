#!/usr/bin/env python3
"""Write the one-line late excuse for the make.fun bounty.

The entry is a single sentence (155 characters): a universally lived
embarrassment -- waving back at someone who was not waving at you --
escalated by pride into a nine-minute detour, with the twist landing
in the final clause.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I waved back at a stranger who wasn't waving at me, "
    "and pride made me walk nine extra minutes around the block to avoid "
    "passing him again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
