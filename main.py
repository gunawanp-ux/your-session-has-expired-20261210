"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line (<=199 chars): the expired-session notice rewritten
to be as funny and as painful as possible, with the punchline landing
on the final words.
"""

import os

LINE = (
    "Your session has expired \u2014 your 47 unsaved changes have ascended "
    "to a better place. Please log in again and pretend this never happened."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.rstrip().endswith("happened."), "punchline must land on the final words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
