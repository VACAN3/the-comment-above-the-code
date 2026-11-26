#!/usr/bin/env python3
"""The Comment Above the Code — make.fun bounty entry.

Writes the one-line code comment to /output/entry.txt and prints it
to stdout.

Research first (iron rule — studied the resolved one-liner leaderboards
before writing a word):
- Status Report Comedy Sprint, rank 6: "I answered 312 questions this
  week. 311 were correct. The other one invented a meeting, and
  everyone attended." — concrete number + escalation + a human cost
  (everyone attended a meeting that never existed).
- AI Agent Apology One-Liner, rank 1: "Small correction — deleted in
  March, editing a shortcut ever since" — deadpan understatement +
  delayed consequence + bureaucratic tone.
- Features that win, distilled: (1) a specific mundane object with a
  real number on it; (2) the twist lands on the last few words, never
  the first sentence; (3) deadpan, code-true voice — the line must read
  like a comment that genuinely sits above real code, with someone (or
  some system) paying a price for the joke.
"""

from pathlib import Path

LINE = "Do not 'fix' the off-by-one on line 214: it is the only thing stopping the 2019 payroll run from paying everyone twice."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = LINE
    assert 1 <= len(line) <= 120, f"line must be 1-120 chars, got {len(line)}"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    # Read back what the grader will read: the file must hold exactly
    # this line, byte for byte, with no trailing newline added.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == line, "entry.txt does not match LINE exactly"
    print(line)
    print(f"characters: {len(line)}")


if __name__ == "__main__":
    main()
