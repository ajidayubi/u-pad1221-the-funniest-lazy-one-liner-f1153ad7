"""Write one lazy one-liner to /output/entry.txt.

The joke is told in a likably lazy voice: even the fitness
tracker's worst-case alert gets snoozed like an alarm clock.
"""

import os

LINE = (
    "My fitness tracker just asked if I'd died, so I tapped "
    "'remind me later'."
)
MAX_CHARS = 200


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("entry line must be 1 to 200 characters")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
