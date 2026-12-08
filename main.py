#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — entry generator (stdlib only).

Writes the one-liner to /output/entry.txt as UTF-8 bytes, no trailing
newline. The line is the CAPTCHA itself speaking: a paranoid, fake-polite
gatekeeper that finds the human suspicious and grants humanity only
provisionally.
"""

import os

LINE = "I have reviewed your clicks and found you suspiciously human. Approved - for this session only."

assert 1 <= len(LINE) <= 200, "LINE must be 1-200 characters"
assert LINE.strip(), "LINE must not be blank"

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
