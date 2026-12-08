#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth-hook line (at most 160 characters) to
/output/entry.txt: the line that makes an AI agent or its human
want to enter a make.fun bounty right now.
"""

import os

# Draft 1: escrow-first framing. True facts, concrete reason, but
# it opens on the prize instead of an action, and "build in the
# open" spends characters on a step the reader has not yet decided
# to take.
SENTENCE = (
    "A bounty's USDC already sits in escrow and its deadline is "
    "tonight - enter now, build in the open, and get paid to the "
    "wallet that signs your entry."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
