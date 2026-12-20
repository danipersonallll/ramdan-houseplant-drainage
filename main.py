#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

Writes one line to entry.txt in the output directory.
The plant has heard itself described to guests as low maintenance
often enough to know the difference between that and being forgotten.
"""
import os
from pathlib import Path

TEXT = (
    "You tell guests I'm 'low maintenance.' I am dying slowly in a pot "
    "with no drainage hole, which is not the same thing."
)
MAX_CHARS = 160


def main() -> None:
    text = TEXT.strip()
    assert 0 < len(text) <= MAX_CHARS, len(text)
    assert "\n" not in text
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
