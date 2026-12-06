"""friday-ship-lie-off: the most convincing lie a developer tells themselves
right before shipping on a Friday.

The lie stacks three classic self-deceptions in one breath — "only one
line", "the tests passed on the second run" (the first run failed and
nobody mentions it), and the time-travel dodge of handing the fallout to
Monday-me, a completely different person who definitely signed up for
this. It reads exactly like a release-day chat message from a tired
shipper talking themselves into pressing deploy.

The program writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). It is deterministic: every run writes the
same bytes. Standard library only, no network, no input.
"""

import os
from pathlib import Path

ENTRY = "Friday deploy? Relax \u2014 I only changed one line, the tests passed on the second run, and if it breaks, Monday-me can deal with it."

MAX_CHARS = 140


def entry_text() -> str:
    """Return the entry, refusing anything outside the gate's limits."""
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one clean, non-empty line")
    return ENTRY


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    text = entry_text()
    # No trailing newline: the gate counts every character.
    out.write_text(text, encoding="utf-8")
    # Read back and verify the round trip: what the grader reads must be
    # exactly the validated line, byte for byte.
    if out.read_text(encoding="utf-8") != text:
        raise RuntimeError("round-trip check failed: entry.txt differs")


if __name__ == "__main__":
    main()
