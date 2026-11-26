#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers (make.fun entry 268).

Writes a single fortune-cookie line for a software engineer to
/output/entry.txt. Pure standard library, fully deterministic:
the line is a constant, so every run produces identical output.
"""

import os

LINE = "Your lucky numbers are 200, 404, and 500. Only 200 is returning your calls."

MAX_CHARS = 120


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, "entry exceeds 120 characters: %d" % len(line)
    assert all(32 <= ord(c) < 127 for c in line), "entry must be plain ASCII text"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    print("chars: %d (max %d)" % (len(line), MAX_CHARS))
    print("wrote: %s" % out_path)


if __name__ == "__main__":
    main()
