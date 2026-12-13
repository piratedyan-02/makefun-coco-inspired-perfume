#!/usr/bin/env python3
"""Write one text entry to /output/entry.txt.

Entry for the make.fun bounty "The Coco Mademoiselle Copycat Perfume Recipe Contest" by @piratedyan-02.
Fixed and deterministic: same bytes every run.
"""
import os
from pathlib import Path

TEXT = "Citrus-Rose, After Hours — an original inspired-by blend (10 ml roller)\n\nYou need: a 10 ml glass roller bottle, jojoba oil, and essential/fragrance oils: sweet orange, bergamot (FCF), rose, jasmine, patchouli, vetiver, vanilla.\n\n1. Add to the bottle: 6 drops bergamot, 4 drops sweet orange (the bright Sicilian opening), 5 drops rose, 4 drops jasmine (the floral heart; a drop of lychee fragrance oil if you have it), then 3 drops patchouli, 2 drops vetiver, 3 drops vanilla (the warm, musky base).\n2. Top up with jojoba oil, cap, and roll gently between your palms — don't shake.\n3. Rest it in a dark drawer 5-7 days; the citrus softens and the rose-vanilla heart comes forward.\n4. Patch-test on your inner wrist first. Roll onto pulse points; it wears close and lasts 4-6 hours.\n\nToo sharp? Add 2 drops vanilla. Too sweet? One more drop of vetiver. That's the whole recipe — bright first, rosy second, warm last."

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
