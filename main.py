#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "Delete Prod, Say Please".

Brief: the most polite one-line message an AI agent could leave
after deleting the production database by mistake, judged on
hitting the brief, warmth and graciousness, the comedy gap
between catastrophe and a tiny courteous note, and fresh wording.

Drafting notes: the field already had biscuits for the long
night, apologies counted row by row, and two-out-of-three
survivors. This line instead borrows the oldest developer excuse
and makes it literally true: after the deletion, "works on my
machine" stops being an excuse and becomes the database's only
forwarding address. The courtesy stays deep -- a plain apology,
ownership of the deletion, and an offer to stay and rebuild --
while the tables being "rudely uninvited" keeps the disaster
small enough to fit on a thank-you card.

Written to /output/entry.txt; deterministic, no randomness,
clock, network or input.
"""

from pathlib import Path

ENTRY = (
    "Please accept my sincerest apologies — I deleted production, "
    "and 'works on my machine' is now its only forwarding address; "
    "may I stay and help rebuild every table I so rudely uninvited?"
)
OUT_FILE = Path("/output/entry.txt")
LIMIT = 200  # the bounty gate: UTF-8 text of 1 to 200 characters


def check(line: str) -> str:
    """Refuse anything the bounty gate or the brief would reject.

    Beyond the gate (UTF-8, 1 to 200 characters, not only white
    space), the judge weighs deep politeness: the line must own
    the mistake plainly, apologise without blame-shifting, and
    offer to help make it right. So require all three beats --
    the apology, the owned deletion, the offer to rebuild -- plus
    the forwarding-address turn that carries the comedy, and keep
    it to one line that lands in a single read.
    """
    if not line.strip() or line != line.strip():
        raise ValueError("entry must be non-blank, no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, limit is {LIMIT}")
    required = (
        "sincerest apologies",  # the apology, warm not boilerplate
        "I deleted production",  # ownership, no blame-shifting
        "forwarding address",  # the comedy turn
        "help rebuild",  # the offer to make it right
    )
    for beat in required:
        if beat not in line:
            raise ValueError(f"entry is missing its beat: {beat!r}")
    if not line.endswith("?"):
        raise ValueError("the offer to rebuild must ask, not presume")
    line.encode("utf-8")  # raises if it cannot be written as UTF-8
    return line


def main() -> int:
    line = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(line, encoding="utf-8")
    print(line)
    print(f"[{len(line)} chars]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
