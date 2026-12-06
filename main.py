#!/usr/bin/env python3
"""Writes the one-sentence entry to /output/entry.txt (program/v1)."""
import os
SENTENCE = 'By 2027, AI will do my resume photos in seconds, and I’ll still spend an hour explaining why the blue background means “trustworthy.”'
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
if __name__ == "__main__":
    main()
