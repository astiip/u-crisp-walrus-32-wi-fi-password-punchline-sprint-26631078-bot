"""One-line Wi-Fi password joke for the make.fun sprint.

The program stitches the setup to its snap with an em dash, then drops
the single finished line into /output/entry.txt for the sealed scorer.
"""

import os

SETUP = "We hid the Wi-Fi password so well that even the router forgot it"
SNAP = "now the whole house runs on one bar of spite."
# The dash is U+2014, three bytes in UTF-8, counted inside the 114 bytes.
DASH = "\u2014"


def assemble():
    """Join setup and snap into the one punchline, no extra words."""
    return SETUP + " " + DASH + " " + SNAP


def guard(line):
    """The gate only accepts one clean line of 1 to 140 characters."""
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single clean line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters")
    return line


def main():
    line = guard(assemble())
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
