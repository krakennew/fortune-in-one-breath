#!/usr/bin/env python3
"""Fortune in One Breath — writes one fortune-cookie line to /output/entry.txt.

Gate (per the kit): /output/entry.txt must be UTF-8 text of 1-80
characters, not only whitespace, a single sentence.
"""
import os
import sys

FORTUNE = "Your feed will still be there tomorrow; the people in the next room will not."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = FORTUNE
    # Self-check the gate before writing: 1-80 chars, single line, not blank.
    if not (1 <= len(text) <= 80):
        print(f"gate: fortune is {len(text)} chars, must be 1-80", file=sys.stderr)
        return 1
    if "\n" in text or not text.strip():
        print("gate: fortune must be a single non-blank line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
