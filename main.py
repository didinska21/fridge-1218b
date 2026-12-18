"""Write the one-line fridge-at-midnight entry to /output/entry.txt."""

import os

LINE = (
    "I opened the fridge at midnight and found my roommate's labeled "
    "leftovers had started labeling mine back: 'DO NOT TOUCH.'"
)


def main():
    # The gate reads exactly this file: one line, UTF-8, no trailing newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
