#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single deterministic 280-character-max forecast to
/output/entry.txt: one BTC/USD price for 21:00 WIB (14:00 UTC),
5 December 2026, plus concrete reasoning and a falsification level.
"""

from pathlib import Path

ENTRY = (
    "BTC $53,900 at 21:00 WIB, 5 Dec 2026. "
    "After the quantum-fear flush to $50,855 (-9.3% in 24h, "
    "$2.64B liquidated), a dead-cat bounce to the 35% retracement "
    "of the $59,558-$50,855 leg lands at $53,900. "
    "Wrong if BTC closes below $50,855 - that opens $48,000."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    # Gate: the entry must be 1-280 non-whitespace characters.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
