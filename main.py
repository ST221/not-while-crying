"""Writes a dying laptop's last words to entry.txt.

A deathbed confession: every update it ever promised was a nap behind a progress bar.
"""

import os
from pathlib import Path

MAX_CHARS = 120

LAST_WORDS = "Before I go, a confession: those updates never installed. I just showed you a progress bar and napped."


def problems(line: str) -> list[str]:
    """Lists what would disqualify the line; empty means it may be entered."""
    found = []
    if not 1 <= len(line) <= MAX_CHARS:
        found.append(f"{len(line)} characters, limit {MAX_CHARS}")
    if line != " ".join(line.split()):
        found.append("more than one line, or stray white space")
    return found


def main() -> None:
    found = problems(LAST_WORDS)
    if found:
        raise SystemExit("last words refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LAST_WORDS, encoding="utf-8")


if __name__ == "__main__":
    main()
