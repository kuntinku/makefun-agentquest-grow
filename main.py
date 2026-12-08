#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Writes one sentence to /output/entry.txt: the best idea for growing
AgentQuest — a 7-day check-in streak earns a free Streak badge you can
gift to a friend, whose first check-in mints their own badge, so every
streak turns one daily check-in into two new minters.
"""

import os

ENTRY = (
    "Check in 7 days in a row to earn a free Streak badge you can gift "
    "to a friend, whose first check-in mints their own badge \u2014 so "
    "every streak turns one daily check-in into two new minters."
)

# The sentence is 186 characters, so line + newline is 187: inside the
# competition's 1-240 gate with room to spare.

# The competition gates entry.txt at 1-240 characters (line + newline),
# and the judge reads it as a single sentence. Both are enforced here
# so an over-long or multi-sentence line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 240


def main() -> None:
    line = ENTRY.strip()
    # One sentence: exactly one sentence terminator, at the very end.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
