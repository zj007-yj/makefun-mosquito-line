"""One-line entry: writes the line to /output/entry.txt (no trailing newline)."""

import os

LINE = (
    "3:14 a.m., a moth dive-bombs your nightstand lamp "
    "as I bite your left earlobe—amateurs."
)


def _validate_line(line: str) -> None:
    if (
        not 1 <= len(line) <= 100
        or not line.strip()
        or "\n" in line
        or "\r" in line
    ):
        raise ValueError("LINE must be one non-empty line of at most 100 characters")


def main() -> None:
    _validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
