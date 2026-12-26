#!/usr/bin/env python3
"""One Line You Say to Your Alarm Clock (make.fun entry).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 160
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The line is a half-asleep bargain in three beats: the demand (nine
more minutes, the real snooze interval), the trade goods (the shower
and breakfast he will skip), and the stake pushed onto tomorrow-me,
who can get up at six and hate them both. The 25 candidates and the
criterion-sliced head-to-head are in CANDIDATES.md.
"""

import os
import sys

MAX_CHARS = 160

# The line in its three beats: demand, trade, tomorrow's stake.
# Second editing pass (copywriter 5-pass): the first draft ran 126
# chars with three "and"s and sounded written. Cut "Give me", one
# "and", and "for it"; the dash after "minutes" is the half-asleep
# breath, and "can get up" mutters better than "will get up" —
# tomorrow-me might not, and both of them know it.
DEMAND = "Nine more minutes"
TRADE = "I'll skip the shower and breakfast"
STAKE = "tomorrow-me can get up at six and hate us both."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s — %s, and %s" % (DEMAND, TRADE, STAKE)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_gate(line):
    """Mirror the sealed gate: UTF-8, 1..160 chars, not only whitespace."""
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry line is %d chars, gate is 1..%d"
                         % (len(line), MAX_CHARS))
    line.encode("utf-8")  # raises if not encodable
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # Guard the beats the judge reads: the demand must open the line
    # and the shared-blame payoff must land last, so a later tweak
    # cannot quietly flatten the bargain into a generic complaint.
    if not line.startswith("Nine more minutes — "):
        raise ValueError("entry must open with the snooze demand")
    if not line.endswith("hate us both."):
        raise ValueError("entry must land on the hate-us-both payoff")


def main():
    line = build_line()
    check_gate(line)
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise ValueError("entry.txt does not match the checked line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
