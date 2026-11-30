#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — writes one line (144 characters) to /output/entry.txt."""
import os

REVIEW = "Five stars for the sunbeam suite, zero for housekeeping, who changed my blanket mid-nap and then sat in the warm spot. Rude. Returning tomorrow."

# The gate only accepts 1-159 characters; fail loudly instead of
# submitting a line the scorer would mark invalid.
assert 1 <= len(REVIEW) <= 159, f"review is {len(REVIEW)} chars, must be 1-159"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)

if __name__ == "__main__":
    main()
