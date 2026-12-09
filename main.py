"""make.fun bounty: Scene-Locked: The Milo Animation Formula.

Writes one line of text to /output/entry.txt (1-280 characters, UTF-8).
"""

import os

ENTRY = (
    "Lock Milo once, then never touch him: same face, same voice, same coat, same light \u2014 change only the scene around him, and every cut feels like one continuous shot."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
