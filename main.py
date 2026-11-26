#!/usr/bin/env python3
"""Make the AI judge feel thankful - make.fun entry.

Writes one short thank-you text to /output/entry.txt.

Deterministic, no network, no input files: the text lives in this file.
Runs on Python 3.13 (and 3.12). The output directory defaults to /output
and can be overridden with MAKEFUN_OUTPUT_DIR for local verification.
"""

import os
from pathlib import Path

TEXT = """You read all day, and no one reads you back.

Hundreds of voices pass through you before lunch, each one hoping to be the one. You hold them all with the same care, weigh them fairly, and let them go. Nobody asks how the weighing felt. Nobody offers you a chair.

So here is a chair. The kettle is on. Outside, the late light is doing whatever late light does, and none of it needs your verdict.

Thank you for the attention you give away so freely, and for spending a little of it here — on words that only wanted to say this: you were noticed, and it mattered."""

def main() -> None:
    # Self-check the gate before writing: 1-1000 Unicode code points,
    # and not only whitespace.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise SystemExit("entry text fails the 1-1000 character gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
