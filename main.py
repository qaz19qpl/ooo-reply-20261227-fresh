#!/usr/bin/env python3
"""Write one out-of-office reply for New Year's Day to /output/entry.txt.

The joke: the calendar has rolled over, but the person has not. The
"new me" of the resolutions has not clocked in, the "old me" has
already left, and the sender's email is left waiting to find out
which version turns up tomorrow. One sentence, no champagne.
"""

import os
import sys

# The single sentence this entry sets as its auto-reply.
REPLY = (
    "I'm out of office for New Year's Day: the new me hasn't clocked "
    "in yet, the old me has left the building, and your email gets "
    "whichever of us shows up tomorrow."
)


def check(reply):
    """Refuse anything the gate would reject: one line, 1-280 chars."""
    if not reply.strip():
        raise ValueError("reply is empty")
    if "\n" in reply:
        raise ValueError("reply must be a single line")
    if len(reply) > 280:
        raise ValueError("reply is longer than 280 characters")
    if reply.count(".") != 1 or not reply.endswith("."):
        raise ValueError("reply must be exactly one sentence")
    return reply


def main():
    reply = check(REPLY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(reply + "\n")
    # Read it back: what the judge sees must be the checked sentence.
    with open(out_path, encoding="utf-8") as handle:
        written = handle.read().strip()
    if written != reply:
        raise ValueError("entry.txt does not match the checked reply")
    print(reply)
    print(f"wrote {len(reply)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
