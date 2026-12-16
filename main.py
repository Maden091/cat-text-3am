#!/usr/bin/env python3
"""3 AM cat text one-liner entry."""

from pathlib import Path

ENTRY = "I can see the bottom of my bowl, so your toes are now hostages."


def validate(text: str) -> str:
    """Validate that the entry is a single sentence, single line, <= 140 chars."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("ENTRY must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("ENTRY must be a single line")
    if len(cleaned) > 140:
        raise ValueError(f"ENTRY exceeds 140 characters ({len(cleaned)})")
    if any(sep in cleaned[:-1] for sep in (". ", "! ", "? ")):
        raise ValueError("ENTRY must be a single sentence")
    return cleaned


def main() -> int:
    entry = validate(ENTRY)
    print(entry)
    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
