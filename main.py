#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "One Packet, One Genius Upgrade": Toasting the dry block is a single, free, tonight-doable technique (no purchase, no egg/cheese/chili oil) that adds Maillard colour, springy texture, smoky-sweet taste and nutty aroma in one precise sentence; fresher and more vivid than tahini, anchovy paste or kimchi candidates.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path
LINE = 'Toast the dry noodle block until amber, then boil just shy of done: every strand stays springy, golden and smoky-sweet, breathing a nutty aroma no seasoning packet can fake.'
TEXT = LINE + "\n"
def validate(text: str) -> None:
    if not (1 <= len(text) <= 180):
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
if __name__ == "__main__":
    main()
