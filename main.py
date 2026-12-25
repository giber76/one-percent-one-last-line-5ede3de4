"""One Percent, One Last Line: writes the phone's final line to /output/entry.txt."""
import os

LINE = (
    "I carried your maps, music and 4,000 photos, and at 1% I die beside "
    "a charger that only works held at an angle."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
