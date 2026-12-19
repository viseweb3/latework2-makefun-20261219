# SPDX-License-Identifier: MIT
"""One line: the funniest excuse for being late to work.

Written as a store-style pitch for LateAgain, the excuse generator:
the excuse itself (an alarm snoozing in solidarity) is the hook, and
the benefit - a boss-ready excuse in one tap - is obvious at a glance.
"""

import os

ENTRY = (
    "Download LateAgain: turn 'my alarm snoozed itself in solidarity' "
    "into a boss-ready excuse in one tap. Pick a tone, send it, and "
    "arrive fashionably forgiven."
)
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
