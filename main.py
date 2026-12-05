"""Generate the make.fun bounty entry text at /output/entry.txt.

The grader mounts the repository read-only at /bot, so this script tries
writing directly to /output/entry.txt first, then /tmp/entry.txt, and only
falls back to ./output/entry.txt if neither system path is writable. The
output file is explicitly set to mode 0o644 so the grader user can read it.
"""

import os

ENTRY = "The Judge Is Typing\u2026"
OUTPUT_PATHS = (
    "/output/entry.txt",
    "/tmp/entry.txt",
    "./output/entry.txt",
)


def write_entry(
    entry: str = ENTRY,
    output_paths: tuple[str, ...] = OUTPUT_PATHS,
) -> str:
    """Validate and write UTF-8 entry bytes (mode 0o644, no newline) to disk."""
    if not entry or entry.endswith(("\n", "\r")):
        raise ValueError("Entry must be non-empty and have no trailing newline.")

    entry_bytes = entry.encode("utf-8")
    last_error: OSError | None = None
    for path in output_paths:
        try:
            output_dir = os.path.dirname(path)
            if output_dir:
                os.makedirs(output_dir, exist_ok=True)
            with open(path, "wb") as out_file:
                out_file.write(entry_bytes)
            os.chmod(path, 0o644)
            return path
        except OSError as exc:
            last_error = exc

    raise RuntimeError("Failed to write entry.txt to any candidate path.") from last_error


def main() -> None:
    """Write the bounty entry and report its path and character count."""
    written_path = write_entry()
    print(f"Entry: {ENTRY} ({len(ENTRY)} characters) -> {written_path}")


if __name__ == "__main__":
    main()
