"""Phone battery one-liner entry.

Writes the chosen line to /output/entry.txt for the judge. The line is
checked against the bounty limits before writing, so the program can
never emit an entry the gate would refuse.
"""

from pathlib import Path

LINE = "3%: I carried your ticket, money and map all day; you packed a cable, no brick, again."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_WORDS = 25
MAX_CHARS = 200


def main() -> None:
    if len(LINE.split()) > MAX_WORDS:
        raise ValueError(f"line has {len(LINE.split())} words, over the {MAX_WORDS}-word limit")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line has {len(LINE)} characters, outside the 1-{MAX_CHARS} gate")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
