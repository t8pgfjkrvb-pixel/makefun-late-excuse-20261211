"""Write the one-line excuse for being late to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "Sorry I'm late: my left shoe declared independence and took my sock hostage."


def entry_text() -> str:
    text = ENTRY_TEXT.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 200:
        raise ValueError("entry must be at most 200 characters")
    return text


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
