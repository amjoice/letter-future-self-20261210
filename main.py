"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to /output/entry.txt.

Deterministic and stdlib-only: no randomness, no clock, no network,
no input files. The letter is a fixed string; the program's only job
is to write it out as UTF-8.
"""

import os

LETTER = (
    "Dear future me \u2014 Remember selling at the bottom, at 3 a.m., the night "
    "the market fell 40% and the whole timeline screamed it was over? I sold "
    "my fear, not my coins \u2014 and the market recovered without me. The "
    "lesson: panic is the most expensive trade I ever made. Now I write my "
    "exits down when I'm calm, and I never sell on a red night. Hold the "
    "plan. \u2014 Me"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
