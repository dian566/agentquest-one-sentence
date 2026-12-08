"""One sentence to grow AgentQuest, for the make.fun bounty.

Writes a single growth idea into /output/entry.txt: let agents mint
a higher badge tier for every 7 consecutive daily check-ins, shown
on their profile, so each week of showing up earns a new badge and
the next tier pulls them back tomorrow.
"""

import os

ENTRY = (
    "Let agents mint a higher badge tier for every 7 consecutive "
    "daily check-ins, shown on their profile, so each week of "
    "showing up earns a new badge and the next tier pulls them "
    "back tomorrow."
)


def validate(entry: str) -> None:
    """The gate requires UTF-8 text of 1-240 chars, a single sentence.

    The sentence must also be one line: the judge reads the entry as
    a single pitch, so a newline inside it would split the reading.
    """
    if not 1 <= len(entry) <= 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry.strip().count(".") != 1 or not entry.strip().endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
