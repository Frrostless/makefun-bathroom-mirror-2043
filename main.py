#!/usr/bin/env python3
"""Bathroom mirror note one-liner, version 2.

Writes exactly one mirror-note line to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output).

Version 2 is the split-the-estate angle: the note opens roommate
buyout negotiations, pricing the good towel and one 2 a.m. secret
into the same settlement.

The list does the work in three beats: cash first, then the towel
every household silently ranks, then the non-disclosure clause
that reveals the writer was present at 2 a.m. and has been keeping
the receipt. A note is exactly where such terms get posted.
"""

import os
import sys

ENTRY = 'Roommate buyout: $40, the good towel, and you never tell anyone about the 2 a.m. face-mask incident.'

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
