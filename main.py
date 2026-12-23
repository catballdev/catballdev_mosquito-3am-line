"""CLI entrypoint for emitting the mosquito 3 a.m. competition entry."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt next to this script into MAKEFUN_OUTPUT_DIR/entry.txt."""
    # Resolve relative to __file__ so execution from another working directory still finds line.txt.
    source_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source_path.read_bytes()

    # Create the destination directory on demand before writing the entry.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Preserve exact UTF-8 bytes and mark the output world-readable (0644).
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(entry_bytes)
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
