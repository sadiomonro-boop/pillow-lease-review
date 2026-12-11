"""Write this dog's one-line Yelp review of its owner.

The whole entry is the single line below: a rating, one household
grievance only this dog could file, and the reason it stays.
"""

import os
import sys

LINE = (
    "4/5: My name is the Wi-Fi password, changed monthly like I leaked "
    "it to the neighbour's cat; still, he sleeps diagonal so I keep "
    "the pillow. Would renew."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def check(line):
    """Refuse anything the gate would refuse, before writing."""
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line is {len(line)} characters, need 1-199")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")  # raises if it cannot be UTF-8 text
    return line


def output_path(argv):
    """Default to the harness path; allow a local test override."""
    if len(argv) > 2:
        raise ValueError("usage: main.py [output-path]")
    if len(argv) == 2:
        return argv[1]
    return os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)


def main(argv=None):
    argv = sys.argv if argv is None else argv
    line = check(LINE)
    path = output_path(argv)
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the file is exactly the review, so its
    # byte count (the tie-break) carries nothing extra.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    size = len(line.encode("utf-8"))
    print(f"wrote {len(line)} characters ({size} bytes) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
