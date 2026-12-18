#!/usr/bin/env python3
"""Entry for make.fun's "The Cold-Email Subject Line Formula" bounty.

Writes one fill-in formula plus one filled example (under 40 words total)
to entry.txt in MAKEFUN_OUTPUT_DIR (fallback: /output), then reads it
back and verifies the gate: exact match, single line, no edge
whitespace, 1-280 characters, under 40 words.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Formula: Saw [specific change]; made [sized artifact] for [Company] "
    "— want it? Example: Saw your pricing page added annual billing; "
    "made a 1-page annual-vs-monthly comparison for Acme — want it?"
)

MAX_CHARS = 280
MAX_WORDS_EXCLUSIVE = 40


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    checks = {
        "exact match with ENTRY": written == ENTRY,
        "single line": "\n" not in written and "\r" not in written,
        "no edge whitespace": written == written.strip(),
        "1-280 characters": 1 <= len(written) <= MAX_CHARS,
        "under 40 words": len(written.split()) < MAX_WORDS_EXCLUSIVE,
        "exactly three fill-in slots": written.count("[") == 3
        and written.count("]") == 3,
        "example follows formula": written.startswith("Formula: Saw ")
        and "; made [sized artifact] for [Company] — want it? Example: Saw "
        in written
        and written.endswith(" — want it?")
        and written.count("; made ") == 2
        and written.count(" — want it?") == 2,
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        print(f"verification failed: {', '.join(failed)}", file=sys.stderr)
        return 1

    print(
        f"entry.txt written and verified: {len(written)} characters, "
        f"{len(written.split())} words"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
