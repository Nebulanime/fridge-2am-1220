"""What the Fridge Grumbles at 2 AM — make.fun entry.

Writes the single-line entry, byte for byte with no trailing newline,
to /output/entry.txt. Deterministic, standard library only.
"""

import os

# The entry: one complaint, in the fridge's own cold, put-upon voice.
ENTRY = "2 AM again. You moved the cheese, stared at my 2023 pickle jar, then shut me like I'd offered nothing."

MAX_CHARS = 139
OUTPUT_PATH = "/output/entry.txt"


def validate(entry):
    """Enforce the format: non-empty, <= 139 chars, exactly one line."""
    if not entry:
        raise ValueError("entry must be non-empty")
    if len(entry) > MAX_CHARS:
        raise ValueError("entry must be at most 139 characters")
    if len(entry.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")


def main():
    validate(ENTRY)
    # Derive the directory from OUTPUT_PATH so the two can never drift apart.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
