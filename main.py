"""Bathroom-mirror note entry for make.fun.

Writes the pinned one-line note to /output/entry.txt with no
trailing newline, after validating it against the bounty rules:
1-140 characters, UTF-8, a single line.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Morning, gorgeous. You snored, stole the duvet, and still get "
    "your coffee first - that's not love, that's Stockholm syndrome."
)

MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(entry):
    """Raise ValueError if the entry breaks the bounty rules."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(entry))
        )
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8")
    return entry


def main():
    entry = validate(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(entry.encode("utf-8"))
    raw = output_path.read_bytes()
    if raw != entry.encode("utf-8") or raw.endswith(b"\n"):
        print("read-back mismatch: %r" % raw, file=sys.stderr)
        return 1
    print(
        "wrote %d chars (%d bytes, no trailing newline) to %s"
        % (len(entry), len(raw), output_path)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
