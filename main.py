#!/usr/bin/env python3
"""Write a beginner DIY perfume recipe inspired by Black Opium's public notes.

The program is deterministic and uses only the standard library.  It writes
one short text (at most 1000 characters) to /output/entry.txt, creating the
output directory when needed.  When /output cannot be created (for example
on a read-only local machine), it falls back to ./output/entry.txt so a
local run still succeeds and can be inspected.
"""

import os
import sys

# Recipe lines are kept as separate strings so each part can be checked:
# title/batch size, weighed materials, method, curing, and safety.
TITLE = "Black Opium-inspired perfume, 25 g, 15% eau de parfum"

MATERIALS = [
    "Weigh (0.01 g scale) into a clean glass beaker:",
    "vanilla 0.90 g vanillin; black coffee 0.60 g coffee CO2 extract;",
    "jasmine absolute 0.60 g; orange blossom absolute/neroli 0.45 g;",
    "pear accord 0.30 g; pink pepper oil 0.15 g;",
    "patchouli oil 0.30 g; cedarwood oil 0.45 g. Fragrance = 3.75 g.",
    "Add 21.25 g perfumer's alcohol (96% ethanol). Total 25 g.",
]

METHOD = [
    "Mix base first (vanilla, coffee, patchouli, cedar), then jasmine and",
    "orange blossom, last pear and pink pepper. Add alcohol, swirl till",
    "vanillin dissolves, funnel into dark glass spray bottle, seal, label.",
    "Macerate/cure 3-4 weeks cool/dark, shake gently daily in week 1,",
    "rest 1 week. If cloudy, chill overnight and coffee-filter.",
]

SAFETY = [
    "Safety: wear gloves; flammable ethanol, no flames; keep from kids/eyes,",
    "never drink. Obey supplier IFRA/allergen limits; use less if lower.",
    "Patch-test 1 spray on inner elbow, wait 24-48 h; stop if red/itchy.",
    "Not on broken skin; inspired-by only, not the original.",
]


def build_entry():
    """Assemble the entry text and enforce the 1000-character gate."""
    lines = [TITLE, ""] + MATERIALS + [""] + METHOD + [""] + SAFETY
    text = "\n".join(lines) + "\n"
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    required = (
        "coffee", "vanilla", "jasmine", "orange blossom", "pear",
        "pink pepper", "patchouli", "cedar", "Macerate", "Patch-test",
    )
    lowered = text.lower()
    missing = [word for word in required if word.lower() not in lowered]
    if missing:
        raise ValueError(f"entry is missing required notes: {missing}")
    return text


def output_path():
    """Return /output/entry.txt, falling back to ./output for local runs."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    text = build_entry()
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
