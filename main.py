"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents to
/output/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "It raised $40 million to replace your whole team, then hired "
    "twelve humans to babysit the replacement."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
