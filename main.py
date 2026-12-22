#!/usr/bin/env python3
"""Dehydrated Hat Rack, Day 25 -- one line from the Christmas tree itself.

Voice
-----
The speaker is not a narrator describing a tree; it is the tree, on
Christmas morning, filing the grievance it has been rehearsing all
December. That first-person weariness is the engine of the line: every
clause is something done *to* it or withheld *from* it, so the complaint
reads as testimony rather than decoration. The diction stays domestic
and put-upon -- held, watched, nobody's filled -- the vocabulary of a
household member who does the holding-up and never gets thanked.

Specificity
-----------
Generic trees complain about "ornaments". This one names its evidence:
a *crooked* star (not a shining one), held since a dated start,
December 1st, which quietly does the arithmetic of endurance for the
reader -- twenty-five days by Christmas morning, hence the title.
The cat stealing the tinsel is a witnessed petty crime, not an abstract
burden, and the unfilled water bowl is the one concrete act of care
the household owed it and skipped. Each detail is small, checkable,
and slightly unfair, which is exactly how real complaints accumulate.

Twist / comic timing
--------------------
The line is built as a three-beat escalation -- posture, theft,
neglect -- and then refuses the sentimental payoff. "Merry Christmas"
arrives as a greeting the tree has plainly not been given, and the
closing self-diagnosis demotes it from festive centrepiece to
furniture: a dehydrated hat rack, a thing that holds other people's
finery upright while drying out unnoticed. The em dash is the hinge:
everything before it is evidence, everything after it is the verdict,
delivered flat. Keeping the whole grievance to a single breath is the
timing -- no second line to soften the punchline.

Contract
--------
Standard library only. The entry is validated before anything is
written: exactly one line, non-empty once stripped, at most 200
characters. The validated line is written verbatim to
/output/entry.txt with no trailing newline, creating /output first
if the grader has not.
"""

import os
import sys

# The final line, fixed by the panel. Do not paraphrase: the crooked
# star, the thieving cat, and the dry bowl are load-bearing details,
# and the em dash before "Merry Christmas" carries the timing.
ENTRY = (
    "I've held this crooked star since December 1st, watched the cat "
    "steal my tinsel, and nobody's filled my water bowl\u2014Merry "
    "Christmas, I'm a dehydrated hat rack."
)

MAX_CHARS = 200
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(line: str) -> str:
    """Return `line` unchanged if it is a legal one-line entry.

    Legal means: a string, non-empty after stripping whitespace,
    containing no newline or carriage return (one line, literally),
    and at most MAX_CHARS characters long. Anything else raises
    ValueError so a broken entry fails loudly instead of shipping
    an invalid file to the scorer.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )
    return line


def main() -> int:
    """Validate the complaint and write it to /output/entry.txt.

    The file holds the line exactly as spoken -- no trailing newline,
    no extra framing -- because the judge reads the file as the line
    itself, and the tree has said precisely enough.
    """
    line = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
