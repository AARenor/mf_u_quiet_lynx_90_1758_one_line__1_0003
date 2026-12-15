"""Write the one-line make.fun entry to the output folder."""

import os
import sys
from pathlib import Path

TEXT = (
    "There are about forty snails on the path outside and I am not "
    "the kind of man who overtakes."
)


def output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output."""
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        chosen = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        chosen = os.environ["OUTPUT_DIR"]
    else:
        chosen = "/output"
    return Path(chosen)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
