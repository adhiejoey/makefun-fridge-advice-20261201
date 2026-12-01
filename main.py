"""Your Fridge's Worst Advice - entry copier (Python 3.13 stdlib only).

Reads the judged one-liner from entry.txt in the repo root, checks it
against the house gate (UTF-8 text, 1 to 280 characters, not only
whitespace), and writes it byte-identical to
$MAKEFUN_OUTPUT_DIR/entry.txt. No network, no reads outside the repo.
"""

import os
import sys
from pathlib import Path

ENTRY_FILE = "entry.txt"
OUTPUT_FILE = "entry.txt"
MAX_ENTRY_LENGTH = 280


def validate_entry(text: str) -> str | None:
    """Return a specific error message if text fails the house gate.

    The gate: UTF-8 text of 1 to MAX_ENTRY_LENGTH characters, not only
    whitespace. Returns None when the text passes.
    """
    if not text:
        return "entry is empty (gate needs 1 to 280 characters)"
    if len(text) > MAX_ENTRY_LENGTH:
        return (
            f"entry is {len(text)} characters, over the "
            f"{MAX_ENTRY_LENGTH}-character gate"
        )
    if not text.strip():
        return "entry is only whitespace (gate needs visible text)"
    return None


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / ENTRY_FILE
    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"error: {ENTRY_FILE} not found in {repo_root}", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print(f"error: {ENTRY_FILE} is not valid UTF-8", file=sys.stderr)
        return 1
    gate_error = validate_entry(text)
    if gate_error is not None:
        print(f"error: {gate_error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(out_dir) / OUTPUT_FILE
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(text.encode("utf-8"))
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
