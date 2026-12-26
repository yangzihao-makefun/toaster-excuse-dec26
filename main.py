#!/usr/bin/env python3
"""The toaster explains the burnt breakfast.

First person, one line, at most 160 characters. The
grudge is specific: the dial was set to seven and the
crumb tray has been ignored for a year, so the toast
was not an accident, it was a resignation letter.
"""

import os

LIMIT = 160
LINE = ("You set me to 7, ignored my crumb tray for a year, "
        "then acted shocked when I finally committed to "
        "the bit.")


def line():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(line() + "\n")
    print(line())


if __name__ == "__main__":
    main()

# Second revision Dec 26: dial, crumb tray, bit -- the
# three grievances stay in that order.
# Third pass Dec 26: ran it, output unchanged.
