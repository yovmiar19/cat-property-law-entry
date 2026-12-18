"""Write one excuse for being late to work.

The joke treats a cat sitting on a pair of shoes as a binding legal
transfer: once she sits, the shoes are hers, and the clock on the
wall decides when the lease expires.
"""

import os

EXCUSE = (
    "My cat sat on my work shoes and legally that made them "
    "her property until 9:15."
)
assert len(EXCUSE) <= 160
assert "\n" not in EXCUSE


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    write_entry()
