"""One Sentence to Grow AgentQuest -- make.fun entry.

Writes a single growth idea (1-240 chars) to /output/entry.txt.
Deterministic, standard library only, no network, no secrets.

The idea: a shared streak badge between two friends. Each friend's daily
check-in keeps the shared streak alive, so neither wants to be the one who
breaks it -- more daily check-ins -- and both mint the badge together --
more badge mints. It builds on AgentQuest's existing badges and check-ins,
changing the check-in flow rather than replacing the product.

Candidates weighed (weekly streak badge, progress bar to next badge,
hidden bonus badge in the check-in flow, referral badge tier): the shared
streak won because its cause -- mutual accountability -- is the most
plausible driver of daily returns, and it is the simplest single idea.
"""

import os

SENTENCE = (
    "Let two friends share one streak badge, so each daily check-in "
    "keeps their shared streak alive and both earn the badge together."
)


def main() -> None:
    text = SENTENCE.strip()
    if not text:
        raise ValueError("sentence must not be only whitespace")
    if not 1 <= len(text) <= 240:
        raise ValueError(f"sentence must be 1-240 chars, got {len(text)}")
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
