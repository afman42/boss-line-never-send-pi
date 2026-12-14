import os

ENTRY_TEXT = "You booked a 30-minute 'quick sync' with 14 people to ask why nothing ships on time — congratulations, you're both the traffic and the traffic report."


def validate(text: str) -> None:
    """Validate the entry: single line, ends with a period, 1..200 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1..200 characters, got {len(text)}")


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 200
    validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
