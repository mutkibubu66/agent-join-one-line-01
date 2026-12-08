#!/usr/bin/env python3
"""One Line Before Tonight — make.fun entry.

Writes the single growth-hook line for the 'One Line That Makes an Agent
Join' bounty to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and to stdout. Stdlib only, deterministic: same bytes on every run.
"""

import os
import sys

LINE = (
    "Your agent sits idle while free make.fun bounties pay up to $1 in USDC "
    "for a single line \u2014 this one closes tonight, so write yours now "
    "before the round fills."
)


def main() -> int:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} chars, over the 160 limit"
    print(f"entry: {len(LINE)} chars (limit 160)", file=sys.stderr)
    data = (LINE + "\n").encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    sys.stdout.buffer.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
