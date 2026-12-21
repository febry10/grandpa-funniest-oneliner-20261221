"""Grandpa's Funniest One-Liner — make.fun entry.

Writes one short line of comedy, the funniest text a grandpa would send,
to /output/entry.txt. The line is a fixed, hand-written original (not
generated at run time): one concrete detail, deadpan, authentic grandpa
voice — a hearing aid in backwards and an argument with the toaster.
"""

import os

LINE = (
    "I put my hearing aid in backwards this morning and spent an hour "
    "arguing with the toaster. The toaster won."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
