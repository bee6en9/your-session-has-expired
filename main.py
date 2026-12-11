#!/usr/bin/env python3
"""Entry: rewrite the session-expired notice in a single line.

The judging harness runs this program and reads /output/entry.txt.
Locally (no /output mount) the file lands in ./output next to this
script so the result can be inspected by hand.
"""

from pathlib import Path

# The notice, rewritten. Short setup, then the flip: the safety net
# everyone counted on never existed. Punchline on the last word,
# nothing after it to soften the sting.
ENTRY_LINE = "Session expired. Autosave was a rumor."


def pick_output_dir() -> Path:
    """Prefer the harness mount, fall back to a local folder."""
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir
    return Path(__file__).resolve().parent / "output"


def emit_entry() -> Path:
    """Write the one line (plus trailing newline) and return its path."""
    # Brief guardrails: exactly one line, at most 199 UTF-8 characters.
    assert "\n" not in ENTRY_LINE, "entry must stay on one line"
    assert len(ENTRY_LINE.encode("utf-8")) <= 199, "entry over 199 chars"
    target_dir = pick_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    target_file.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    return target_file


if __name__ == "__main__":
    emit_entry()
