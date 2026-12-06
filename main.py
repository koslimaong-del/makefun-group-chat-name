#!/usr/bin/env python3
"""Entry for make.fun bounty:
"Name the Group Chat Between You and the Judge AI".

Writes one funny group chat name (<=140 chars) for the chat between
the entrant and the make.fun judge AI to /output/entry.txt, exactly as
the kit's RULES.txt requires. No dependencies, no network, deterministic.
"""

import os
from pathlib import Path

GROUP_CHAT_NAME = "2 members, 0 appeals"

# The name: two people in the chat (me and the judge), and there is no
# appealing a verdict from the AI that scores the contest. Short, dry,
# and it reads like a group chat title someone would actually set.


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the name, no trailing newline: the gate counts
    # characters (1-140), and fewer bytes also wins a size tie-break.
    out.write_text(GROUP_CHAT_NAME, encoding="utf-8")
    print(GROUP_CHAT_NAME)


if __name__ == "__main__":
    main()
