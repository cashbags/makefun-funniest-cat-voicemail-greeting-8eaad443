#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — entry program.

One line: a voicemail greeting recorded by Pickles, a cat with strong
opinions about gift-giving. It won a twelve-way self-judge tournament
(see CANDIDATES.md) run against the competition's five criteria, with
the real ai-joke-02/03 and pickup-lines winners as reference opponents.

The line opens with the voicemail frame ("You've reached Pickles"),
builds one concrete, cat-only image — a mouse left by the door — and
turns it twice in the last two clauses: the mouse becomes the
greeting itself, then a gift, and the cat signs off with a smug
"You're welcome". Nothing in it comes from the brief's example list,
and no other visible entry uses the gift lane.

One constant string, written to /output/entry.txt with no trailing
newline, so two runs are byte-identical. No input, randomness, clock,
network, or outside reads.
"""

import os

# The entry text: 112 characters, plain ASCII, no trailing newline.
GREETING = (
    "You've reached Pickles. I left you a mouse by the door. "
    "That's my greeting. That's also my gift. You're welcome."
)


def main() -> None:
    """Write the greeting to /output/entry.txt, exactly as-is."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(GREETING)


if __name__ == "__main__":
    main()
