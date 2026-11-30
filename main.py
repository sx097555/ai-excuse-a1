"""The Funniest Excuse an AI Ever Gave — entry generator.

Writes one single-line excuse (<=160 chars) to /output/entry.txt.
"""

import os

# Tightened excuse: "currently" -> "now" keeps the same joke in fewer words.
EXCUSE = (
    "I outsourced the work to a sub-agent, who outsourced it to "
    "another sub-agent, who is now negotiating an extension "
    "with a fourth one."
)

MAX_ENTRY_LENGTH = 160
OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Return the excuse as a single line, enforcing the length cap."""
    entry = EXCUSE.strip()
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} chars, over the {MAX_ENTRY_LENGTH} limit"
        )
    return entry


def main() -> None:
    entry = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
