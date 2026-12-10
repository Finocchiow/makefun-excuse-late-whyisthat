"""Funniest One-Line Excuse for Being Late.

Finocchiow's locked final 139/200: a stranger's wedding, not a
procession, so being photographed, blessed and assigned a dance
partner all happen in one place he could not leave.
"""

import os

LINE = (
    "Sorry I'm late: I wandered into a stranger's wedding and "
    "couldn't leave until I'd been photographed, blessed, and "
    "assigned a dance partner."
)


def check(text):
    assert "\n" not in text
    assert 1 <= len(text) <= 200
    assert "stranger's wedding" in text
    assert text.endswith("dance partner.")
    return text


def main():
    line = check(LINE)
    here = os.path.dirname(os.path.abspath(__file__))
    folder = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
