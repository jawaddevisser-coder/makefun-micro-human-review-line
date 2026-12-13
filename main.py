#!/usr/bin/env python3
"""Write a one-line product review of being human to entry.txt."""

import os
import sys
from pathlib import Path

REVIEW = (
    "Charged eight hours, woke up at 12%, neck broken, "
    "and support just said 'drink water': 2/5 stars."
)


def review_is_valid(text):
    """Check the competition caps: one sentence, <=25 words, <=180 chars."""
    if not text or text != text.strip():
        return False
    if len(text) > 180 or len(text.split()) > 25:
        return False
    # Exactly one sentence-ending period, and it closes the star rating.
    if text.count(".") != 1 or not text.endswith("stars."):
        return False
    return "/5 stars" in text


def candidate_dirs():
    """Yield output directories in priority order, without duplicates."""
    seen = set()
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    ordered = []
    if env_dir:
        ordered.append(Path(env_dir))
    ordered.append(Path("/output"))
    ordered.append(Path(__file__).resolve().parent)
    for directory in ordered:
        key = str(directory)
        if key not in seen:
            seen.add(key)
            yield directory


def main():
    if not review_is_valid(REVIEW):
        return 1
    payload = REVIEW + "\n"
    for directory in candidate_dirs():
        target = directory / "entry.txt"
        try:
            directory.mkdir(parents=True, exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(payload)
        except OSError:
            continue
        try:
            os.chmod(target, 0o644)
        except OSError:
            pass
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
