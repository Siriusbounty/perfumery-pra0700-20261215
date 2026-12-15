#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the Kitchen Perfumery entry text to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "La Vie-inspired kitchen perfume, 50 g batch. Weigh: perfumer's alcohol 40.0 g; "
    "blackcurrant oil 1.2 g; pear oil 1.0 g; iris oil 0.8 g; jasmine oil 1.0 g; "
    "orange blossom oil 0.8 g; praline accord 1.9 g; vanilla extract 2.1 g; "
    "patchouli oil 0.5 g; tonka oil 0.7 g. Total 50.0 g (20% fragrance load). "
    "Stir praline, vanilla, patchouli and tonka into the alcohol until clear, "
    "add iris, jasmine and orange blossom, cap and macerate in a dark cupboard "
    "14 days, shaking daily. Only then stir in the blackcurrant and pear so the "
    "bright top stays fresh; rest 2 days and decant into a clean spray bottle. "
    "Patch-test one drop on the inner elbow and wait 24 h before wearing; stop "
    "if it itches or reddens."
)


def main() -> None:
    """Create the output directory and write entry.txt inside it."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
