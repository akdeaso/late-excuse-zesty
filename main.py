#!/usr/bin/env python3
"""Write the one-line late excuse to entry.txt.

The excuse starts from an ordinary appointment everyone knows, then the
consequence turns absurd in a single beat: a thirty-third tooth (adults
have thirty-two) that apparently needs a proper introduction before
anyone is allowed to leave. One event, one concrete number, one turn.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my dentist counted a thirty-third tooth "
    "and insisted we all meet it properly before anyone left."
)


def main() -> None:
    text = EXCUSE.strip()
    if not (1 <= len(text) <= 160):
        raise ValueError(f"excuse must be 1-160 characters, got {len(text)}")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("excuse must be a single line with no control characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be a single sentence")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(text + "\n", encoding="utf-8")

    written = out_file.read_text(encoding="utf-8")
    if written != text + "\n":
        raise ValueError("entry.txt read-back does not match the excuse")


if __name__ == "__main__":
    main()
