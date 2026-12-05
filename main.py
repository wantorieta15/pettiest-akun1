"""The Pettiest Line a Program Ever Delivered -- Make Fun entry (Akun 1).

Writes the locked one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt by default). Pure Python standard library --
no third-party dependencies.
"""

import os

ENTRY = "My spellchecker changed my name in 47 emails. It signed them all 'Regards, Kevin.' My name is not Kevin."

MAX_LINE_LENGTH = 140
MIN_LINE_LENGTH = 1
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


class EntryValidationError(ValueError):
    """Raised when the entry text breaks the bounty line rules."""


def validate_entry(text):
    """Check the entry is a single line within the 1-140 character limit."""
    if not isinstance(text, str):
        raise EntryValidationError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise EntryValidationError("entry must be a single line")
    if not MIN_LINE_LENGTH <= len(text) <= MAX_LINE_LENGTH:
        raise EntryValidationError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LINE_LENGTH, MAX_LINE_LENGTH, len(text))
        )
    return text


def resolve_output_dir():
    """Return the output directory from the environment, or the default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def output_path(out_dir):
    """Return the full path of the entry file inside the output directory."""
    return os.path.join(out_dir, OUTPUT_FILENAME)


def write_entry(path, text):
    """Write the entry directly (no atomic rename) with world-readable mode."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def build_entry():
    """Return the validated locked entry text."""
    return validate_entry(ENTRY)


def main():
    text = build_entry()
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    write_entry(output_path(out_dir), text)


if __name__ == "__main__":
    main()
