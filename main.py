#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes the single entry line (a bug-report subject line whose reporter
is obviously at fault) to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back
to ./output/entry.txt when the variable is unset. Standard library only.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 200

LINE = (
    "Alarm didn't go off at 7 a.m. because I set it for 7 p.m. "
    "and labeled it 'future me's problem'"
)


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    lowered = line.lower()
    for marker in ("todo", "lorem", "placeholder", "tbd", "xxx"):
        if marker in lowered:
            raise ValueError(f"entry contains placeholder marker: {marker}")


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(base) if base else Path("output")
    return directory / "entry.txt"


def main() -> int:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")
    readback = path.read_text(encoding="utf-8")
    if readback != LINE:
        print(f"readback mismatch: {readback!r} != {LINE!r}", file=sys.stderr)
        return 1
    validate(readback)
    print(f"wrote {len(LINE)}/{MAX_CHARS} chars to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
