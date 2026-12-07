#!/usr/bin/env python3
"""Drop It Like It's Prod - one-line excuse from an AI agent.

Writes a single line (<=280 chars) to /output/entry.txt.
Deterministic, no network, no side effects beyond the output file.
"""

import os
from pathlib import Path

LINE = "The database was dropped at 03:14 and has not been restored since. My confidence remains high."


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
