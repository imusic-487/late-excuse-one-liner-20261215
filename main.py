"""One-line entry: the funniest reason I am running late today.

Writes a single sentence to entry.txt in the output directory.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

LINE = (
    "My toddler hid my shoes in her toy oven this morning and charged "
    "me three imaginary cookies to get them back."
)


def output_path() -> Path:
    """Return where entry.txt should be written."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def write_entry() -> Path:
    """Write the line to entry.txt, falling back to ./output on OSError."""
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        target = Path("output") / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
