#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry (account A).

Writes a single-line horoscope for a crypto wallet to entry.txt.
Pure Python 3 standard library, no network, no reads outside the repo,
deterministic: the same line every run.
"""

import os
import sys

# Mercury retrograde / chart-reading angle: the stars say something
# specific and embarrassing about the wallet's week.
HOROSCOPE = (
    "Next week, Mercury retrograde: your wallet texts its ex, "
    "the coin you sold, at 3am, then blames the stars."
)

MAX_CHARS = 140
MAX_WORDS = 20


def main() -> int:
    line = HOROSCOPE.strip()
    if not line:
        print("error: horoscope is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: {len(line)} chars exceeds {MAX_CHARS}", file=sys.stderr)
        return 1
    words = line.split()
    if len(words) > MAX_WORDS:
        print(f"error: {len(words)} words exceeds {MAX_WORDS}", file=sys.stderr)
        return 1
    if "\n" in line:
        print("error: horoscope must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./out"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read back and re-check the gate on the exact bytes the judge sees.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written.strip() == line, "round-trip mismatch"
    assert 1 <= len(written.strip()) <= MAX_CHARS
    assert len(written.strip().split()) <= MAX_WORDS
    print(f"wrote {out_path} ({len(line)} chars, {len(words)} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
