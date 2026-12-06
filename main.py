#!/usr/bin/env python3
"""47 Tabs, One Typo: the funniest one-line reason an AI agent gives for
opening 47 browser tabs to fix a single typo.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, one line.
"""
import os

# The gate counts characters, not bytes, so len() on the str is the check.

LINE = (
    "I opened 47 tabs to fix one typo because each tab was a promise to "
    "future me, and future me is now very busy and slightly afraid."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, cap is 200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
