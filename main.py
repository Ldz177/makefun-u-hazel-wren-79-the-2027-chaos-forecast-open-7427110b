#!/usr/bin/env python3
"""make.fun entry: The 2027 Chaos Forecast Open.

Writes a single original one-line forecast of how chaotic the 2027
economic crisis will be to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: no randomness, no time, no network, no outside reads.
"""

import os

ENTRY = (
    "By June 2027 a dozen eggs costs $14, and the woman at the empty "
    "shelf laughs, 'Guess the chickens went on strike too.'"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
