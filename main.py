"""Entry for make.fun bounty: Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest restart popup line to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output), then reads it back and verifies it
against the gate: UTF-8, one line, 1-199 characters including the newline,
and not whitespace only.
"""

import os
from pathlib import Path

ENTRY = (
    "Restart required: this update moves one icon two pixels left. "
    "Your 47-tab spreadsheet, unsaved since 2:14, will not be coming "
    "with us. [Restart now] [Lie to me again]"
)

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text: str) -> None:
    """Raise ValueError unless text satisfies the entry gate."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line without newline characters")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    total = len(text) + 1  # trailing newline counts toward the gate
    if not MIN_CHARS <= total <= MAX_CHARS:
        raise ValueError(
            f"entry length {total} (including newline) outside "
            f"{MIN_CHARS}-{MAX_CHARS} characters"
        )


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    payload = ENTRY + "\n"
    output_path.write_text(payload, encoding="utf-8")

    read_back = output_path.read_text(encoding="utf-8")
    if read_back != payload:
        raise ValueError("read-back verification failed: file content differs")
    validate(read_back.rstrip("\n"))
    if not MIN_CHARS <= len(read_back) <= MAX_CHARS:
        raise ValueError("read-back length outside gate")


if __name__ == "__main__":
    main()
