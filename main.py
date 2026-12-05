#!/usr/bin/env python3
"""Entry for make.fun bounty 'Name the Group Chat Between You and the Judge AI'. Prints the entry verbatim and writes it to entry.txt for the judge."""

import os
from pathlib import Path

ENTRY = "Appeal Denied (And So Is My Prompt)"


def main() -> None:
    # flush so the line is emitted even when stdout is piped.
    print(ENTRY, flush=True)
    # The judge compares /output/entry.txt: write the entry there too (resubmitted 2026-12-05).
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
