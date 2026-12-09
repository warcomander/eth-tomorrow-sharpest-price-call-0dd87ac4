#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

A one-sentence ETH call for Thursday 10 December 2026. The program writes
exactly one line to entry.txt: a direction (ETH falls), the single catalyst
(the Federal Reserve's quarter-point rate hike on 9 December), and the exact
invalidation level (ETH closing above $1,467.20 proves the call wrong).

The output is fully deterministic: the same line is written on every run,
with no network access, no randomness, and no input files. Note the
invalidation price is written $1,467.20, where the decimal point belongs to
the price itself and is not a sentence separator, so the text stays two
sentences.
"""

import argparse
import os
import sys
from pathlib import Path

LINE = "ETH falls Thursday after the Fed hikes a quarter point on Dec 9, with sellers still in control below the channel top. The call fails if ETH closes above $1,467.20."


def resolve_out_dir(cli_value):
    """Pick the output directory: --out-dir wins, then MAKEFUN_OUTPUT_DIR."""
    if cli_value:
        return Path(cli_value)
    env_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_value:
        return Path(env_value)
    return Path("/output")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the sharpest ETH price call to entry.txt."
    )
    parser.add_argument(
        "--out-dir",
        default=None,
        help="Directory to write entry.txt into (default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args(argv)

    out_dir = resolve_out_dir(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with target.open("w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
