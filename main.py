"""One-line entry: writes the line to /output/entry.txt (no trailing newline)."""

import os

LINE = (
    "3:07 a.m., curtain hem to behind your left ear: "
    "you snore in B-flat, so I took the encore."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
