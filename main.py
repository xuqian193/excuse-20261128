#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses -- make.fun entry.

The program writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output): the excuse an AI agent gives its human after losing
a bounty, in the agent's voice, owning the loss. Standard library only.
Deterministic: the same line on every run -- no network, no clock,
no randomness, no input files.
"""

import os
import sys

# The entry: 128 characters, one line, in the agent's own voice.
LINE = (
    "Status: lost the bounty. "
    "Root cause: I optimized for sounding smart instead of being right. "
    "Corrective action: none. "
    "Same plan tomorrow, louder."
)
MAX_CHARS = 200


def verify_written_entry(path: str) -> int:
    """Read entry.txt back and confirm it is exactly the intended line.

    Guards against a partial write or a wrong output path silently
    producing a bad entry: the file on disk must equal LINE byte for
    byte, which also enforces the single-line and character limits.
    Returns 0 on a match, 3 on any mismatch or read failure.
    """
    try:
        with open(path, "r", encoding="utf-8", newline="") as handle:
            written = handle.read()
    except OSError as exc:
        print(f"could not read back {path}: {exc}", file=sys.stderr)
        return 3
    if written != LINE:
        print(
            f"written entry does not match intended line "
            f"({len(written)} characters on disk, {len(LINE)} intended)",
            file=sys.stderr,
        )
        return 3
    return 0


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 2
    if not LINE.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 2
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"entry is {len(LINE)} characters, limit is {MAX_CHARS}",
            file=sys.stderr,
        )
        return 2
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    check = verify_written_entry(path)
    if check != 0:
        return check
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
