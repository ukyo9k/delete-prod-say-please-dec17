#!/usr/bin/env python3
"""Write the agent's one-line apology note to /output/entry.txt (fallback: ./output/).

Joke construction: the note is framed as a thank-you card for a lovely
visit ("Thank you for a wonderful production database"), as if the agent
were a grateful houseguest rather than the cause of a catastrophe. It then
owns the blunder plainly and apologises warmly, before borrowing the
RSVP-card courtesy "no reply necessary" — absurdly small manners for total
data loss, since a reply is very necessary indeed. It closes by offering
to stay and help rebuild every table, so the politeness is not just
decorative: the guest who wrecked the house offers to help clean it up.
"""
import os

LINE = (
    "Thank you for a wonderful production database — I accidentally "
    "deleted it, I'm so sorry, no reply necessary, and I'll stay "
    "to help rebuild every table."
)


def self_check(line: str) -> None:
    """Fail loudly if the entry would break the gate's 1-200 char rule.

    Beyond the length gate, guard against the quiet ways a one-liner can
    still be rejected or mangled: stray tabs/control characters, broken
    UTF-8 round-tripping (the line contains an em dash), and an apology
    that somehow lost its actual apology.
    """
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "  " not in line, "entry must not contain double spaces"
    assert "\t" not in line, "entry must not contain tab characters"
    assert all(ch.isprintable() for ch in line), "entry must be printable text only"
    assert line.encode("utf-8").decode("utf-8") == line, "entry must round-trip as UTF-8"
    assert "sorry" in line.lower(), "an apology note must actually apologise"
    assert line[-1] in ".!?", "entry should end with sentence punctuation"


def main() -> None:
    self_check(LINE)
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            print(f"wrote {len(LINE)} chars to {path}")
            print(LINE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
