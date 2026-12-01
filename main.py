import os
from pathlib import Path

setup = "If someone knocks after midnight, just open the door — "
punch = "burglars respect confidence."

target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(setup + punch, encoding="utf-8")
