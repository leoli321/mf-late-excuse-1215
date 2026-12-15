#!/usr/bin/env python3
"""mf-late-excuse-1215

The funniest one-line excuse for being late.

Writes a single short, believable, dry one-line excuse - the line a real
person would actually text a boss, teacher, friend or partner when they
are running behind - to /output/entry.txt.

Deterministic: the same line every run. Stdlib only.
"""

import os

# The one line we would actually send when running 10 minutes behind.
# Two beats: the apology, then the dry story. "kiosk" is specific and
# everyday; "and it won." is the short, warm, not-mean punchline.
EXCUSE = "Sorry I'm late. I was in the middle of a long argument with the self-checkout kiosk, and it won."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
CHAR_CAP = 140


def main() -> None:
    line = EXCUSE.strip()
    assert len(line) == len(EXCUSE), "line must stay a single line"
    assert 1 <= len(line) <= CHAR_CAP, f"line must be 1-{CHAR_CAP} chars, is {len(line)}"

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(line)


if __name__ == "__main__":
    main()
