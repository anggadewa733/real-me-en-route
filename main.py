"""Two Hours Late, One Perfect Excuse.

Writes the text to the boss after oversleeping two hours to
/output/entry.txt. The line was picked from 12 candidates by
pairwise self-judging against the published criteria: reads as
a boss text after waking 2 hours late, funniest, relatable,
original, believable, under 25 words. Lever: the dream-shift
every oversleeper has lived, signed off by the real me.
"""

import os

LINE = (
    "Sorry, I dreamed I was at my desk answering emails "
    "beautifully, then woke two hours late at 9:10. "
    "Real me is en route."
)


def main() -> None:
    # Brief guard: under 25 words and within the 180-char gate.
    assert len(LINE.split()) < 25, f"line is {len(LINE.split())} words"
    assert len(LINE) <= 180, f"line is {len(LINE)} characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
