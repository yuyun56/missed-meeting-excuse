#!/usr/bin/env python3
"""Print one funny excuse for missing an important meeting."""

import os

EXCUSE = (
    "I'm sorry, my toddler hid my phone in the freezer, "
    "and by the time it thawed, so had the meeting."
)


def main() -> None:
    line = EXCUSE.strip()
    assert len(line.split()) <= 20, "excuse must be at most 20 words"
    assert line.count(".") == 1 and line.endswith("."), "one sentence only"
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
