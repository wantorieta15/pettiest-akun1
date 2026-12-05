"""The Pettiest Line a Program Ever Delivered -- Make Fun entry (Akun 1).

Writes the locked one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt by default). Pure Python standard library --
no third-party dependencies.
"""

import os

ENTRY = "My spellchecker changed my name in 47 emails. It signed them all 'Regards, Kevin.' My name is not Kevin."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
