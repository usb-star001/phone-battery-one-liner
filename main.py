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


def validate(line: str) -> None:
    """Refuse any line the bounty gate would reject."""
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    words = len(line.split())
    if words > MAX_WORDS:
        raise ValueError(f"line has {words} words, over the {MAX_WORDS}-word limit")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line has {len(line)} characters, outside the 1-{MAX_CHARS} gate")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    # Read back and confirm the bytes on disk are exactly the line.
    if OUTPUT_PATH.read_bytes() != LINE.encode("utf-8"):
        raise OSError("written entry does not match the intended line")


if __name__ == "__main__":
    main()
