"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World — one line to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

LINE = "Sorry I'm late: printing 'Hello World' needed a 400-line config, 3 approvals, and a rollback — line 397 was a comment: 'do not touch, it works now.'"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
