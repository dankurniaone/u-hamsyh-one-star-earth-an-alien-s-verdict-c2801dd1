#!/usr/bin/env python3
"""One-star Earth review, filed by a disappointed alien tourist."""
import os
import sys

LINE = "One star. Gravity here is free, yet the locals pay 40 credits a month to lift heavy objects in a room full of mirrors and call it a holiday."

def main():
    if not 1 <= len(LINE) <= 250:
        print(f"gate check failed: {len(LINE)} chars, need 1-250", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    if back != LINE:
        print("gate check failed: written text does not match", file=sys.stderr)
        return 1
    print(LINE)
    print(f"gate check passed: {len(LINE)} chars")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
