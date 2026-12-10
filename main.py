"""The Houseplant's Long Memory — one line, the note a neglected houseplant
leaves for the person who forgot to water it.

Writes the note to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: UTF-8 text of 1 to 200 characters, not only white space.
"""

import os
import sys

LINE = (
    "Just a friendly reminder \u2014 my leaves have been drooping since "
    "Tuesday, but I'm sure you're very busy."
)


def _check(text):
    # The gate counts characters, so check the exact text that gets written.
    if not text or not text.strip():
        raise SystemExit("entry must not be empty or whitespace only")
    if len(text) > 200:
        raise SystemExit("entry is %d characters, over the 200 limit" % len(text))
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    return text


def main():
    line = _check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return path


if __name__ == "__main__":
    print(main())
