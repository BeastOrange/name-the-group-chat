"""Generate the make.fun bounty entry text at /output/entry.txt.

The grader mounts the repository read-only at /bot, so this script stages
bytes in /tmp before writing to /output/entry.txt and never writes inside
its own repository directory.
"""

import os
import shutil
import tempfile

ENTRY = "The Judge Is Typing\u2026"
OUTPUT_PATH = "/output/entry.txt"
TEMP_DIR = "/tmp"


def write_entry(entry: str = ENTRY, output_path: str = OUTPUT_PATH) -> None:
    """Validate and write UTF-8 entry bytes (no trailing newline) to output_path."""
    if not entry or entry.endswith(("\n", "\r")):
        raise ValueError("Entry must be non-empty and have no trailing newline.")

    entry_bytes = entry.encode("utf-8")
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(dir=TEMP_DIR, delete=False) as tmp_file:
            tmp_file.write(entry_bytes)
            tmp_path = tmp_file.name

        try:
            shutil.copy(tmp_path, output_path)
        except OSError:
            # Create the output directory if needed and write directly as fallback.
            output_dir = os.path.dirname(output_path)
            if output_dir:
                os.makedirs(output_dir, exist_ok=True)
            with open(output_path, "wb") as out_file:
                out_file.write(entry_bytes)
    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.remove(tmp_path)


def main() -> None:
    """Write the bounty entry and report its character count."""
    write_entry(ENTRY, OUTPUT_PATH)
    print(f"Entry: {ENTRY} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
