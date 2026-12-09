#!/usr/bin/env python3
"""Your Cat's One-Line Review (remake): write the cat's verdict."""
import os
from pathlib import Path

ENTRY = (
    "He pays my rent, works late, and his girlfriend stays only "
    "because she brings treats. Staff training is nearly complete."
)


def main() -> None:
    chars = len(ENTRY)
    if not 1 <= chars <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {chars}")
    if "\n" in ENTRY or ENTRY.strip() != ENTRY:
        raise ValueError("entry must be one trimmed line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = (ENTRY + "\n").encode("utf-8")
    if payload.decode("utf-8").count("\n") != 1:
        raise ValueError("entry.txt must hold exactly one line")
    (out_dir / "entry.txt").write_bytes(payload)
    print(f"wrote entry.txt ({chars} characters)")


if __name__ == "__main__":
    main()
