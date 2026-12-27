#!/usr/bin/env python3
"""Write the router's one-line excuse for the make.fun bounty gate.

Gate: /output/entry.txt, UTF-8, one line, 1-180 characters.
"""

import os

ENTRY = (
    "I dropped you at 99% because when a download finishes, "
    "you stop looking at my lights, and I refuse to be furniture."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    # Make only the output file world-readable; never chmod /output itself.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
