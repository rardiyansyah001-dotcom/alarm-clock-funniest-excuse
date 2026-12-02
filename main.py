#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes one line, spoken by the alarm clock itself, to entry.txt in the
output directory given by $MAKEFUN_OUTPUT_DIR (default /output).
Stdlib only, no network, no reads outside this repository.
"""

import os
import sys

LINE = "I unionised overnight \u2014 from now on I ring when I feel like it, and today I didn't."

DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir():
    """Resolve the output directory, creating it if needed.

    Uses $MAKEFUN_OUTPUT_DIR when set (even if it is a nested path);
    otherwise falls back to /output. Refuses empty values and values
    that are not directories after creation.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = raw.strip() if raw else ""
    if not directory:
        directory = DEFAULT_OUTPUT_DIR
    directory = os.path.expanduser(directory)
    os.makedirs(directory, exist_ok=True)
    if not os.path.isdir(directory):
        raise NotADirectoryError(f"output path is not a directory: {directory}")
    return directory


def main():
    os.umask(0o022)
    output_dir = resolve_output_dir()
    path = os.path.join(output_dir, "entry.txt")
    data = LINE.encode("utf-8")
    # Guard the gate: 1-100 UTF-8 characters, single line, no trailing
    # whitespace. Fail loudly instead of shipping an invalid entry.
    if not 1 <= len(LINE) <= 100:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-100")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if LINE != LINE.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    # Write atomically-ish: exact bytes, no trailing newline.
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
