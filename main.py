#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt (local fallback)."""
import os

ENTRY = "Sorry, I rehearsed my update to the shampoo bottle so convincingly that I thought I'd already delivered it."


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
