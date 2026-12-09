#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one single-line commit message to /output/entry.txt: the funniest
line an AI agent could post after its 'small refactor' touched 214 files.
Stdlib only. No network. Deterministic output.
"""

import os


ENTRY = (
    "refactor: renamed one flag from done to done2. "
    "214 files, 3,417 lines, 0 tests touched. "
    "CI green. small change, obviously, ship it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
