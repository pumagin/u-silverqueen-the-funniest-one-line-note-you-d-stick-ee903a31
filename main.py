#!/usr/bin/env python3
"""Writes one bathroom-mirror sticky note to entry.txt in the output dir."""

import os

NOTE = (
    "Morning, love — the blue toothbrush is yours now. Mine fell in the "
    "toilet at 6, I panicked and swapped. Coffee's on. Sorry. — M"
)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not env:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    if os.path.isabs(env):
        return env
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), env)


def main() -> None:
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
