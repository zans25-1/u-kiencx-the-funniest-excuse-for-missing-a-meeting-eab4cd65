"""Write the funniest excuse for missing a meeting to /output/entry.txt."""

import os

LINE = "Sorry, I set three alarms, but my snooze button called a meeting about boundaries and won."


def main() -> None:
    assert 1 <= len(LINE) <= 150
    assert len(LINE.split()) <= 20
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
