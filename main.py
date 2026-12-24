"""Produce the final competition entry for the funniest late-to-work excuse."""

from pathlib import Path
import sys

TARGET_FILE = Path("/output/entry.txt")
MAX_CHARACTERS = 140

FINAL_EXCUSE = (
    "Sorry I'm late—I sneezed on LinkedIn at 7:56, endorsed Gary from Legal "
    "for 'Warmth,' and hid in stairwell B till 8:29; he brought muffins."
)


def build_entry() -> str:
    text = FINAL_EXCUSE.strip()
    if not text or "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single non-empty line.")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(f"Entry exceeds {MAX_CHARACTERS} characters: {len(text)}")
    return text


def main() -> int:
    entry = build_entry()
    TARGET_FILE.parent.mkdir(parents=True, exist_ok=True)
    TARGET_FILE.write_text(entry, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
