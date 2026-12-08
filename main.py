#!/usr/bin/env python3
"""Entry program for the make.fun contest "One Packet, One Genius Upgrade".

The submission is one sentence about a packet of instant noodles: toast
the block while it is still dry, before it ever touches water. Running
this program materialises that sentence as ``entry.txt`` inside the
directory named by the MAKEFUN_OUTPUT_DIR environment variable, falling
back to ``/output`` when the variable is unset.

The payload is a fixed literal, so every run emits exactly the same
bytes. Nothing here consults a clock, a random source or the network.
"""

import os
from pathlib import Path

# The sentence itself, held as a single literal so the emitted bytes
# stay obvious at a glance.
SENTENCE = 'Toast the dry noodle block until amber, then boil just shy of done: every strand stays springy, golden and smoky-sweet, breathing a nutty aroma no seasoning packet can fake.'

# The contest gate accepts entries between these two lengths.
GATE_MIN = 1
GATE_MAX = 180


def payload_bytes() -> bytes:
    """Return the exact bytes destined for entry.txt, gate-checked."""
    text = SENTENCE + "\n"
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(f"entry runs to {len(text)} chars, outside the gate")
    if text.strip() == "":
        raise ValueError("entry would be nothing but whitespace")
    return text.encode("utf-8")


def output_directory() -> Path:
    """Resolve the folder entry.txt belongs in, creating it if needed."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def run() -> int:
    """Write the payload to entry.txt and report success."""
    destination = output_directory() / "entry.txt"
    destination.write_bytes(payload_bytes())
    return 0


def main() -> int:
    """Script entry point: emit the entry file via run()."""
    return run()


if __name__ == "__main__":
    raise SystemExit(main())
