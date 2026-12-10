#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — Roy's entry.

The joke: a coworker's "quick question" is never quick — it escalates
into its own calendar invite, a pre-read, and a follow-up meeting just
to discuss the answer. Setup, turn and punchline all fit in one
sentence a stranger can follow on one read.

Writes the line to /output/entry.txt (gate: 1-199 chars, UTF-8, one
sentence). stdlib only, no network, deterministic.
"""
import os
import sys

LINE = (
    "My coworker's 'quick question' arrives with its own calendar "
    "invite, a pre-read, and a follow-up meeting to discuss the answer."
)


def main() -> None:
    # Gate self-check: 1-199 chars, single sentence, non-blank.
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert LINE.count(".") == 1 and LINE.endswith(".")
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
