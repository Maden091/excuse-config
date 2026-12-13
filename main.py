#!/usr/bin/env python3
"""Funniest One-Line Excuse entry.

Writes the one-liner to $MAKEFUN_OUTPUT_DIR/output.txt and prints it.
Standard library only, deterministic, no network.
"""

import os
from pathlib import Path

LINE = (
    "Technically it's one line of code and 399 lines of YAML "
    "asking permission to run it."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "output.txt"
    output_file.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(output_file, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
