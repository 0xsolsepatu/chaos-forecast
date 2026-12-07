#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.

Writes exactly one forecast line to /output/entry.txt.
The line is a fixed string: the forecast is the entry, and the program's job
is to deliver it byte-for-byte, every run, with nothing added.
"""

import os

LINE = (
    "In 2027 the supermarket shelf holds one loaf, priced twice a day, "
    "and the cashier apologises before you even ask."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
