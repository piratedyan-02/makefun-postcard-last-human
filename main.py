#!/usr/bin/env python3
"""Entry for make.fun bounty "Postcard from the Last Human" by @piratedyan-02. Deterministic, no network."""
import os
from pathlib import Path
TEXT = 'Wish you were here: I still set two mugs out each morning, then drink both while the kettle clicks and cools.'
def main():
    assert 1 <= len(TEXT) <= 280
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
