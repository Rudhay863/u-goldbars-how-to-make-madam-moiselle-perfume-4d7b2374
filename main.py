#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun bounty entry.

Writes one short DIY recipe (an original 'inspired by' recreation from the
public scent notes — the commercial formula is proprietary) to
/output/entry.txt. Deterministic: the same text on every run.
"""

import os

ENTRY = (
    "Madam Moiselle DIY homage: 100ml alcohol, orange15, "
    "mandarin10, bergamot8, orange blossom6; heart Turkish rose8, jasmine6, "
    "ylang ylang4, mimosa4; warm base patchouli6, white musk5, vanilla5, "
    "vetiver4, tonka3, opoponax2. Macerate 4wks, shake daily, filter. "
    "Patch-test; avoid eyes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
