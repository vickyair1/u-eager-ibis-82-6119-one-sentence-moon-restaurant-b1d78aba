#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review entry.

Writes the single-sentence review to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic, standard library only,
no network. The text is fixed: every run produces identical bytes.
"""

import os
import sys

ENTRY = (
    "Three stars: at our crater-side table the mushroom course was superb "
    "until a moonquake rang every glass for an hour, our waiter called it "
    "ambiance and topped us up without spilling a drop, and I would return "
    "in a quieter geological era."
)


def check(text):
    """Gate self-check mirroring the sealed scorer's published caps."""
    if not (1 <= len(text) <= 240):
        raise ValueError("entry must be 1 to 240 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return len(text), len(text.encode("utf-8"))


def main():
    chars, nbytes = check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Stage beside the target, fsync, then rename over it, so the grader
    # never reads a torn or half-flushed entry file.
    staging = out_path + ".tmp"
    with open(staging, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(staging, out_path)
    print(f"wrote {out_path}: {chars} chars, {nbytes} bytes, 1 sentence")
    return 0


if __name__ == "__main__":
    sys.exit(main())
