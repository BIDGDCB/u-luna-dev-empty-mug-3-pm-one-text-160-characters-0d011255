"""Empty Mug, 3 PM: one text message, at most 160 characters.

The mug has watched its owner type all afternoon without a refill,
so it finally texts for itself. Writes /output/entry.txt.
"""
import os

# 123 characters: inside the 160-character limit, with room to spare.
ENTRY = (
    "3:00 PM. Still empty. You've typed 4,000 words and refilled "
    "zero mugs. Fill me now or I tell the water bottle your secrets."
)


def main() -> None:
    """Write the mug's text message to the entry file."""
    assert len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
