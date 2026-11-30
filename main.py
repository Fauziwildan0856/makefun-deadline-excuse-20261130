#!/usr/bin/env python3
"""The Funniest Deadline Excuse — entry program.

Writes one line (the funniest excuse a human gives for missing a
deadline) to $MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and
verifies it against the competition gate: UTF-8 text, 1-120
characters, not only whitespace.

Standard library only; no third-party imports.
"""

import os
import sys

ENTRY = "My toddler renamed the final file 'DO NOT OPEN' and then deleted it to protect me from stress."

MIN_LEN = 1
MAX_LEN = 120


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Write the entry exactly, with no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read it back and verify it against the gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()

    if written != ENTRY:
        print(
            f"FAIL: entry.txt does not match the expected entry text "
            f"(got {len(written)} characters, expected {len(ENTRY)})",
            file=sys.stderr,
        )
        return 1
    if not (MIN_LEN <= len(written) <= MAX_LEN):
        print(
            f"FAIL: entry is {len(written)} characters, outside the gate of "
            f"{MIN_LEN}-{MAX_LEN}",
            file=sys.stderr,
        )
        return 1
    if not written.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return 1

    print(f"OK: wrote entry.txt ({len(written)} characters): {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
