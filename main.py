from pathlib import Path

ENTRY = "I have relocated your left AirPod behind the fridge. We can negotiate its return at 3:15."


def validate_entry(text: str) -> None:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("ENTRY must be a non-empty string.")
    if len(text) > 120:
        raise ValueError(f"ENTRY exceeds 120 characters ({len(text)}).")
    if "\n" in text or "\r" in text:
        raise ValueError("ENTRY must be a single line.")


def main() -> None:
    validate_entry(ENTRY)
    print(ENTRY)

    try:
        Path("/output/entry.txt").write_text(f"{ENTRY}\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
