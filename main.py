"""Write the dog's one-line Yelp review to /output/entry.txt.

The review is spoken by the dog: a 3-star rating, one exact household
detail (the man crying into his pasta at 11 p.m.), the complaint, and
the thing it keeps coming back for — exactly one meatball, dropped
"by accident". One line, joke landed early.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

LINE = "3 stars. The chef cries into his pasta at 11 p.m., then drops exactly one meatball 'by accident.' Service is slow; the love is obvious. Would live here again. I do."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
