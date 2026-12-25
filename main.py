#!/usr/bin/env python3
"""Entry: The Funniest One-Line Excuse for Being Late to Work.

Writes one excuse (140 characters or fewer) to /output/entry.txt.
The joke: a houseplant intervention about screen time that the
speaker was too polite to walk out of. Offline, deterministic.
"""

import hashlib
import os
import sys

LINE = (
    "Sorry I'm late — my houseplant staged an intervention about my "
    "screen time, and walking out mid-lecture felt rude."
)
MAX_CHARS = 140


def check(line):
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line == line.strip()
    assert "  " not in line
    for needle in ("houseplant", "intervention", "screen time"):
        assert needle in line, needle


def main():
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        assert fh.read() == data
    print(len(LINE), "chars", hashlib.sha256(data).hexdigest())
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
