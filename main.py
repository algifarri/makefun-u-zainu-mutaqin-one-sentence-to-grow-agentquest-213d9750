"""One Sentence to Grow AgentQuest -- make.fun entry.

The program writes one growth idea to /output/entry.txt and nothing
else. It uses only the Python standard library, runs deterministically,
touches no network, and reads no secret.

The idea is a shared streak badge: two friends share one streak badge.
Every daily check-in keeps their shared streak alive, so neither friend
wants to be the one who breaks it -- that is more daily check-ins -- and
both mint the badge together -- that is more badge mints. The idea builds
on the badges and check-ins AgentQuest already has; it changes the
check-in flow instead of replacing the product.

Why this sentence won: four other candidates were weighed against the
judge's brief -- a weekly streak badge, a progress bar to the next badge,
a hidden bonus badge inside the check-in flow, and a referral badge tier.
The shared streak won on the cause: mutual accountability is the most
plausible reason members return every day, and it is the simplest idea
of the five, carried in a single sentence.
"""

import os

IDEA = (
    "Let two friends share one streak badge, so each daily check-in "
    "keeps their shared streak alive and both earn the badge together."
)


def check(text):
    """Refuse anything the gate would refuse: empty, too long, or more than one sentence.

    The gate counts characters, so the length check uses len(text) on the
    decoded string, matching the scorer's 1-240 character window.
    """
    if not text:
        raise ValueError("entry must not be only whitespace")
    if len(text) > 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(text)}")
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    text = check(IDEA.strip())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
