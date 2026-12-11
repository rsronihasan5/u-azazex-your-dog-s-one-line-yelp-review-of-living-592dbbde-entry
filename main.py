#!/usr/bin/env python3
"""Write one dog's-eye Yelp review of living with its owner.

Stdlib only, no network. Writes exactly one line (no trailing newline)
to /output/entry.txt after clearing only the *contents* of /output.
"""

import os
import shutil
import sys

LINE = (
    "★★★★☆ He sings off-key, burns the rice, blames the pot out loud, "
    "then sits on the kitchen floor to share the unburnt top layer with "
    "me — terrible restaurant, perfect table companion, would return."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text: str) -> None:
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable


def clean_output_dir(path: str) -> None:
    """Remove the contents of `path`, never `path` itself."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or os.path.isfile(target):
            os.unlink(target)
        elif os.path.isdir(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def main() -> int:
    validate(LINE)
    clean_output_dir(OUTPUT_DIR)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    with open(OUTPUT_FILE, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    validate(written)
    if written != LINE:
        raise ValueError("written entry does not match the intended line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
