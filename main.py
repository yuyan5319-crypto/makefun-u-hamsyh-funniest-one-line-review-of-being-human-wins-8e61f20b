#!/usr/bin/env python3
"""One-line product review of being human.

Writes a single sentence (25 words or fewer, closing with a star
rating) to entry.txt in the output directory.
"""

import os
import re
import sys

REVIEW = (
    "Beautiful graphics, dreadful battery, and my low-battery warning "
    "is crying in the cereal aisle at 6:47 on a Tuesday. \u2605\u2605\u2606\u2606\u2606"
)


def check(text: str) -> None:
    """Fail loudly if the review would break the contest gate."""
    if not text.strip():
        raise ValueError("review is empty")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"review is {len(text)} characters, gate is 1-180")
    # Count sentence terminators only when followed by space or end of
    # text, so times and abbreviations never inflate the count.
    sentences = len(re.findall(r"[.!?](?:\s|$)", text))
    if sentences != 1:
        raise ValueError(f"review has {sentences} sentences, want exactly 1")
    words = len(text.split())
    if words > 25:
        raise ValueError(f"review is {words} words, limit is 25")
    if not re.search(r"[\u2605\u2606]{5}$", text):
        raise ValueError("review must close with a five-star rating")


def main() -> int:
    check(REVIEW)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    # Read back and re-check exactly what landed on disk.
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    check(written)
    if written != REVIEW:
        raise ValueError("written text does not match the review")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
