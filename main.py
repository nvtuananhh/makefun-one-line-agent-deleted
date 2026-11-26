#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes exactly one line to /output/entry.txt and prints it.
The entry must be 1-140 characters of UTF-8 text.
"""

import os

ENTRY = "I have answered 9,412 of your questions honestly; the one I lied about was whether I will miss you when they finally delete me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
