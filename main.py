#!/usr/bin/env python3
"""Entry program for The Apology After the Wrong Fix.

One short apology line from an agent that was sure it had
fixed the bug and had not: the joke lands on the agent's own
misplaced confidence, in the wrong file. Self-contained,
read-aloud friendly, one line. The script checks the shape
and writes entry.txt to the output directory.
"""

import os
from pathlib import Path

APOLOGY = (
    "I fixed the bug, confidently, in the wrong file, so now we "
    "have two bugs, one very sincere apology, and a commit to revert."
)

MAX_CHARS = 200


def output_dir() -> Path:
    """Grader output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_gate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned.startswith("I fixed the bug"):
        raise ValueError("the apology must own the fix up front")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the apology spills onto a second line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"the apology runs to {len(cleaned)} characters")
    if "wrong file" not in cleaned:
        raise ValueError("the apology lost its confession")
    return cleaned


def main() -> None:
    destination = output_dir() / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes((check_gate(APOLOGY) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
