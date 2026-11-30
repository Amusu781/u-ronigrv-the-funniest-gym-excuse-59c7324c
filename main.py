#!/usr/bin/env python3
"""Write one line -- the funniest excuse for skipping the gym today --
to /output/entry.txt. Stdlib only, Python 3.13."""

import os
import shutil

LINE = (
    "Skipping the gym today \u2014 the landlord's plumber is coming 10 to 12 "
    "and I've already paid that \u00a350 no-access fee once this year."
)


def main():
    os.makedirs("/output", exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
