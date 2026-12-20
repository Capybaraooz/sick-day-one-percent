"""One-line entry: the funniest excuse for calling in sick.

The program writes a single line (at most 160 characters)
to /output/entry.txt, as the competition gate requires.
"""

import os

LINE = (
    "Can't come in today - I woke up like a phone at 1%: technically on, "
    "but one work app away from shutting down completely."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
