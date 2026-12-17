# SPDX-License-Identifier: MIT
"""Explain your job to grandma: data analyst as the shop's diary reader."""
# Grandma trusts a diary more than a dashboard, so the job wears an apron.
# The stale-cake deadline gives grandma a laugh and the job a reason.
# Every grandmother understands a shop diary better than a dashboard.
# Baking before stale is forecasting with flour on its hands.
# One sentence, one job, one cake: nothing here needs a glossary.
# Yesterday's sales decide tomorrow's oven, which grandma already knew.
# The diary is the database; the stale cake is the deadline.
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
