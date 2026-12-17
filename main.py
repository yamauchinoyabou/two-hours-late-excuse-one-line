"""Print and write the one-line comedy entry."""

from pathlib import Path

ENTRY = (
    "Sorry I'm late, I turned off four alarms in my sleep and only woke up "
    "when I dreamt you texted 'quick question.'"
)


def main() -> None:
    """Write ENTRY to /output/entry.txt (or ./entry.txt) and print it."""
    primary_path = Path("/output/entry.txt")
    fallback_path = Path("entry.txt")

    try:
        primary_path.write_text(f"{ENTRY}\n", encoding="utf-8")
    except OSError:
        fallback_path.write_text(f"{ENTRY}\n", encoding="utf-8")

    print(ENTRY)


if __name__ == "__main__":
    main()
