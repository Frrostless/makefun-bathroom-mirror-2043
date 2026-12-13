#!/usr/bin/env python3
"""Bathroom mirror note one-liner, version 3.

Writes exactly one mirror-note line to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output).

Version 3 is the artifact-ratchet angle: the note itself reports
its own survival record and warns the next hand that reaches for it.

Two relationships and one landlord is a tenure no sticky note
should have, and the count makes the threat in the second sentence
a matter of record rather than bluster: everything that tried to
outlast this note is gone, so peeling it joins a losing list.
"""

import os
import sys

ENTRY = 'This sticky note has outlasted 2 relationships and 1 landlord. Peel it off and you are next.'

STOCK_PHRASES = (
    "you look great",
    "brush your teeth",
    "you are enough",
    "today is your day",
    "smile, beautiful",
)

MIN_BYTES = 60
MAX_BYTES = 199


def entry_bytes(line):
    """Return the UTF-8 byte length of the entry line."""
    return len(line.encode("utf-8"))


def check_single_line(line):
    """The bounty wants one line: no embedded line breaks."""
    assert "\n" not in line, "entry must be a single line"
    assert "\r" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have padding"
    return line


def check_length(line):
    """Keep the note short enough to read while brushing."""
    size = entry_bytes(line)
    assert MIN_BYTES <= size <= MAX_BYTES, size
    return size


def check_not_stock(line):
    """Reject the greeting-card phrases everyone else sticks up."""
    lowered = line.lower()
    for phrase in STOCK_PHRASES:
        assert phrase not in lowered, phrase
    return line


def check_punctuation(line):
    """A household notice ends flat, with a full stop."""
    assert line.endswith((".", '."')), line[-2:]
    return line


def check_addressee(line):
    """The note must be aimed at someone or something specific."""
    markers = ("you", "dad", "mom", "review", "note", "buyout")
    lowered = line.lower()
    assert any(marker in lowered for marker in markers), line
    return line


def check_note_consequence(line):
    """The note must carry a count, a verdict, or a consequence."""
    markers = ("/10", "pending", "buyout", "outlasted", "voted", "adults")
    lowered = line.lower()
    assert any(marker in lowered for marker in markers), line
    return line


def validate(line):
    """Run every entry check and return the line unchanged."""
    check_single_line(line)
    check_length(line)
    check_not_stock(line)
    check_punctuation(line)
    check_addressee(line)
    check_note_consequence(line)
    return line


def output_path():
    """Resolve where entry.txt belongs for this run."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(line):
    """Write the validated line with no trailing newline."""
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main():
    line = validate(ENTRY)
    write_entry(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
