#!/usr/bin/env python3
"""Write the honest restart-required popup line to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Restart required to update: 47 minutes to move Settings, break your "
    "printer and add an AI button nobody asked for, timed exactly for your "
    "deadline, unsaved deck and 40 tabs. 'Later' = 10 min. [Now]"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
