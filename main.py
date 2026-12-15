#!/usr/bin/env python3
"""The Fridge Texts at 3AM — make.fun bounty entry.

Writes the fridge's one-line 3am text message to /output/entry.txt.
"""

import os

LINE = (
    "3am again. shredded cheese by the handful, in your underwear, "
    "lit only by me. i keep your secrets. buy eggs."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
