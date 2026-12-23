#!/usr/bin/env python3
"""Funniest excuse for wearing pajamas all day.

Writes one line (1-200 characters) to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
"""
import os
from pathlib import Path

LINE = (
    "my only clean jeans have been sitting in the washer since 9 "
    "and i'm not wearing the pair with toothpaste on the knee again, "
    "i do have some standards"
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1-200")
    if "\n" in LINE:
        raise SystemExit("entry has to stay one line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
