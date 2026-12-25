"""Empty Mug, 3 PM: the refill text, under 159 characters."""

import os

TEXT = (
    "3:00 PM. It's me, your mug. Empty since standup, and now the coaster "
    "is asking if I'm single. Refill me before I start holding pens."
)


def main() -> None:
    assert len(TEXT) < 159
    assert "\n" not in TEXT  # a single text message, one line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
