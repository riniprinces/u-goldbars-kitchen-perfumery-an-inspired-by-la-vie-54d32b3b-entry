#!/usr/bin/env python3
"""La Vie Kitchen - DIY perfume inspired by La Vie Est Belle.

Original blend from public notes only (blackcurrant + pear top;
iris, jasmine, orange blossom heart; praline, vanilla, patchouli,
tonka base), never the proprietary formula. Builds the recipe from
the table below, proves the batch totals 50.00 g with every amount
weighable on a 0.01 g scale, checks the 1-800 UTF-8 character gate,
and writes /output/entry.txt (or $OUTPUT_PATH). Stdlib only.
"""

import os
import sys
from decimal import Decimal
from pathlib import Path

# Concentrate 9.50 g in 50.00 g, ~19% parfum strength. Praline leads
# the gourmand base; vanilla and tonka sweeten, patchouli grounds.
# Iris stays low - potent, powdery, and dear. Pear outruns the tart
# blackcurrant so the opening reads bright, not sour.
TABLE = [
    ("Top", "blackcurrant bud absolute", "0.50"),
    ("Top", "pear accord", "1.00"),
    ("Heart", "iris butter", "0.40"),
    ("Heart", "jasmine absolute", "1.20"),
    ("Heart", "orange blossom absolute", "0.90"),
    ("Base", "praline accord", "2.00"),
    ("Base", "vanilla absolute", "1.50"),
    ("Base", "patchouli oil", "0.80"),
    ("Base", "tonka bean absolute", "1.20"),
]
CARRIER_NAME, CARRIER_GRAMS = "Perfumer's alcohol", Decimal("40.50")
TARGET = Decimal("50.00")

OPENING = (
    "La Vie Kitchen - inspired-by original, public notes only, not "
    "the proprietary formula. 50.00g, ~19% concentrate."
)
STEPS = (
    "Method: tare a glass bottle on a 0.01g scale; weigh base, heart, "
    "then top; swirl 1 minute. Add alcohol, cap, shake. Macerate "
    "sealed in the dark 3-4 weeks, shaking daily week one. Rest "
    "2 days, coffee-filter into a spray bottle: bright pear-"
    "blackcurrant over powdery iris-jasmine, warm praline-vanilla "
    "beneath."
)
CLOSING = (
    "Safety: patch-test a drop inside the elbow, wait 24 hours "
    "before wearing; stop if irritated."
)


def rows():
    """Yield (phase, material, Decimal grams) for the concentrate."""
    for phase, material, grams in TABLE:
        yield phase, material, Decimal(grams)


def render_phase(phase):
    parts = [f"{m} {g:.2f}g" for p, m, g in rows() if p == phase]
    if not parts:
        raise ValueError(f"no ingredients for phase {phase}")
    return phase + ": " + ", ".join(parts) + "."


def recipe_text():
    concentrate = sum(g for _, _, g in rows())
    total = concentrate + CARRIER_GRAMS
    if total != TARGET:
        raise ValueError(f"batch totals {total}g, expected {TARGET}g")
    for _, material, grams in rows():
        if grams <= 0 or -grams.as_tuple().exponent > 2:
            raise ValueError(f"{material} {grams}g not weighable to 0.01g")
    body = [
        OPENING,
        "",
        render_phase("Top"),
        render_phase("Heart"),
        render_phase("Base"),
        f"{CARRIER_NAME} {CARRIER_GRAMS:.2f}g. Total {total:.2f}g.",
        "",
        STEPS,
        "",
        CLOSING,
    ]
    return "\n".join(body)


def enforce_gate(text):
    if not text.strip() or not 1 <= len(text) <= 800:
        raise ValueError(f"gate fail: {len(text)} chars (need 1-800)")
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def main():
    text = enforce_gate(recipe_text())
    target = Path(os.getenv("OUTPUT_PATH") or "/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(f"OK {len(text)} chars -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
