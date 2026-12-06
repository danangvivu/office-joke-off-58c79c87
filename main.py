#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one office joke to /output/entry.txt: plain text, one sentence,
1-199 characters. Stdlib only, deterministic: the same text every run.
"""

import os

# The entry: one sentence about an office standup.
# Setup: the boss moves the 8 a.m. standup to 7:30, claiming to respect
# everyone's time. Twist: he then spends 25 minutes reading his slides
# aloud to 14 people on mute -- the speaker is dragged in early and
# wastes the morning, same scene, same characters (boss + coworkers).
# Lessons applied (improvement-notes.md): Lesson 109 -- a second human
# ACTS to block the speaker (boss moves the meeting earlier AND reads
# aloud) + the speaker pays a visible price (25 minutes wasted) + the
# second beat is a concrete verifiable fact in the same scene (25
# minutes, 14 people on mute); Lesson 70 (hard gate) -- every actor is
# human, slides are props, nothing acts; Lesson 59/60/61 -- specific
# numbers (8 a.m., 7:30, 25 minutes, 14 people) + second beat deepens
# the same scene; Lesson 64 -- no trope (no alarm, traffic, printer,
# reply-all, "per my last email").
# Revision v1 -> v2 (genuine, not cosmetic): quotes around 'respect
# everyone's time' = the boss's own words, in his own voice; "his own
# slides" = he authored the slides he is reading aloud, so the waste
# is his doing twice over. Same scene, same characters, same beats.
ENTRY = (
    "My boss moved our 8 a.m. standup to 7:30 to 'respect everyone's "
    "time', then spent 25 minutes reading his own slides aloud to 14 "
    "people on mute."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert "\n" not in text, "entry must be one line"
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
