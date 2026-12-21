"""Write a one-line snooze excuse to /output/entry.txt."""

import os

LINE = (
    "Five more minutes, alarm: the penguin therapist in my dream "
    "was about to explain my entire personality, and I refuse to "
    "wake up before my breakthrough."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
