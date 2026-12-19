"""Entry for the make.fun pillow's alibi one-line bounty.

Writes the one funny line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set) and
prints it.
"""
import os
from pathlib import Path

LINE = "I didn't hold you hostage; I just kept whispering 'five more minutes' in your own voice."

assert 1 <= len(LINE) <= 160, "the line must fit the 160-character limit"

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
