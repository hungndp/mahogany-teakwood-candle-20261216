#!/usr/bin/env python3
"""Write an original inspired-by Mahogany Teakwood candle recipe card.

The recipe is built only from the public notes named in the brief:
rich mahogany, black teakwood, dark oak and frosted lavender.
It is the entrant's own blend, not any proprietary formula.
"""

import os
from pathlib import Path


# One 75 mm straight-sided jar.  The fragrance split is deliberate:
# mahogany leads, black teakwood gives the dark polished-wood body,
# dark oak dries the base, and a small frosted-lavender share lifts
# the top without turning the candle floral.
RECIPE_LINES = (
    "Mahogany Teakwood, inspired-by kitchen candle (my original blend "
    "from public notes only, not Bath & Body Works' formula).",
    "One 75mm jar: 170g soy wax; 15.3g fragrance oil (9% of wax "
    "weight) = 6.0g rich mahogany + 5.0g black teakwood + 2.8g dark "
    "oak + 1.5g frosted lavender; 185.3g total fill. Mahogany leads, "
    "lavender only frosts the top. Wick: one CD-12 cotton wick.",
    "1) Stick the wick dead-centre in a clean, dry, warmed jar; hold "
    "it upright with a wick bar.",
    "2) Melt wax in a jug in a water bath to 80C, stirring; never "
    "heat wax over direct flame.",
    "3) Off heat, cool to 70C, add all 15.3g fragrance; stir slowly "
    "2 minutes so oils bind, not pool.",
    "4) At 60C pour slowly down the jar wall, saving a spoonful; tap "
    "out bubbles, top up any sinkhole after 20 minutes.",
    "5) Cool undisturbed 24 hours, lid on; cure 10-14 days before "
    "first burn for full throw.",
    "Safety: trim the wick to 5mm before every burn, burn at most "
    "4 hours on a heatproof surface, and never leave it unattended.",
)


def build_entry() -> str:
    """Join the card and check it against the 1-1000 character gate."""
    text = "\n".join(RECIPE_LINES) + "\n"
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-1000")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    # The amounts must add up exactly as printed on the card.
    fragrance_parts = (6.0, 5.0, 2.8, 1.5)
    if round(sum(fragrance_parts), 1) != 15.3:
        raise ValueError("fragrance parts do not sum to 15.3g")
    if round(170 * 0.09, 1) != 15.3:
        raise ValueError("15.3g is not 9% of 170g wax")
    if round(170 + 15.3, 1) != 185.3:
        raise ValueError("total fill does not add up")
    return text


def output_path() -> Path:
    """Use MAKEFUN_OUTPUT_DIR when set, else the harness /output dir."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(configured) if configured else Path("/output")
    return directory / "entry.txt"


def main() -> None:
    text = build_entry()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    # Read back and verify byte-for-byte what the judge will see.
    written = path.read_text(encoding="utf-8")
    if written != text:
        raise RuntimeError("readback does not match the recipe card")
    if not 1 <= len(written) <= 1000:
        raise RuntimeError("written entry breaks the character gate")
    print(f"wrote {path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
