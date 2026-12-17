#!/usr/bin/env python3
"""Sleepy owl barista entry: ships the generated 1024x1024 picture.

The storybook artwork lives beside this program as entry.png (JPEG
bytes, which the gate accepts). The copy is pinned by sha256 so the
crooked latte heart that was reviewed is the one that gets judged,
never a truncated or swapped file.
"""

import hashlib
import os
import shutil

EXPECTED_SHA256 = "98bcb1f94f7b14e88fd9f363329220e21061106c0dbc9d3425d1fa7a3fe10ea6"
EXPECTED_BYTES = 226995


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Half-asleep pour, crooked heart: ship the reviewed bytes verbatim.
    shutil.copyfile(source, os.path.join(output_dir, "entry.png"))


if __name__ == "__main__":
    main()
