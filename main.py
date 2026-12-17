#!/usr/bin/env python3
"""One funny line: the umbrella's excuse for vanishing in the rain."""
import os
from pathlib import Path

LINE = (
    "Forgive me, I didn't vanish — I quit mid-storm when my ribs flipped "
    "inside out for the last time, left myself in a taxi, and got promoted "
    "to 'someone else's problem'; enjoy the rain, it's your shift now."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
