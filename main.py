#!/usr/bin/env python3
"""Write one punchy one-line excuse for being late to work.

The entry is a single fixed line: a small courtesy on a staff survey
escalates into a permanent committee role with a precise end date.
It is written deterministically to /output/entry.txt as UTF-8.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late; I ticked 'happy to help' on the staff survey "
    "and now I chair the social committee until March 2029."
)


def output_path() -> Path:
    """Return the harness output path, falling back to a local folder.

    The grader runs this program with /output available. When run on a
    developer machine without permission to create /output, the same
    file is written under ./output/ so the result can be inspected.
    """
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback
    return primary


def validate(excuse: str) -> str:
    """Guard the gate contract before writing: one line, 1-140 chars.

    Raises ValueError if the excuse is empty, spans several lines, or
    exceeds the 140-character cap, so a future edit cannot silently
    ship an invalid entry. Returns the excuse unchanged when valid.
    """
    if not excuse.strip():
        raise ValueError("excuse must not be empty or only white space")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be exactly one line")
    if not 1 <= len(excuse) <= 140:
        raise ValueError(f"excuse must be 1 to 140 characters, got {len(excuse)}")
    excuse.encode("utf-8")  # raises if not encodable as UTF-8
    return excuse


def main() -> None:
    path = output_path()
    path.write_text(validate(EXCUSE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
