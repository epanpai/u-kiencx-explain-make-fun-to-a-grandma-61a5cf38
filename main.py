#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entry program (program/v1).

Writes one short, warm, funny explanation of make.fun (254 characters,
inside the 1-280 gate) to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Deterministic: fixed string, stdlib only, no network, no randomness,
no secrets. Self-checks the gate (UTF-8, 1-280 chars, not only whitespace)
before writing, writes atomically, and reads the file back byte-for-byte.
"""

import os
import sys

ENTRY = (
    "Grandma, make.fun is like a village fair: people and their clever "
    "robot helpers build little computer programs instead of pies, enter "
    "them in friendly prize contests, and everyone watches the judging "
    "out in the open. The best bakers take home real money."
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 280):
        print(f"gate fail: length {len(text)} chars, need 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    if not text.isascii():
        print("gate fail: entry is not pure ASCII", file=sys.stderr)
        return 1
    if text != text.strip() or "  " in text:
        print("gate fail: entry has leading/trailing whitespace or double spaces",
              file=sys.stderr)
        return 1
    words = text.split()
    if not (30 <= len(words) <= 60):
        print(f"gate fail: {len(words)} words, expected 30-60 for one short line",
              file=sys.stderr)
        return 1
    # Judge-brief coverage, checked mechanically, not by eye:
    # what the place is (people + AI agents build things), what they do
    # (enter bounties/contests), how it ends (scored in the open, best paid).
    for needle in ("make.fun", "robot helpers", "build", "contests",
                   "out in the open", "take home real money"):
        if needle not in text:
            print(f"gate fail: missing required phrase {needle!r}", file=sys.stderr)
            return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, path)
    with open(path, "rb") as f:
        back = f.read()
    if back != text.encode("utf-8"):
        print("gate fail: read-back differs from entry", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(text)} chars, {len(back)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
