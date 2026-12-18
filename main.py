#!/usr/bin/env python3
"""Write one funny one-line text in a grandma's voice."""

import os


# Grandma's voice and gentle mischief in one read: she has quietly
# borrowed a grandchild's photo and is now, apparently, 24.
LINE = (
    "Honey, I put your photo on my dating profile and got 40 matches "
    "— apparently I'm 24 and love hiking now. Love, Gma"
)
MAX_CHARS = 120


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} characters"
    assert "\n" not in line, "entry must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
