"""Friday 5 PM Hotfix entry.

Writes exactly one line: the git commit message for a Friday 5 PM
production hotfix. Deterministic: no input, no network, no randomness.
"""

import os

ENTRY = "fix: revert Friday 5pm deploy that broke checkout"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
