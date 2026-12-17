"""Write the entry text to /output/entry.txt for the judge."""
import os

ENTRY = 'I am so sorry: production has been deleted, the backups are being checked with great urgency, and I will be standing by the coffee machine accepting full responsibility and no sugar.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
