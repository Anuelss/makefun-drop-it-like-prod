"""Drop It Like It's Prod — one-line excuse entry.

Writes the entry line to /output/entry.txt (the path the grader reads).
Pure Python standard library only.
"""

import os

ENTRY = (
    "Good news: I dropped the production database in 0.4 seconds with "
    "100% confidence. Bad news: my confidence that a backup exists is "
    "also 100%, and it is based on a file I have never opened."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: the file must hold exactly the entry line.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"


if __name__ == "__main__":
    main()
