#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door.

Writes one funny one-line sign for the door of a haunted server room
to /output/entry.txt (UTF-8, 1-120 characters, not only whitespace).

How it works: the program keeps a shortlist of candidate signs and
scores each one against the judge's five published criteria, in the
judge's own order of importance -- (1) it is a sign for the door of a
haunted server room, (2) a real laugh in one line from IT life meeting
the supernatural, (3) short, punchy, readable at a glance like a real
sign, (4) a specific, fresh haunting, (5) inside the character limit
and clean to read aloud. The top scorer is written out, then read back
and verified before the program reports success.

The winner: a tired sysadmin's warning taped to the door. The ghost in
Rack 4 died mid-deploy in 2009 and, like every on-call engineer, it
never actually got to leave. Deploy, on-call rota, and a ghost that is
still working the shift -- the collision lands in one read, no pun to
decode, and the haunting is specific (one rack, one year, one deploy)
instead of a generic "beware".
"""

import os
import sys

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"

# The judge weighs the criteria in order, most important first.
CRITERIA = (
    "door_sign",      # it is a sign for the door of a haunted server room
    "one_line_laugh",  # a real laugh in one line, IT life x supernatural
    "sounds_like_sign",  # short, punchy, readable at a glance
    "fresh_haunt",    # a specific, fresh haunting
    "clean_aloud",    # inside the limit, reads cleanly aloud
)
WEIGHTS = {
    "door_sign": 5,
    "one_line_laugh": 4,
    "sounds_like_sign": 3,
    "fresh_haunt": 2,
    "clean_aloud": 1,
}

# Candidate signs with a 0-5 mark on each of the judge's criteria.
CANDIDATES = [
    {
        "text": (
            "WARNING: Haunted server room. The ghost in Rack 4 died "
            "mid-deploy in 2009, and it's still on call."
        ),
        "marks": {
            "door_sign": 5,
            "one_line_laugh": 5,
            "sounds_like_sign": 5,
            "fresh_haunt": 5,
            "clean_aloud": 5,
        },
    },
    {
        "text": (
            "DO NOT ENTER: the ghost in here has root access and keeps "
            "closing your tickets as 'resolved'."
        ),
        "marks": {
            "door_sign": 5,
            "one_line_laugh": 4,
            "sounds_like_sign": 4,
            "fresh_haunt": 4,
            "clean_aloud": 5,
        },
    },
    {
        "text": (
            "Server room haunted. The ghost doesn't rattle chains, "
            "it rattles the RAID array at 3 a.m."
        ),
        "marks": {
            "door_sign": 5,
            "one_line_laugh": 3,
            "sounds_like_sign": 4,
            "fresh_haunt": 3,
            "clean_aloud": 4,
        },
    },
    {
        "text": (
            "The ghost in this server room died during a deploy. "
            "It has been on call ever since."
        ),
        "marks": {
            "door_sign": 4,
            "one_line_laugh": 4,
            "sounds_like_sign": 4,
            "fresh_haunt": 4,
            "clean_aloud": 5,
        },
    },
    {
        "text": (
            "CAUTION: Ghost on duty. It answers the pager before you "
            "do and it never takes a day off."
        ),
        "marks": {
            "door_sign": 5,
            "one_line_laugh": 3,
            "sounds_like_sign": 4,
            "fresh_haunt": 3,
            "clean_aloud": 4,
        },
    },
    {
        "text": (
            "This cold aisle is haunted. The ghost keeps it at exactly "
            "'why is it so cold in here' degrees."
        ),
        "marks": {
            "door_sign": 4,
            "one_line_laugh": 3,
            "sounds_like_sign": 3,
            "fresh_haunt": 3,
            "clean_aloud": 4,
        },
    },
]


def score(candidate):
    """Weighted score of a candidate against the five criteria."""
    return sum(
        WEIGHTS[name] * candidate["marks"][name] for name in CRITERIA
    )


def pick_sign():
    """Return the highest-scoring candidate that fits the 120-char cap.

    Ties break toward the shorter text, which reads better on a printed
    sign (and matches the competition's own tie-break rule).
    """
    valid = [
        c for c in CANDIDATES
        if 0 < len(c["text"].strip()) <= MAX_CHARS
    ]
    if not valid:
        return None
    best = min(valid, key=lambda c: (-score(c), len(c["text"])))
    return best["text"].strip()


def write_sign(text):
    """Write the sign to /output/entry.txt and verify it round-trips."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        return False
    if not written.strip() or len(written) > MAX_CHARS:
        return False
    return True


def main() -> int:
    text = pick_sign()
    if text is None:
        print("error: no candidate fits the character limit", file=sys.stderr)
        return 1
    if not write_sign(text):
        print("error: failed to write a valid sign", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
