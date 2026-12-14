#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send (make.fun entry, v2).

Writes exactly one line to entry.txt: no trailing newline, no second
line, no explainer. Before writing, the program checks the line
against the competition gate (UTF-8 text of 1 to 200 characters, not
only whitespace) and exits loudly instead of shipping a failing line.

Why this line (v2 replaces a stolen-credit all-hands line that fell
from 2012/4263 to 3202/4758 — that scene is the brief's own example,
so the field was crowded with near-identical entries): expense
hypocrisy, told as two receipts. A denied $14 taxi claim against a
$400 "team dinner" for one. The amounts do the accusing; the quoted
corporate phrase is the boss's own words turned back on him; the last
two words are the sting. It is a direct accusation of expense fraud,
which is why it would never actually be sent.
"""

import os
import sys

MAX_CHARS = 200

# The line in its three beats: the petty denial, the hypocrisy, the
# sting. Kept as parts so each beat can be read on its own.
DENIAL = "You denied my $14 taxi claim for 'insufficient justification'"
HYPOCRISY = "the same week you expensed a $400 'team dinner'"
STING = "for one."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s %s %s" % (DENIAL, HYPOCRISY, STING)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


# Revision pass (second edit, after first local run at 118 chars):
# variants re-read aloud and rejected — "...'team dinner' you ate
# alone." (132 chars, sting diluted over three words), a comma before
# "the same week" (slows the accusation), and "rejected" for "denied"
# (warmer, less bureaucratic). Kept: "denied", no comma, and "for one."
# as the final two words, where the laugh lands. The edit below splits
# validation from writing so the gate check is explicit and testable,
# and asserts the exact expected line so no silent drift can ship.
EXPECTED_LINE = (
    "You denied my $14 taxi claim for 'insufficient justification' "
    "the same week you expensed a $400 'team dinner' for one."
)


def validate_line(text):
    """Raise SystemExit unless text is exactly the entry and gate-valid."""
    if text != EXPECTED_LINE:
        sys.exit("built line drifted from the judged entry text")
    failures = gate_failures(text)
    if failures:
        sys.exit("; ".join(failures))


def write_entry(text):
    """Write the single line, byte-exact, with no trailing newline."""
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    line = build_line()
    validate_line(line)
    write_entry(line)


if __name__ == "__main__":
    main()
