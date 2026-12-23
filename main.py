"""Entry program: writes the entry text to /output/entry.txt."""
import os

ENTRY = '3:00 PM. Still empty. You have typed 4,000 words and hydrated zero mugs. This is my final notice before I unionize with the water bottle.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
