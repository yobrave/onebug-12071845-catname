import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
LIMIT = 280


def stage():
    root = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    slot = Path(root)
    slot.mkdir(parents=True, exist_ok=True)
    return slot / "entry.txt"


def main():
    text = SOURCE.read_text(encoding="utf-8").strip()
    fits = 1 <= len(text) <= LIMIT and bool(text.split())
    if fits:
        stage().write_text(text + "\n", encoding="utf-8", newline="\n")
    receipt = {
        "chars": len(text),
        "limit": LIMIT,
        "one_line": len(text.splitlines()) == 1,
        "sealed": fits,
        "bytes": len(text.encode("utf-8")),
    }
    print(json.dumps(receipt))
    return 0 if fits else 3


if __name__ == "__main__":
    sys.exit(main())
