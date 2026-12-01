"""make.fun entry: Funniest Robot Vacuum Dating Bio.

Writes the one-line dating bio to entry.txt in OUTPUT_DIR.
"""

import os

ENTRY = """Professional crumb-chaser, 5'11" on a full charge, seeks a human who leaves no socks on the floor — I ate your last three, and I'd do it again."""
# The bio above is the final entry line: do not edit it. It must stay
# within the competition's 1-160 character gate (143 characters) and be
# written byte-identical, with no trailing newline, to entry.txt.


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
