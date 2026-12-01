#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun bounty entry.

Writes the one-line pitch to /output/entry.txt. Deterministic: no
network, no randomness, no environment input. The gate allows 1 to 199
characters, so the guard below enforces 199, not 200.
"""

from pathlib import Path

LINE = "Buy this cube, melt it into a pond, charge the colony admission — you're not buying ice, you're buying the only waterfront property on this iceberg."

if __name__ == "__main__":
    if not 1 <= len(LINE) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if LINE != LINE.strip():
        raise ValueError("entry must have no leading/trailing whitespace")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")
