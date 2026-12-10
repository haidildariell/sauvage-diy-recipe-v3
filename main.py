"""Sauvage at Home: One DIY Recipe (v3).

Deterministic, standard-library only. Writes the entry text to
/output/entry.txt and validates the drop total and length.
"""

import os

INGREDIENT_NAMES = (
    "bergamot",
    "sichuan_pepper",
    "lavender",
    "star_anise",
    "nutmeg",
    "ambroxan_solution",
    "vanilla",
)
DROP_COUNTS = (60, 16, 28, 8, 4, 78, 6)
EXPECTED_DROPS = 200
MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"

SECTIONS = (
    "TOP: Calabrian bergamot FCF 60 drops (3.0 ml).",
    "HEART: Sichuan pepper tincture 16 drops (0.8 ml), lavender 40/42 28 drops (1.4 ml), star anise 8 drops (0.4 ml), nutmeg essential oil 4 drops (0.2 ml).",
    "BASE: ambroxan 20% solution 78 drops (3.9 ml), vanilla CO2 extract 6 drops (0.3 ml).",
    "Total concentrate 200 drops = 10.0 ml (20 drops = 1 ml).",
    "MIXING: ambroxan and vanilla first, then pepper, anise, nutmeg and lavender; bergamot last so the bright opening survives. Swirl 1 minute.",
    "MACERATION: seal the concentrate 14 days in a cool dark cupboard, shaking daily the first week.",
    "DILUTION: stir 5.0 ml concentrate into 20.0 ml perfumer's alcohol (95%) for 25 ml at exactly 20% - eau de parfum; rest 7 more days before wearing.",
    "SAFETY: patch test on the inner forearm, wait 24 hours; alcohol is flammable, keep from flames and heat; mix with ventilation; store upright in amber glass, dark and cool, away from children.",
)


def build_entry():
    return " ".join(SECTIONS)


def validate_entry(entry):
    """Check the drop total and the 1-1000 character entry limit."""
    assert len(INGREDIENT_NAMES) == len(DROP_COUNTS)
    total_drops = sum(DROP_COUNTS)
    assert total_drops == EXPECTED_DROPS, total_drops
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    return total_drops


def main():
    entry = build_entry()
    total_drops = validate_entry(entry)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)
    print(f"chars={len(entry)} drops={total_drops}")


if __name__ == "__main__":
    main()
