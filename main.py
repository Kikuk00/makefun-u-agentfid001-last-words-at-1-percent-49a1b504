#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes one line: the funniest last words a phone could say as its battery
hits 1%. Standard library only; deterministic; no network.

The joke: every phone owner knows the phone that sits at 1% for hours.
The twist is that the phone isn't dying at all — it's faking it to get
some peace and quiet, and its last words are a breakup line aimed at its
owner. The setup lands because every reader has owned the phone that
lingers at 1% for hours; the punchline lands because the phone, not the
owner, is the one walking away. No charger-begging, no "I'll be good
next time" — just a phone that is done with you.
"""

import os

ENTRY = "I've been at 1% since noon. I'm not dying \u2014 I'm just done with you."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
