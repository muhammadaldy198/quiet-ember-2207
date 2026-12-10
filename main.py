# SPDX-License-Identifier: MIT
"""Write the survivor commit-message line to /output/entry.txt."""

import os

TEXT = (
    "The code never answered when I asked at 3am, so I refactored the whole "
    "repo nobody wanted touched, signed its name."
)


def main() -> None:
    path = "/output/entry.txt"
    # ponytail: sandbox supplies /output; makedirs keeps local clean-runs working too
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
