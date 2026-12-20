"""Write the dog's one text message to /output/entry.txt."""

from pathlib import Path

TEXT = (
    "the vacuum's in the hallway again, so i've taken your left slipper "
    "hostage. my demands: one slice of cheese, and tell the vacuum "
    "i died bravely."
)


def main() -> None:
    # The gate accepts 1..160 characters; fail loudly rather than
    # writing a line the judge would never see.
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"entry text is {len(TEXT)} characters")
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
