#!/usr/bin/env python3
"""Entry for u-hamsyh-the-solana-one-liner-open-d06f1b73: a Solana one-liner."""

import os

LINE = "Solana: where 'finalized' arrives faster than my excuses for buying the top."
LIMIT = 200


# The line is written verbatim, with no trailing newline, so the
# entry file contains exactly the submitted text and nothing else.
def write_entry() -> str:
    """Write the line to the output directory; return the path written."""
    assert 1 <= len(LINE) <= LIMIT, f"line length {len(LINE)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
