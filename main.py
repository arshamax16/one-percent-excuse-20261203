#!/usr/bin/env python3
"""Write the one-line excuse to /output/entry.txt (stdlib only)."""
import os

LINE = "I survived on one percent longer than your gym membership, and somehow I'm the one saying sorry."

def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
