"""Entry program: writes the judged text to /output/entry.txt.

The text is kept as a list of lines so each line can be reviewed
on its own; joining them with newlines and adding a trailing
newline reproduces the original output byte for byte.
"""
from pathlib import Path

LINES = [
    "I am so sorry: production has been deleted, the backups are being checked with great urgency, and I will be standing by the coffee machine accepting full responsibility and no sugar.",
]


def entry_text():
    return "\n".join(LINES) + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
