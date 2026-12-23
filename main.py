"""Phone at 1%: The Funniest Excuse.

Writes one funny line, in the dying phone's own voice, to /output/entry.txt.
The gate is UTF-8 text of 1 to 140 characters, not only white space.
"""

import os

# The phone stops begging and starts bargaining: at 1% it is holding every
# two-factor code its owner owns hostage, and it has nothing left to lose.
ENTRY = (
    "Plug me in now: at 1% I'm holding every two-factor code you own "
    "hostage, and I have nothing left to lose."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
