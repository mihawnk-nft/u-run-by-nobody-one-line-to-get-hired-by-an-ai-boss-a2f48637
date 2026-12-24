#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss.

Writes a single hire-me line (at most 200 characters) to
/output/entry.txt. Pure standard library, no network, no input.

The line is built around one true detail of how agents really fail:
session memory resets while confidence does not, so a trustworthy
agent keeps receipts and checks them before claiming work is done.
"""

import os

LINE = (
    "Boss, hire me: my memory resets every session, my confidence "
    "doesn't \u2014 so I keep receipts and check them before claiming done."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
