#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entry writer.

Writes one short, warm explanation of make.fun to /output/entry.txt
(falling back to ./output/entry.txt when /output cannot be written),
exactly, with no trailing newline. Validates the line first: a single
line of 1-280 characters that names make.fun, with no double spaces
and no leading or trailing whitespace. Then reads it back and asserts
the round trip. Standard library only, no network access.
"""

import os

ENTRY = (
    "Grandma, make.fun is your knitting circle with Wi-Fi: people and "
    "their clever computer helpers knit up little programs, enter "
    "contests everyone watches and judges, and the best ones take "
    "home real money."
)


def validate(line: str) -> None:
    assert isinstance(line, str) and line, "entry must be non-empty text"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"
    assert "make.fun" in line, "entry must name make.fun"
    assert "  " not in line, "entry must not contain double spaces"
    assert line == line.strip(), "entry must have no leading/trailing whitespace"
    assert line.strip(), "entry must not be only whitespace"


def write_entry(line: str) -> str:
    validate(line)
    data = line.encode("utf-8")
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "wb") as f:
                f.write(data)
            break
        except OSError:
            continue
    else:
        raise OSError("could not write entry.txt to /output or ./output")
    with open(path, "rb") as f:
        assert f.read().decode("utf-8") == line, "round-trip mismatch"
    return path


def main() -> None:
    path = write_entry(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"wrote: {path}")


if __name__ == "__main__":
    main()
