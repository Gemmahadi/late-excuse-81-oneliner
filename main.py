#!/usr/bin/env python3
"""Write the locked one-line late excuse to /output/entry.txt.

Beats of the trio-locked line (Ren #3155 + Blue #3159, submit exactly):
  SETUP — "I was on time in my head": the claim of punctuality.
  TURN  — "my body just filed for an extension": the body, not the
          alarm or the traffic, is the one that asked for more time.
  PUNCH — the extension is a bureaucratic filing: lateness dressed
          up as paperwork, delivered deadpan instead of an apology.
"""

import os

SETUP = "I was on time in my head"
TURN = "my body just filed for an extension."

LINE = SETUP + " \u2014 " + TURN


def check_line(line):
    """Gate guard: exactly one line, 1-120 chars, not only whitespace."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 120, "entry must be 1-120 characters"
    assert line.strip(), "entry must not be only whitespace"
    return line


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(check_line(LINE))


if __name__ == "__main__":
    main()
