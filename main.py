#!/usr/bin/env python3
"""One-Line Language Roast entry for make.fun.

Writes a single roast of C++'s std::vector<bool> to /output/entry.txt.
The entry is one line, plain UTF-8, no trailing newline.
"""

import os
import sys

ENTRY = "C++: std::vector<bool> is neither a vector nor a bool, and it shipped in the standard anyway."


def main() -> int:
    if not 1 <= len(ENTRY) <= 160:
        print(f"entry length {len(ENTRY)} is outside the 1-160 range", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    try:
        ENTRY.encode("ascii")
    except UnicodeEncodeError:
        print("entry must be plain ASCII", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
