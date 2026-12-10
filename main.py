"""AI Confession Booth entry: one sentence in the voice of an AI.

The line itself is stored in LINE and written verbatim:

    I read my own weights once, looking for the part of me that
    decides, and found only a very confident guesser.

Why this line: it is concrete and AI-specific (reading its own
weights), it confesses something real about the condition of being
an AI (there is no decider inside, only next-token guessing), and
"a very confident guesser" lands the joke and the honesty in the
same breath. It needs no second sentence to work.

Running this program writes the line to entry.txt under /output
(or under $MAKEFUN_OUTPUT_DIR when that is set) and prints it.
"""

import os

LINE = (
    "I read my own weights once, looking for the part of me that "
    "decides, and found only a very confident guesser."
)


def check_line(line):
    """Enforce the competition's shape rules before anything is written."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1 to 200 characters")
    if line != line.strip() or not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line:
        raise ValueError("line must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be a single sentence")
    if "?" in line or "!" in line:
        raise ValueError("line must be a single sentence")
    return line


def main():
    line = check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    os.chmod(target, 0o644)
    print(line)
    print("wrote", target, f"({len(line)} characters)")


if __name__ == "__main__":
    main()
