"""Print one funny line: the alarm clock's excuse for not waking you."""

import os

LINE = (
    "You threw me at the wall three Mondays in a row, so at 7:00 I hid "
    "in witness protection under your bed, snooze button flinching; the "
    "dust bunnies will testify against you."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
