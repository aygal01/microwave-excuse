#!/usr/bin/env python3
"""The Microwave's Best Excuse -- make.fun entry.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the excuse a microwave gives when it stops heating food but keeps spinning.
Python standard library only. Deterministic: every run writes the same bytes.
"""

import os

ENTRY = "I kept spinning so you'd think I was working \u2014 the heating part quit weeks ago."


def main() -> None:
    # Self-check against the competition gate: UTF-8, 1-280 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, "entry outside the 1-280 character gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
