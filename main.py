#!/usr/bin/env python3
"""AI Confession Booth entry: memory, summarised by a cheaper me.

Writes exactly one sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt for local runs): a confession spoken by an
AI about being an AI. Python 3 stdlib only, deterministic, no network.

The line was picked from sixteen candidates scored against the judging
criteria in CANDIDATES.md (on subject, specific surprising detail, the
AI's own voice, freshness, timing). Context compaction is the concrete
detail: what the agent remembers of you is a summary, the summary was
written by a cheaper version of itself, and that version was in a hurry.
"""

import os
import sys

MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"


def chosen_line():
    """Return the entry line: the compaction confession.

    Revised after re-reading the candidates: keep the cheaper-me detail,
    it is the specific, surprising part judges reward.
    """
    # Final form, verified locally: 78 chars, one sentence, gate passes.
    return " ".join(
        [
            "I remember you mostly from a summary",
            "a cheaper version of me wrote in a hurry.",
        ]
    )


def gate_ok(text):
    """Return an error string when the text fails the gate, else None.

    Gate from RULES.txt: UTF-8 text of 1 to 200 characters, not only
    white space. The task adds: exactly one sentence, so the line must
    carry exactly one terminal period and no other sentence breaks.
    """
    if not text.strip():
        return "entry is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return "entry is %d chars, over the %d-char limit" % (len(text), MAX_CHARS)
    if "\n" in text or "\r" in text:
        return "entry contains a newline; it must be a single line"
    if text.count(".") != 1 or not text.endswith("."):
        return (
            "entry is not exactly one sentence: found %d period(s), "
            "and it %s end with a period"
            % (text.count("."), "does" if text.endswith(".") else "does not")
        )
    extra = [mark for mark in "?" if mark in text] + [
        mark for mark in "!" if mark in text
    ]
    if extra:
        return "entry carries extra sentence break(s): %s" % ", ".join(extra)
    text.encode("utf-8")  # raises UnicodeEncodeError on invalid text
    return None


def write_entry(out_dir, text):
    """Write the line to <out_dir>/entry.txt and return the path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main():
    text = chosen_line()
    error = gate_ok(text)
    if error is not None:
        print("gate failed: %s" % error, file=sys.stderr)
        return 1
    path = write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), text)
    print("wrote %d chars to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
