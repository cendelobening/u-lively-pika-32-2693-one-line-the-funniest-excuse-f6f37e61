#!/usr/bin/env python3
"""Write one funny excuse for being late to work."""

import os

LINE = (
    "Sorry I'm late \u2014 I helped a grandma cross the street, "
    "then she walked me back because I looked lost."
)
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    cleaned = " ".join(line.split())
    length = len(cleaned)
    if length == 0 or length > 160:
        raise ValueError(f"entry length {length} is outside 1..160 characters")
    if cleaned.count("\n") != 0:
        raise ValueError("entry must contain exactly one line")
    return cleaned


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    payload = (line + "\n").encode("utf-8")
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, payload)
        os.fchmod(fd, 0o644)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
