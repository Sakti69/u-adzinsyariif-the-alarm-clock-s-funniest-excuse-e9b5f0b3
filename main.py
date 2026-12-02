# u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3 entry (Python 3,
# standard library only): writes one line, at most 100 characters, to
# /output/entry.txt — the funniest excuse an alarm clock gives for failing
# to wake its owner. The gate takes UTF-8 text of 1 to 100 characters that
# is not only white space, and the judge reads exactly the bytes written,
# so write no line end you do not mean to show.
#
# The line, chosen after comparing candidates (battery dying at 6:59,
# the clock quitting after nine rings, snooze as a lifestyle):
# the owner hit snooze 14 times, and the clock reframes the oversleep
# as a hostage negotiation — the snooze button is the hostage-taker, the
# clock is the negotiator who gave in. It is the excuse itself, spoken by
# the clock to its owner in the second person, with the twist landing in
# the second sentence and no set-up wasted. Fresh angle on the most
# overused material in the brief (snooze), clock personality throughout.
#
#   You hit snooze 14 times. That stopped being sleep and became
#   a hostage negotiation.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Candidates, best first, with the reason each loses. The winner is the
# only one where the excuse itself is the joke: the clock does not apologise
# for a fault, it reports that the owner's own snooze habit escalated past
# sleeping into a negotiation, and the clock caved.
CANDIDATES = [
    "You hit snooze 14 times. That stopped being sleep and became a hostage negotiation.",
    "My battery died at 6:59. Your meeting started at 7:00. I call that perfect timing.",
    "I rang nine times. You called me annoying, then married the snooze button. I quit.",
]


def pick_line() -> str:
    # Winner first by construction; the runner-ups stay as the audit trail
    # for why this line was chosen over the others.
    return CANDIDATES[0]


LINE = pick_line()


def validate_entry(line: str) -> None:
    # The gate reads exactly the bytes written: 1-100 characters, not only
    # white space, one line, no trailing line end. Check each rule
    # separately so a failure names the rule that broke, not just the length.
    length = len(line)
    if length < 1 or length > 100:
        raise ValueError(f"entry is {length} characters; the gate needs 1 to 100")
    if not line.strip():
        raise ValueError("entry is only white space; the gate needs non-blank text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line with no line breaks")


validate_entry(LINE)

Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
Path(OUTPUT_DIR, "entry.txt").write_text(LINE, encoding="utf-8")
