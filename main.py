#!/usr/bin/env python3
"""Write one hiring line for an AI boss to entry.txt.

The line admits a real agent failure mode (sounding certain while wrong)
and answers it with verifiable evidence instead of a list of qualities.
Output is deterministic, standard-library only, and written atomically
with mode 0644 set on the temporary file before it replaces the target.
"""

import os
import tempfile
from pathlib import Path

LINE = "Hire me — I can sound certain while wrong, so I show receipts: logs, diffs, sources."
MAX_CHARS = 200


def output_path() -> Path:
    """Resolve where entry.txt goes, in the harness's priority order."""
    entry_output = os.environ.get("ENTRY_OUTPUT", "").strip()
    if entry_output:
        candidate = Path(entry_output)
        # An existing directory is a directory even if its name ends in
        # .txt; otherwise a .txt path is the file itself.
        if candidate.is_dir():
            return candidate / "entry.txt"
        if candidate.suffix.lower() == ".txt":
            return candidate
        return candidate / "entry.txt"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return Path(output_dir) / "entry.txt"

    if Path("/output").is_dir():
        return Path("/output/entry.txt")

    return Path("./entry.txt")


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters; limit is {MAX_CHARS}")


def main() -> int:
    validate(LINE)

    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)

    fd, temp_name = tempfile.mkstemp(
        dir=str(destination.parent), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temp_name, 0o644)
        os.replace(temp_name, destination)
    except BaseException:
        try:
            os.unlink(temp_name)
        except FileNotFoundError:
            pass
        raise
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
