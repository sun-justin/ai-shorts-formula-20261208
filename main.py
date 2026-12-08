#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the 278-character repeatable formula to /output/entry.txt.
Formula (hook / captions / retention beats / tool chain) applied
beat-by-beat to "I Let My AI Farm a Testnet While I Slept".
Standard library only.
"""

from pathlib import Path

ENTRY = (
    "HOOK 0-2s:alarm 06:00,balance jumps:'My AI farmed while I slept"
    "\u2014did it pay?'CAPS:word-by-word Anton,yellow $/times,low-centre."
    "BEATS:0-6 alarm/balance;7-15 02:00/03:30/05:00 1 line each,"
    "'then it broke';16-22 failure;23-30 balance+next Q."
    "TOOLS:ChatGPT/ElevenLabs/CapCut 1080x1920."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
