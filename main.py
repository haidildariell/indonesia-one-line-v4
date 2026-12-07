"""Indonesia in One Line - make.fun entry writer.

Writes the single-line entry text to /output/entry.txt (UTF-8).
The output path can be overridden with argv[1] for local testing.
"""

import os
import sys

ENTRY = (
    "In Raja Ampat, the wooden pier smells of diesel and cloves, and when "
    "you slip in, parrotfish crunch coral so loudly you feel it in your "
    "jaw; back on deck, a blacktip's fin cuts a silver seam across the "
    "channel."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 280


def get_entry():
    """Return the exact entry text."""
    return ENTRY


def check_length(text):
    """Enforce the 1-280 character limit."""
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError("entry must be between 1 and 280 characters")


def check_single_line(text):
    """Enforce that the entry contains no line breaks."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def validate_entry(text):
    """Enforce that the entry is a single line of 1-280 characters."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    check_length(text)
    check_single_line(text)
    return text


def write_entry(text, output_path):
    """Create the output folder if needed, then write text + newline."""
    output_dir = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


def main(argv):
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    text = validate_entry(get_entry())
    write_entry(text, output_path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
