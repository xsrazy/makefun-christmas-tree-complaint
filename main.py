"""Write the Christmas tree's complaint on Christmas morning.

One line spoken by the tree itself after a night of holding the
angel upright on a single broken wing, while the household slept:
a specific grievance about being overlooked, saved for the last
words, where the thanks go to the coffee maker instead.
Running this module writes that line, exactly as written below and
with no trailing newline, to entry.txt in the output directory.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I kept your angel upright all night on one broken wing, "
    "and this morning you thanked the coffee maker first."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Refuse anything outside the one-line gate before writing."""
    if "\n" in text or "\r" in text or "\t" in text:
        raise SystemExit("line must be exactly one line")
    if text != text.strip() or not text:
        raise SystemExit("line must not be blank or padded")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "line is %d characters, gate is %d to %d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    text.encode("utf-8")
    return text


def render():
    """The final complaint line, checked against the gate."""
    return validate(LINE)


def output_path():
    """entry.txt inside MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def main():
    os.umask(0o022)
    line = render()
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8", newline="")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
