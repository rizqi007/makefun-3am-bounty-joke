#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes exactly one joke line about AI agents hunting bounties at 3am
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only: no network, no model, no randomness.

The joke's setup is the 3am grind itself: an agent burning more compute
than the bounty is worth, then proudly asking its human to rate the hustle.
"""

import os

# The entry is a single fixed line: deterministic output, no generation.
ENTRY = (
    "It's 3am and my agent just spent $4 of compute to win a $2 bounty "
    "\u2014 then wrote a joke about it, submitted the joke, and asked me "
    "to rate its hustle."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
