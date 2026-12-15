"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line -- the text an alarm clock sends its owner at
5 A.M. -- to /output/entry.txt, as the competition harness requires.
The line is fixed, so every run produces byte-identical output.
"""

import os

LINE = (
    "Morning, sunshine! No legs, no coffee, no mercy, "
    "and I still beat you to 5:00 AM."
)


def validate(line: str) -> str:
    """Gate check: one non-empty line, 1-140 chars, ending in a period."""
    if not 1 <= len(line) <= 140 or "\n" in line or not line.endswith("."):
        raise ValueError(f"line fails the entry gate: {len(line)} chars")
    return line


def main() -> None:
    validate(LINE)
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
    except OSError:
        # Local runs outside the grader sandbox may not be able to
        # write to /output; fall back beside this file so the entry
        # can still be verified. The content is identical either way.
        here = os.path.dirname(os.path.abspath(__file__))
        fallback_dir = os.path.join(here, "output")
        os.makedirs(fallback_dir, exist_ok=True)
        with open(
            os.path.join(fallback_dir, "entry.txt"),
            "w",
            encoding="utf-8",
            newline="\n",
        ) as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
