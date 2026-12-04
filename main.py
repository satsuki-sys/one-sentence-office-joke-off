#!/usr/bin/env python3
"""Write one original one-sentence office joke to /output/entry.txt.

Stdlib only, deterministic, no network, no reads outside this repo.
"""

import os

JOKE = "The only project our team ever finishes on time is the meeting about why nothing finishes on time."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
