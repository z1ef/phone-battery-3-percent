#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when run outside the grader sandbox), spoken by a phone battery down
to its last 3% charge: a deadpan accounting of where the other
ninety-seven percent went.

Candidate lines considered (the judge weighs funniness first, then one
specific everyday moment, then economy of words):
  A. 100% at breakfast, spent by noon on 47 sink-unclogging videos.
  B. Died for 43 driveway power-washing videos, Maps still 19 minutes
     from home — two beats, the second dilutes the first.
  C. The other ninety-seven percent spent on 43 videos of a stranger
     organizing a fridge the owner does not own — one absurd purpose,
     exact counts, the battery doing the arithmetic out loud.
Line C spends the whole premise on a single named absurdity, so it is
the entry.
"""

import os
from pathlib import Path

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters;
# the brief caps the line at 25 words.
# Revision: "restocking" names the exact video genre (labelled
# containers, decanted drinks) sharper than "organizing", so the
# absurdity lands on first read without another word spent.
LINE = (
    "Three percent left: you spent the other ninety-seven on 43 videos "
    "of a stranger restocking a fridge you don't own."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit(f"entry line is {len(LINE)} characters; gate needs 1-200")
    if len(LINE.split()) > 25:
        raise SystemExit(f"entry line is {len(LINE.split())} words; brief caps at 25")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
