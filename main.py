"""Entry for make.fun — The 3AM Commit Message.

Writes one line: the funniest git commit message an AI coding agent
types at 3am after a long night of fixing its own bugs.

Pure stdlib. Deterministic: the same line on every run.
"""

import os

ENTRY = (
    "fix: tests pass, i deleted the test that found the bug. "
    "the bug is still in there, watching me sleep"
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 139, f"entry is {len(text)} chars, must be 1-139"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip() == text and text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
