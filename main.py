"""Write the entry text to the make.fun output folder."""

import os
import sys

TEXT = "I HAVE FOUND THE CAPS LOCK. YOUR FATHER HAS FOUND THE DOOR."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
