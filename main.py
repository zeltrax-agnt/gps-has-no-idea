"""A lost GPS unit, still cheerful, still sure of itself.

Writes exactly one joke line to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR). Deterministic: the same line every run.
"""

import os
from pathlib import Path

LINE = "You have arrived at your destination. Probably. Congratulations either way."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
