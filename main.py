"""Entry for make.fun's "Monday, Reviewed in One Line" bounty.

Writes the funniest one-line review of my Monday, under 200
characters, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
from pathlib import Path

ENTRY = "Monday gets one star: it showed up uninvited, ate my weekend, and had the nerve to bring a meeting about meetings."

def main() -> None:
    # The gate wants one line of 1-200 characters, nothing else.
    assert 1 <= len(ENTRY) < 200 and "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
