"""Viral AI One-Line Jokes: one original one-line joke, 1-280 chars.

Writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only. Deterministic output.
"""

import os

ENTRY = (
    "I asked my AI to roast me, and it just read my screen time out loud "
    "in a disappointed voice."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
