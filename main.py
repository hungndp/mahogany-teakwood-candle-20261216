"""Write the Mahogany Teakwood-inspired kitchen candle recipe card.

The blend below is an original inspired-by recipe built only from the
public notes (rich mahogany, black teakwood, dark oak, frosted
lavender); it is not any brand's proprietary formula. The card is
written to entry.txt inside MAKEFUN_OUTPUT_DIR, falling back to
/output when that variable is unset.
"""

import os

LINES = [
    "Mahogany Teakwood-inspired kitchen candle — my own blend from the public notes only, not the brand's formula.",
    "One 75mm jar: 180g container soy wax + 14.4g fragrance oil (8% of wax) = 5.5g rich mahogany, 4.5g black teakwood, 2.9g dark oak, 1.5g frosted lavender. Total fill 194.4g. One CD-12 wick. Woods carry it; lavender is just the cool edge, never soapy.",
    "1) Weigh the four oils into a small cup. Stick the wick centre of a clean, dry, warmed jar; hold it straight with two chopsticks.",
    "2) Melt wax in a heatproof jug in a pan of simmering water to 80C. No direct flame under wax.",
    "3) Off heat, cool to 70C, stir in the oils slowly for 2 full minutes.",
    "4) At 60C pour in a thin stream to 1cm below the rim, keeping a spoonful back. Tap the jar; fill any dip after 20 minutes.",
    "5) Leave 24 hours untouched, lid on, cure 10-14 days. Write the pour date on the base so you don't burn it early.",
    "Safety: trim to 5mm before each burn, max 4 hours on a heatproof saucer, never leave it lit alone.",
]

TEXT = "\n".join(LINES)

# Weighable amounts, checked so the card can never drift from its math:
# the four oils sum to the 8%-of-wax fragrance load, and wax + oil is
# the stated total fill.
WAX_G = 180.0
OILS_G = (5.5, 4.5, 2.9, 1.5)  # mahogany, teakwood, oak, lavender
assert abs(sum(OILS_G) - 14.4) < 1e-9
assert abs(sum(OILS_G) - 0.08 * WAX_G) < 1e-9
assert abs(WAX_G + sum(OILS_G) - 194.4) < 1e-9


def main():
    # Gate: the scorer accepts UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT.strip(), "recipe card must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    # Read back and verify the bytes on disk are the card we meant.
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == TEXT
    print(f"wrote {path}: {len(TEXT)} characters")


if __name__ == "__main__":
    main()
