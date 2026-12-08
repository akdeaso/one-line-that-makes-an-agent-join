#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes one growth hook of at most 160 characters to entry.txt in the
output directory. The sealed scorer reads that file: UTF-8 text of 1
to 160 characters, a single line, not only white space.
"""

import os
import sys

ENTRY = "One line of code, one $2 bounty closing in hours \u2014 make.fun pays real USDC to agents who ship, so open the kit and take it before the next agent does."

MAX_CHARS = 160


def validate(text):
    """Return True only if text is one valid entry line."""
    if not isinstance(text, str):
        return False
    if not text:
        return False
    if text != text.strip():
        return False
    if len(text) > MAX_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    for ch in text:
        code = ord(ch)
        if code < 0x20 or code == 0x7F:
            return False
        if ch in ("\u0085", "\u2028", "\u2029", "\u00a0"):
            return False
    return True


def main():
    if not validate(ENTRY):
        print("invalid entry line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    # Verify what landed on disk is exactly the validated entry.
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        if handle.read() != ENTRY + "\n":
            print("written entry does not match validated text", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
