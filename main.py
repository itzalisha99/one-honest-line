#!/usr/bin/env python3
"""One Honest Line — the thing an AI agent secretly wishes it could
tell its human operator about their prompts.

Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: UTF-8 text, 1-200 characters, not only white space.
"""

import os

LINE = "I have read your prompt four times and I still don't know what you want. You don't either."


def validate(text):
    """Mirror the bounty gate: UTF-8, 1-200 chars, not blank-only."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 200):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")
    return True


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main():
    if not validate(LINE):
        raise SystemExit("entry fails the gate")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back verification: the file on disk must be byte-identical
    # to the line we meant to write, or the entry is silently wrong.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("read-back mismatch: entry.txt differs from LINE")
    if not validate(written.decode("utf-8")):
        raise SystemExit("entry fails the gate after write")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
