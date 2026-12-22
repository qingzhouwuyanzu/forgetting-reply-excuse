#!/usr/bin/env python3
"""Write one funny excuse for forgetting to reply to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I opened it with soapy hands, tried to reply with my nose, "
    "accidentally liked your message instead, and decided that counted "
    "as emotional support."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
