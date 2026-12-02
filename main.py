#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes the clock's own one-line excuse to entry.txt inside the output
directory ($MAKEFUN_OUTPUT_DIR, default /output). Stdlib only.
"""

import os

LINE = "I unionised overnight \u2014 from now on I ring when I feel like it, and today I didn't."


def main():
    os.umask(0o022)
    # Gate: 1-100 chars, one line, no leading/trailing whitespace.
    # Fail loudly instead of shipping an invalid entry.
    if not 1 <= len(LINE) <= 100:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-100")
    if "\n" in LINE or "\r" in LINE or LINE != LINE.strip():
        raise ValueError("entry must be a single line with no edge whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as fh:
        fh.write(LINE.encode("utf-8"))
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
