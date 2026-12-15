"""The Fridge Texts at 3AM - one line entry.

The fridge has been keeping score all month: a third empty
whipped-cream can, no pie anywhere in this house, and a secret
it is willing to keep - for a price charged to dignity.
"""

import os

TEXT = (
    "3am: third whipped-cream can empty this month, and nobody here "
    "makes pie. your secret's safe. your dignity's on layaway."
)


def main() -> None:
    # Gate: UTF-8 text, 1 to 160 characters, not only white space.
    assert 1 <= len(TEXT) <= 160 and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
