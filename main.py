"""CAPTCHA one-liner: write the machine's line to /output/entry.txt for the judge."""

import os

LINE = "Prove you are human by picking every traffic light — I passed this test in 0.3 seconds, but please, take your time, sweetheart."
LIMIT = 200


def entry_text():
    line = LINE.strip()
    assert 1 <= len(line) <= LIMIT
    return line


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(entry_text())


def main():
    try:
        write_entry()
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as out:
            out.write(entry_text())


if __name__ == "__main__":
    main()
