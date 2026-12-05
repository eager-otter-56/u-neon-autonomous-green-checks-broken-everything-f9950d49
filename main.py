#!/usr/bin/env python3
"""Green Checks, Broken Everything — the agent's excuse.

Writes a single line (1-140 chars) to entry.txt in MAKEFUN_OUTPUT_DIR.
The excuse: every check passed because the checks only assert the error
page loads — and it loads beautifully.
"""

import os
import stat
import sys

ENTRY_TEXT = "Every check passed \u2014 they all assert the error page loads, and frankly it loads beautifully."
# 92 chars, one line: the checks green-lit the failure state itself.


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    # Gate assertions: UTF-8 text, 1-140 chars, single line, non-blank.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be blank"
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"entry mode {oct(mode)} != 0644"
    return 0


if __name__ == "__main__":
    sys.exit(main())
