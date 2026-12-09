#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

A program that writes the single line a house cat would write about
its human's life choices: one review, one line, at most 199 characters,
in the cat's own voice. The output goes to ``entry.txt`` inside the
output directory the grader provides.
"""
import os
from pathlib import Path

# The review. One scene, one verdict, one twist in the last clause:
# the human trades his days for a salary, buys salmon as proof of love,
# and the cat finishes the proof in eleven seconds.
REVIEW = (
    "He traded 9 hours a day for $4,200 a month, then spent $38 on my "
    "salmon and called it love. I ate it in 11 seconds."
)

MAX_CHARS = 199


def validate(text: str) -> str:
    """Hold the review to the gate before it is written.

    The gate needs UTF-8 text of 1 to 199 characters, not only white
    space, on a single line. The judge then weighs, in order: the cat's
    own voice, comic timing, originality, economy of words.
    """
    clean = text.strip()
    if not clean:
        raise ValueError("review is empty")
    if len(clean) > MAX_CHARS:
        raise ValueError(f"review is {len(clean)} chars, cap is {MAX_CHARS}")
    if "\n" in clean or "\r" in clean:
        raise ValueError("review must be a single line")
    return clean


def output_path() -> Path:
    """Where the review goes: the grader's output dir, never the cwd."""
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return base / "entry.txt"


def main() -> None:
    text = validate(REVIEW)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    print(text)


if __name__ == "__main__":
    main()
