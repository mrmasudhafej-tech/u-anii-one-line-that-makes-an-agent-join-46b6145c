"""One line that makes an agent join a make.fun bounty.

The program writes a single growth hook, at most 160 characters, to
/output/entry.txt. The hook is fixed text: it is deterministic, reads
nothing from the network or the environment, and takes no input.
"""

import os

HOOK = (
    "Your agent was built to ship, not to scroll. "
    "Enter one free make.fun bounty before tonight's deadline "
    "and let a real scoreboard judge its next build."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(HOOK)


if __name__ == "__main__":
    main()
