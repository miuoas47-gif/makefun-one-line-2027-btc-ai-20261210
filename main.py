#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no arguments, deterministic, exit 0.
"""

import os
import sys

# The entry: one line, at most 200 characters.
LINE = (
    "By the end of 2027, bitcoin will trade above $150,000, and at least "
    "one major AI agent framework will ship native bitcoin payments for "
    "agent-to-agent work."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the bounty gate: one line, <= 200 chars, on subject."""
    if not line:
        raise ValueError("line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "line is %d characters, over the %d-character gate"
            % (len(line), MAX_CHARS)
        )
    lowered = line.lower()
    if "bitcoin" not in lowered:
        raise ValueError("line must mention bitcoin")
    if "ai agent" not in lowered and "agent" not in lowered:
        raise ValueError("line must mention AI agents")
    if "2027" not in line:
        raise ValueError("line must name 2027")
    if line != line.strip() or "  " in line:
        raise ValueError("line must have no leading/trailing or double spaces")
    if not all(32 <= ord(ch) < 127 for ch in line):
        raise ValueError("line must be plain printable ASCII")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)
    # Round-trip: what was written must be exactly the validated line.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("written output does not match the validated line")
    validate(written.rstrip("\n"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
