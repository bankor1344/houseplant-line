"""One line from a houseplant that has given up."""

from pathlib import Path

LINE = (
    "Water me, don't water me — honestly, "
    "I'm only here now for the sunlight and the drama."
)


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE, encoding="utf-8")
    print(LINE.strip())


if __name__ == "__main__":
    main()
