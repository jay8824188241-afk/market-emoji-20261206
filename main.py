#!/usr/bin/env python3
"""Write the single emoji for today's market to /output/entry.txt."""

import os

EMOJI = "\U0001FAE0"  # melting face
# Selection logic (Sunday, 2026-12-06): U.S. equities are shut for the
# weekend after Friday's AI-led selloff (S&P 500 -1.47%, Nasdaq -2.37%,
# Nvidia -7.8% on a delayed 10-Q), while the only open tape — crypto —
# kept liquidating leveraged longs (Bitcoin near $41k, Fear & Greed at 9).
# A smiling face slowly melting is the whole tape in one glyph: the AI
# trade, the chip complex, and the leveraged longs are all melting at
# once, and everyone still has to sit there smiling until Monday.
# entry.txt itself stays exactly one emoji, no words.


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(EMOJI + "\n")


if __name__ == "__main__":
    main()
