"""One-line entry: the funniest reason for running late today."""

import os

LINE = "Sorry I'm late — my neighbor's Roomba escaped and I spent twelve minutes negotiating its surrender with a sock."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
