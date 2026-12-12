"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping: one-line entry.

The router itself talking: the neighbour's microwave, too many devices,
one bar — a confession that turns into a threat, in the Wi-Fi's own voice.
"""

import os

LINE = "I didn't drop you — the neighbour's microwave declared war at 2 a.m., and with 14 devices begging, I chose violence: one bar, no mercy."

MAX_CHARS = 200

OUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
