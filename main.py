"""One-line entry. Writes the line to /output/entry.txt."""

import os

LINE = "I'm not slow — I'm respecting the gravity of Monday, one reluctant drip at a time."


def main() -> None:
    """Write the coffee-machine excuse to the entry file and print it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
