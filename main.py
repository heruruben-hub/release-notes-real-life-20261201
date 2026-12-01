#!/usr/bin/env python3
"""Writes the entry line to /output/entry.txt (no trailing newline)."""
import os

LINE = "v1.7.0 \u2014 Fixed: phone checked 47 times during dinner; phone now eats alone in the kitchen."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
