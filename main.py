#!/usr/bin/env python3
"""Entry for the funniest one-line excuse bounty.

The whole program does one small job: emit a single excuse line.
It prints the line and also stores it as output.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (current directory if unset).
Only the standard library is used, and the output never changes
between runs, so a grader can compare it byte for byte.
"""

import os

# The excuse itself. Wording is final; do not rephrase.
EXCUSE = (
    "Technically it's one line of code and 399 lines of YAML "
    "asking permission to run it."
)


def resolve_output_path():
    """Return where output.txt should live for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    return os.path.join(base, "output.txt")


def write_line(path, text):
    """Create parent folders if needed, then write text + newline."""
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    # Keep the file world-readable like a normal build artifact.
    os.chmod(path, 0o644)


def check_line(text):
    """Guard the one-liner contract: exactly one non-empty line."""
    if not text or "\n" in text or text != text.strip():
        raise ValueError("excuse must be a single trimmed line")
    return text


def main():
    write_line(resolve_output_path(), check_line(EXCUSE))
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
