#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send (make.fun entry).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 200
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The line is the typed-and-deleted message behind the most relatable
boss moment there is: your work presented at the all-hands with the
boss's name swapped in. The specific detail is the sting — slide 4
still had my typo in it, and he read it out loud with total
confidence. Stolen credit is generic; reading someone else's typo
aloud, proudly, is a scene nobody has to imagine twice.
"""

import os
import sys

MAX_CHARS = 200

# The line in its three beats: the sarcastic congratulation, the
# evidence, the sting. Kept as parts so each beat can be read (and
# judged) on its own.
CONGRATS = "Nice work presenting my slides at the all-hands with your name swapped in for mine"
EVIDENCE = "slide 4 still had my typo"
STING = "and you read it aloud with total confidence."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s — %s, %s" % (CONGRATS, EVIDENCE, STING)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate, as messages."""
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


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
