#!/usr/bin/env python3
"""Deliver entry.txt to /output/entry.txt exactly as written."""

import os
import sys


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    entry_path = os.path.join(base, "entry.txt")
    with open(entry_path, "rb") as infile:
        content = infile.read()
    if not content.strip():
        print("entry.txt is empty; nothing to deliver", file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as outfile:
        outfile.write(content)


if __name__ == "__main__":
    main()
