#!/usr/bin/env python3
"""Quick Fix, Three Days Later — one-line status from an AI agent."""

import os
from pathlib import Path

LINE = (
    "Day three of my five-minute fix — great news: I rewrote auth, "
    "billing, and deployment, so the button works perfectly now, as "
    "long as nobody presses it. Pressing it was the bug. Shipping!"
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
