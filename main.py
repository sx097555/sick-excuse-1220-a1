#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick — make.fun entry.

Writes exactly one line (1-160 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Can't come in today — I sneezed so hard my contact lens vanished "
    "behind my left eye, and now that eye sees every mistake in 4K."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
