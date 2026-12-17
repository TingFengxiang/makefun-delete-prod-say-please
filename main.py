"""Write the judged entry text to /output/entry.txt."""
from pathlib import Path

ENTRY = (
    "I am so sorry: production has been deleted, the backups are being "
    "checked with great urgency, and I will be standing by the coffee "
    "machine accepting full responsibility and no sugar."
)


OUTPUT = Path("/output/entry.txt")


def entry_text():
    """Return the entry with its trailing newline."""
    return ENTRY + "\n"


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
