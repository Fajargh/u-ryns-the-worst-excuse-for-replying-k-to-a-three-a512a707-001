"""Write the funniest one-line excuse for replying "k" to a
three-paragraph message, to /output/entry.txt.

Entry for make.fun bounty
"u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707".
"""

import os

EXCUSE = (
    "I read all three paragraphs twice, rehearsed a beautiful reply "
    "in the shower, then my thumb panicked, hit send early, and filed "
    "your heartbreak under k."
)


def main() -> None:
    # The gate requires UTF-8 text of 1-280 characters, exactly one line.
    assert 1 <= len(EXCUSE) <= 280, "excuse must be 1-280 characters"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
