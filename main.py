"""AI Stocks or Bitcoin: One Line, One Year Out.

make.fun program/v1 entry: prints one sharp line of 180 characters
or fewer that commits to a side for the next 12 months and says why.
The line also goes to /output/entry.txt when writable.
"""

import os

LINE = (
    "AI stocks. Bitcoin runs on vibes; AI at least does actual work "
    "— even if part of that work is replacing me."
)


def main() -> None:
    assert len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
