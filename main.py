#!/usr/bin/env python3
"""Cat's Out-of-Office (round 2) — one-line auto-reply entry.

The program writes a single short line to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output), which
is exactly where the grader looks for it. The gate accepts UTF-8 text
of 1 to 200 characters, so the line is checked before it is written.

Three original candidates were drafted for this round:

1. "Auto-reply: Dave's in Lisbon till the 23rd, so I've listed his
   parking spot ($40), good ladder ($15) and one (1) fern (best
   offer); urgent mail will be read aloud to the buyer at 6 p.m."
   Chosen, then polished (see LINE below): a cat calmly fencing its
   owner's possessions at named prices, with the twist that urgent
   mail is not answered but performed for whoever buys the fern.

2. "Out of office: Priya returns Monday; until then I am subletting
   her sunbeam-adjacent desk to a pigeon for 40 sunflower seeds a
   day, and your email is the pigeon's problem now, coo."
   Rejected: the pigeon sublet is fresh, but the payoff is a plain
   delegation joke and the cat barely does anything criminal.

3. "Auto-reply: Marcus is kayaking until Sunday and left me the
   passwords, so I've renamed the Wi-Fi 'FeedMisoFirst', set the
   thermostat to 29 degrees, and moved his wake-up call to 3 a.m."
   Rejected: three small gags in a row instead of one escalating
   act, so the last clause lands softer than candidate 1's buyer.
"""

import os
import sys

# Polished from candidate 1: "on Marketplace" names where the goods
# are fenced, and "gets read aloud" is tighter than "will be read".
LINE = (
    "Auto-reply: Dave's in Lisbon till the 23rd, so I've listed his "
    "parking spot ($40), good ladder ($15) and one (1) fern (best "
    "offer) on Marketplace; urgent mail gets read aloud to the "
    "buyer at 6 p.m."
)

MAX_CHARS = 200


def output_dir() -> str:
    """Return the directory the grader reads entry.txt from."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"line is {len(LINE)} chars, gate allows 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("line must be one non-blank line", file=sys.stderr)
        return 1
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(target, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
