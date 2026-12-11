#!/usr/bin/env python3
"""Write one dog's-eye Yelp review of living with its owner.

Stdlib only, no network. Writes exactly one line (no trailing newline)
to /output/entry.txt after clearing only the *contents* of /output.
"""

import os
import shutil
import sys
import tempfile

LINE = (
    "★★★★☆ He sings off-key, burns the rice, blames the pot out loud, "
    "then sits on the kitchen floor to share the unburnt top layer with "
    "me — terrible restaurant, perfect table companion, would return."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text: str) -> bytes:
    """Check the entry rules and return its exact UTF-8 bytes.

    Returning the encoded payload (instead of discarding it) lets the
    writer emit those exact bytes, so no newline translation or
    re-encoding can alter the line between validation and disk.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    try:
        return text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be encodable as UTF-8") from exc


def clean_output_dir(path: str) -> None:
    """Remove the contents of `path`, never `path` itself.

    Refuse a symlink or a non-directory at `path`: silently following
    a symlink would clear some other directory's contents, and
    makedirs(exist_ok=True) alone reports that case unclearly.
    """
    if os.path.islink(path):
        raise ValueError(f"output path must not be a symlink: {path}")
    if os.path.lexists(path) and not os.path.isdir(path):
        raise ValueError(f"output path exists but is not a directory: {path}")
    os.makedirs(path, exist_ok=True)
    if os.path.islink(path) or not os.path.isdir(path):
        raise ValueError(f"output path is not a real directory: {path}")
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or os.path.isfile(target):
            os.unlink(target)
        elif os.path.isdir(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def write_atomically(path: str, payload: bytes) -> None:
    """Write `payload` to `path` via a temp file in the same directory.

    The previous in-place open("w") truncated entry.txt before writing,
    so an interruption mid-write left a partial or empty entry. Writing
    a sibling temp file, fsyncing it, then os.replace()-ing it over the
    target means entry.txt is only ever absent-or-complete. The temp
    file is removed on failure so /output still ends up holding exactly
    one file.
    """
    fd, tmp_path = tempfile.mkstemp(
        dir=os.path.dirname(path), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
        # mkstemp creates 0600; match the world-readable result the old
        # open("w") produced so a reader under another uid can read it.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> int:
    payload = validate(LINE)
    clean_output_dir(OUTPUT_DIR)
    write_atomically(OUTPUT_FILE, payload)
    # Read back as bytes and compare exactly: a text-mode read could
    # mask a stray trailing newline or encoding drift.
    with open(OUTPUT_FILE, "rb") as fh:
        written_bytes = fh.read()
    try:
        written = written_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("written entry is not valid UTF-8") from exc
    validate(written)
    if written_bytes != payload:
        raise ValueError("written entry does not match the intended line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
