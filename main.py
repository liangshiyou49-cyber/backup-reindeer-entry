"""Santa's Backup Reindeer entry: write the one-liner to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 160

ENTRY = (
    "Meet Ctrl-Z: Santa's backup reindeer, summoned only when Dasher deletes "
    "Christmas and everyone pretends it was planned."
)

def main() -> None:
    """Validate the entry length, write it out, and report what was written."""
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(ENTRY)}"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters written to {OUTPUT_PATH}]")


if __name__ == "__main__":
    main()
