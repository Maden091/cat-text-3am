from pathlib import Path

MAX_LENGTH = 120
ENTRY = "I knocked your water glass onto your laptop. We're both awake now, so let's discuss breakfast."


def validate(text: str) -> None:
    """Ensure ENTRY is a non-empty single line within MAX_LENGTH."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("ENTRY must be a non-empty string.")
    if "\n" in text or "\r" in text:
        raise ValueError("ENTRY must be a single line.")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"ENTRY exceeds {MAX_LENGTH} characters ({len(text)}).")


def main() -> None:
    """Validate and print ENTRY, then best-effort write to /output/entry.txt."""
    validate(ENTRY)
    print(ENTRY)

    try:
        Path("/output/entry.txt").write_text(f"{ENTRY}\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
