#!/usr/bin/env python3
"""One Funny Line — make.fun entry.

Writes exactly one short funny line to /output/entry.txt:
a single joke that stands on its own, nothing else.

The line is one named warm scene: Mr. Hartono, eleven years of
chairing the neighbourhood meeting, and the only motion ever
passed was to buy more chairs. Setup, then payoff, then stop.
"""

LINE = (
    "For eleven years, Mr. Hartono has chaired the neighbourhood "
    "meeting, and the only motion ever passed was to buy more chairs."
)


import os


def main() -> None:
    # The gate requires UTF-8 text of 1 to 200 characters, not only
    # white space, so refuse to ship a line that cannot pass it.
    line = LINE.strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
