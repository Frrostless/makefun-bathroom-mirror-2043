#!/usr/bin/env python3
"""Bathroom mirror note one-liner, version 5 (final).

Writes exactly one mirror-note line to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output).

The final pick is the family-witness angle: a note to Dad reporting
the household vote on his 6 a.m. shower singing, with the
showerhead as his only fan and Mom's pillow as the abstention.

It is the most note-native of the five: addressed to one person,
posted where he will find it mid-routine, and carrying two
separators at once, a named witness set (the showerhead for, the
household against, Mom formally abstaining) and a vote count the
reader can settle. The pillow on the couch is the consequence
that makes the tally real instead of decorative.
"""

import os
import sys

ENTRY = 'Dad, your 6 a.m. singing has one fan: the showerhead. The rest of us voted 3 to 1, and Mom abstained by moving her pillow to the couch.'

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
