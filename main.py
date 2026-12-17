# SPDX-License-Identifier: MIT
"""Explain your job to grandma in one line: the shop diary reader."""
# Grandma never met a dashboard, but she kept a shop diary for years.
# A data analyst reads that diary: every sale, every quiet Tuesday.
# Then the analyst tells the owner what to bake before it goes stale.
# Forecasting is just grandma's memory, written down and counted.
# One sentence is enough because the diary does the explaining.
# No jargon survives contact with a grandmother and a stale cake.
# Yesterday's diary page decides tomorrow's oven, as grandma knew.
import os
from pathlib import Path
TEXT = (
    "Grandma, I'm a data analyst: I read the shop's diary of every "
    "sale and tell the owner which cakes to bake before they go stale."
)
def main():
    assert len(TEXT.split()) <= 25 and TEXT.count(".") == 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
