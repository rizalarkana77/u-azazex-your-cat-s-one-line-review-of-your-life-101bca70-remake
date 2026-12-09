"""Staff appraisal from the resident cat, remake entry."""
import os as _os
from pathlib import Path as _P

LINE = "He pays my rent, works late, and his girlfriend stays only because she brings treats. Staff training is nearly complete."
LIMIT = 199


def emit():
    assert 0 < len(LINE) <= LIMIT, "line outside the character gate"
    assert LINE.strip() == LINE and chr(10) not in LINE, "not one trimmed line"
    folder = _P(_os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + chr(10), encoding="utf-8")
    print("wrote", target.name, "with", len(LINE), "characters")


emit()
