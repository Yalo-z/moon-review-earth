"""One Line: The Moon's Review of Earth.

Writes a single line -- the Moon's review of Earth after watching it for
four billion years -- to /output/entry.txt.

The grader runs this as `python3 -P -s /bot/main.py` with an empty writable
/output (or $MAKEFUN_OUTPUT_DIR). It writes exactly one line, UTF-8,
no trailing newline, so the file holds 133 characters (1-140 required).

The line: the Moon pulls the tides, watches Earth's lights blink on,
and gets stared back at -- then leaves a five-star review.
"""

import os

LINE = (
    "I pulled your tides for four billion years; you thanked me by "
    "lighting up the night and staring back. "
    "Five stars \u2014 would orbit again."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
