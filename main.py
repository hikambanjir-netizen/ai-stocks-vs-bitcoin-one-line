#!/usr/bin/env python3
"""One sharp line calling AI stocks vs Bitcoin over the next 12 months.

Writes the entry line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os

LINE = (
    "Bitcoin will outperform AI stocks over the next 12 months: "
    "the AI race runs on borrowed money, and the one asset nobody "
    "can print collects the toll."
)


def check(line: str) -> str:
    """Hold the line to the gate: 1-180 chars, one line, both sides named."""
    assert 1 <= len(line) <= 180, len(line)
    assert "\n" not in line and line.strip() == line
    assert "AI stocks" in line and "Bitcoin" in line
    return line


def main() -> None:
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
