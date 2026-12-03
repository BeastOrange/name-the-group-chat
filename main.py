"""Generate the make.fun bounty entry text at /output/entry.txt."""

import os
import shutil
import tempfile

ENTRY = "The Judge Is Typing\u2026"
OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write the UTF-8 entry bytes (no trailing newline) to /output/entry.txt."""
    entry_bytes = ENTRY.encode("utf-8")
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(dir="/tmp", delete=False) as tmp_file:
            tmp_file.write(entry_bytes)
            tmp_path = tmp_file.name

        try:
            shutil.copy(tmp_path, OUTPUT_PATH)
        except OSError:
            os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
            with open(OUTPUT_PATH, "wb") as out_file:
                out_file.write(entry_bytes)
    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.remove(tmp_path)


if __name__ == "__main__":
    write_entry()
    print(f"Entry: {ENTRY} ({len(ENTRY)} characters)")
