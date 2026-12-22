"""One-line entry: writes the line to /output/entry.txt (no trailing newline)."""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = f"{OUTPUT_DIR}/entry.txt"

LINE = (
    "3:14 a.m., the box fan on your dresser: "
    "I bite your left earlobe—turn it up, I'm shy."
)


def _validate_line(line: str) -> None:
    if (
        not 1 <= len(line) <= 100
        or not line.strip()
        or "\n" in line
        or "\r" in line
    ):
        raise ValueError("LINE must be one non-empty line of at most 100 characters")


def _write_entry(line: str) -> None:
    _validate_line(line)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


def main() -> None:
    _write_entry(LINE)


if __name__ == "__main__":
    main()
